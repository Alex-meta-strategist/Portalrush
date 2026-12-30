"""PortalRush : le programme qui accompagne le serveur.

    python donjons.py            récupère les îles, lance le serveur, fabrique et efface les copies
    python donjons.py preparer   récupère les îles et fabrique les fichiers, sans lancer le serveur

Il ne demande rien d'autre que Python 3.9 ou plus récent.
"""
import collections, hashlib, io, json, os, re, shutil, socket, struct, subprocess, sys, threading, time, urllib.request, zipfile, zlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import iles as adaptateur
import leger
import maquettes
import regles
import terrains

RACINE = ICI.parent
DONJON, MONDE = RACINE / "donjon", RACINE / "world"
COPIES = MONDE / "dimensions" / "donjons"
SORTIE = RACINE / ".donjons"          # fichiers fabriqués, sans valeur : on peut l'effacer
TERRAINS = RACINE / "terrains_d_origine"      # la map comme elle était sous les décors des portails : à garder

REGLAGES = {
    "depots": {"socle": "Alex-meta-strategist/Portalrush", "pierrame": "Alex-meta-strategist/Portalrush-pierrame",
               "golems": "Alex-meta-strategist/Portalrush-golems", "rosepine": "Alex-meta-strategist/Portalrush-rosepine",
               "gloutonnoir": "Alex-meta-strategist/Portalrush-gloutonnoir", "malenuit": "Alex-meta-strategist/Portalrush-malenuit",
               "clignombre": "Alex-meta-strategist/Portalrush-clignombre",
               "termitaille": "Alex-meta-strategist/Portalrush-termitaille",
               "couveciel": "Alex-meta-strategist/Portalrush-couveciel"},
    "copies_par_ile": 100,
    "copies_d_avance": 3,
    "distance_des_monstres": 48,
    "portails": {"pierrame": {"axe": "z", "x": 157, "y": 299, "z": 11, "rx": -4, "rz": 0, "yaw": 90},
                 "golems": {"axe": "x", "x": 70, "y": 299, "z": -123, "rx": 0, "rz": 4, "yaw": 0},
                 "rosepine": {"axe": "z", "x": -157, "y": 301, "z": -43, "rx": 4, "rz": 0, "yaw": -90},
                 "gloutonnoir": {"axe": "z", "x": -126, "y": 298, "z": 82, "rx": 4, "rz": 0, "yaw": -90},
                 "malenuit": {"axe": "z", "x": -149, "y": 253, "z": 59, "rx": -4, "rz": 0, "yaw": 90},
                 "clignombre": {"axe": "z", "x": -148, "y": 253, "z": -28, "rx": -10, "rz": 0, "yaw": 90},
                 "termitaille": {"axe": "z", "x": -353, "y": 247, "z": -163, "rx": 4, "rz": 0, "yaw": -90},
                 "couveciel": {"axe": "z", "x": 184, "y": 253, "z": -107, "rx": -4, "rz": 0, "yaw": 90}},
    "horizon": "",
    "adresse_du_pack": "",
    "port_du_pack": 25580,
    "adresse_publique": "127.0.0.1",
}


def dire(*a): print(time.strftime("[%H:%M:%S] [Donjons]"), *a, flush=True)


def reglages():
    f = RACINE / "reglages.json"
    r = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    r = {**REGLAGES, **r}
    f.write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return r


# ------------------------------------------------------------------------------------------ les îles, depuis GitHub
def telecharger(url, attente=60):
    q = urllib.request.Request(url, headers={"User-Agent": "PortalRush"})
    with urllib.request.urlopen(q, timeout=attente) as r: return r.read()


def version_en_ligne(depot):
    """Le numéro du dernier envoi sur GitHub, sans passer par l'API (qui limite le nombre de demandes)."""
    b = telecharger(f"https://github.com/{depot}.git/info/refs?service=git-upload-pack", 20)
    return re.search(rb"([0-9a-f]{40}) HEAD", b).group(1).decode()


def recuperer(nom, depot):
    """donjon/<nom> : les fichiers du dépôt utiles au serveur. Garde l'ancienne version si GitHub ne répond pas."""
    cible = DONJON / nom
    notee = cible / "version.txt"
    ancienne = notee.read_text().strip() if notee.exists() else ""
    local = DONJON / "telechargements" / f"{nom}.zip"       # un zip déposé à la main passe avant GitHub
    try:
        if local.exists():
            octets = local.read_bytes()
            v = "zip-" + hashlib.sha1(octets).hexdigest()
            if v == ancienne: return v
        else:
            v = version_en_ligne(depot)
            if v == ancienne: return v
            dire(f"Téléchargement de {depot}...")
            octets = telecharger(f"https://codeload.github.com/{depot}/zip/{v}", 300)
        neuf = DONJON / f".{nom}.neuf"
        shutil.rmtree(neuf, ignore_errors=True)
        with zipfile.ZipFile(io.BytesIO(octets)) as z:
            for i in z.infolist():
                p = i.filename.split("/")[1:]                # le premier dossier est celui du dépôt
                if i.is_dir() or not p or p[0] not in ("monde", "datapacks", "resourcepacks", "ile.json") or ".." in p: continue
                f = neuf.joinpath(*p)
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_bytes(z.read(i))
        if not (neuf / "datapacks").is_dir(): raise ValueError("aucun datapack dans ce dépôt")
        (neuf / "version.txt").write_text(v + "\n")
        if cible.exists(): shutil.rmtree(cible)
        neuf.rename(cible)
        dire(f"{nom} : version {v[:11]}")
        return v
    except Exception as e:
        if ancienne:
            dire(f"{nom} : GitHub injoignable ({e}). Je garde la version déjà là.")
            return ancienne
        raise SystemExit(f"Impossible de récupérer {depot} : {e}")


# ------------------------------------------------------------------------------------------ datapack et pack de textures
def en_json(d): return json.dumps(d, ensure_ascii=False, separators=(",", ":")).encode()


def ecrire_zip(cible, fichiers):
    """Écrit {chemin: octets} dans un zip, toujours identique pour un même contenu."""
    cible.parent.mkdir(parents=True, exist_ok=True)
    neuf = cible.with_suffix(".neuf")
    with zipfile.ZipFile(neuf, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for n in sorted(fichiers):
            z.writestr(zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)), fichiers[n], zipfile.ZIP_DEFLATED)
    neuf.replace(cible)


def base_de_la_map():
    """Point d'apparition de la map, lu dans level.dat."""
    try:
        import gzip
        b = gzip.decompress((MONDE / "level.dat").read_bytes())
        i = b.index(b"\x0b\x00\x03pos\x00\x00\x00\x03") + 10
        return struct.unpack(">3i", b[i:i + 12])
    except Exception:
        return (0, 100, 0)


def charger_iles(r):
    return {n: adaptateur.Ile(n, DONJON / n, r["distance_des_monstres"]) for n in r["depots"] if n != "socle"}


def fabriquer_datapack(r, les_iles, mesures, places, cible):
    pack = {"pack.mcmeta": en_json({"pack": {"description": "PortalRush : îles, portails et groupes (fabriqué par donjons.py)", "min_format": 107, "max_format": 9999}})}
    socle_f, socle_e, charger = adaptateur.socle(DONJON / "socle")
    f, etiquettes = {n: socle_f[n] for n in adaptateur.COMMUNES}, {}
    affinites_f, affinites_e = adaptateur.affinites(DONJON / "socle")
    f.update(affinites_f)
    for n, v in affinites_e.items():            # ce que les affinités ajoutent au moteur de chaque île
        if n.split(":")[0] in ("moteur", "gardes"): socle_e[n] = socle_e.get(n, []) + v
        elif not n.startswith("minecraft:"): etiquettes[n] = list(v)
    for p in (*adaptateur.SOCLE, adaptateur.AFFINITES): pack.update(adaptateur.autres_fichiers(DONJON / "socle" / "datapacks" / p))
    for ile in les_iles.values():
        i = ile.id
        pack.update(ile.reste())
        ile.moteur(socle_f, socle_e)
        for x in ile.a_dire: dire("  " + x)
        f.update(ile.f)
        charger += ile.charger
        for n, v in ile.partagees.items(): etiquettes[n] = etiquettes.get(n, []) + v
        if i != "gloutonnoir": f[f"{i}:habitants/chef/victoire"] = f[f"{i}:habitants/chef/victoire"] + [f"function donjons:ile/{i}/fini with storage donjons:ici c"]
    if "gloutonnoir" in les_iles:
        etiquettes["gloutonnoir:niveau_suivant"] = ["donjons:ile/gloutonnoir/anneau"]
        for n, ls in f.items():         # le tube n'ouvre le Goulot que dans Gloutonnoir
            if n.startswith("gloutonnoir:armes/"):
                f[n] = [l.replace("execute ", 'execute if data storage donjons:ici {c:{ile:"gloutonnoir"}} ', 1) if " function gloutonnoir:trou/" in l else l for l in ls]
    f["donjons:charger_iles"] = charger
    decors, signatures = {}, {}
    for i in les_iles:
        try: fichiers, fonctions = terrains.decorer(TERRAINS, i, places[i], MONDE / "dimensions" / "minecraft" / "overworld" / "region", regles.bloc_arche(i, r["portails"][i]["axe"]), 5141)
        except Exception as e:          # un décor raté ne doit pas empêcher le serveur de démarrer
            dire(f"{i} : décor du portail impossible ({type(e).__name__} : {e}). Le portail marche quand même.")
            fichiers, fonctions = {}, {}
        pack.update(fichiers); decors.update(fonctions)
        signatures[i] = hashlib.sha1(b"".join(fichiers.values()) + str(places[i]).encode()).hexdigest()[:8]
    decors.update(terrains.anciens(TERRAINS, decors, pack, 5141))
    for i in les_iles:
        if f"{i}:depart" in f: f[f"{i}:depart"] = regles.repere_au_depart(f[f"{i}:depart"])
    f.update(regles.construire(les_iles, base_de_la_map(), mesures, decors, signatures, places))
    etiquettes["minecraft:load"] = ["donjons:charger_iles", *affinites_e.get("minecraft:load", []), "donjons:charger"]
    etiquettes["minecraft:tick"] = ["donjons:tick", *affinites_e.get("minecraft:tick", [])]
    f = leger.alleger(f)
    for n, ls in f.items():
        e, p = n.split(":")
        pack[f"data/{e}/function/{p}.mcfunction"] = ("\n".join(ls) + "\n").encode()
    for n, v in etiquettes.items():
        e, p = n.split(":")
        pack[f"data/{e}/tags/function/{p}.json"] = en_json({"values": v})
    d = "data/donjons/"
    pack[d + "advancement/joueur.json"] = en_json({"criteria": {"ici": {"trigger": "minecraft:location"}}, "rewards": {"function": "donjons:joueur/isole"}})
    pack[d + "predicate/accroupi.json"] = en_json({"type": "minecraft:entity_properties", "entity": "this", "predicate": {"flags": {"is_sneaking": True}}})
    pack[d + "dimension_type/ile.json"] = (ICI / "monde_vide" / "ile.json").read_bytes()
    pack[d + "worldgen/noise_settings/vide.json"] = (ICI / "monde_vide" / "vide.json").read_bytes()
    dimension = lambda ciel: en_json({"type": f"donjons:{ciel}", "generator": {"type": "minecraft:noise", "settings": "donjons:vide", "biome_source": {"type": "minecraft:fixed", "biome": "minecraft:the_void"}}})
    for i in les_iles:
        ciel = ICI / "monde_vide" / f"ciel_{i}.json"          # une île peut avoir son propre ciel (Malenuit : toujours la nuit)
        if ciel.exists(): pack[f"{d}dimension_type/ciel_{i}.json"] = ciel.read_bytes()
        for k in range(1, r["copies_par_ile"] + 1): pack[f"{d}dimension/{i}_{k}.json"] = dimension(ciel.stem if ciel.exists() else "ile")
    ecrire_zip(cible, pack)
    dire(f"Datapack prêt : {len(f)} fonctions, {len(les_iles) * r['copies_par_ile']} copies possibles.")


def fabriquer_textures(les_iles, dessins, cible):
    """Un seul pack pour les joueurs : toutes les îles, les portails et l'affichage du groupe."""
    fichiers = {}
    for dossier in [*(x.dossier for x in les_iles.values()), DONJON / "socle"]:
        for p in sorted((dossier / "resourcepacks").iterdir()) if (dossier / "resourcepacks").is_dir() else ():
            for g in (p / "assets").rglob("*"):
                if g.is_file(): fichiers.setdefault(g.relative_to(p).as_posix(), g.read_bytes())
    for g in (ICI / "textures").rglob("*"):
        if g.is_file(): fichiers[g.relative_to(ICI / "textures").as_posix()] = g.read_bytes()
    fichiers.update(dessins)
    ecrire_zip(cible, fichiers)
    dire(f"Pack de textures prêt : {cible.stat().st_size / 1e6:.1f} Mo.")


def adresse_reseau():
    """L'adresse de ce PC sur la connexion de la maison, celle que les autres ordinateurs peuvent joindre."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("192.0.2.1", 9))                   # n'envoie rien : sert seulement à savoir par où ce PC sort
            return s.getsockname()[0]
    except OSError: return "127.0.0.1"


def partager_textures(zipf, sha, r):
    """Adresse où les joueurs téléchargent le pack : celle des réglages, ou un petit serveur ici."""
    if r["adresse_du_pack"]: return r["adresse_du_pack"]
    b = zipf.read_bytes()

    class Page(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path != f"/{sha}.zip": return self.send_error(404)
            self.send_response(200)
            self.send_header("Content-Type", "application/zip")
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)

        def log_message(self, *a): pass
    s = ThreadingHTTPServer(("0.0.0.0", r["port_du_pack"]), Page)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    # 127.0.0.1 veut dire « ce PC » : un autre joueur irait chercher le pack chez lui et serait refusé.
    hote = r["adresse_publique"]
    if hote in ("", "127.0.0.1", "localhost"): hote = adresse_reseau()
    return f"http://{hote}:{r['port_du_pack']}/{sha}.zip"


# ------------------------------------------------------------------------------------------ copies des mondes
UUID = re.compile(rb"\x0b\x00\x04UUID\x00\x00\x00\x04.{16}", re.S)


def nouvelles_identites(b):
    """Chaque statue garde sa place, mais reçoit une identité neuve : deux copies peuvent être ouvertes ensemble."""
    def neuf(_):
        u = bytearray(os.urandom(16))
        u[6], u[8] = u[6] & 15 | 64, u[8] & 63 | 128
        return b"\x0b\x00\x04UUID\x00\x00\x00\x04" + bytes(u)
    corps, table, sec = [], bytearray(4096), 2
    for i in range(1024):
        o = struct.unpack_from(">I", b, 4 * i)[0]
        if not o: continue
        p = (o >> 8) * 4096
        n, c = struct.unpack_from(">IB", b, p)
        d = b[p + 5:p + 4 + n]
        if c == 1: import gzip; d = gzip.decompress(d)
        elif c == 2: d = zlib.decompress(d)
        elif c != 3: return b                                 # compression inconnue : on n'y touche pas
        d = zlib.compress(UUID.sub(neuf, d), 6)
        q = struct.pack(">IB", len(d) + 1, 2) + d
        k = (len(q) + 4095) // 4096
        struct.pack_into(">I", table, 4 * i, sec << 8 | k)
        corps.append(q + bytes(k * 4096 - len(q)))
        sec += k
    return bytes(table) + b[4096:8192] + b"".join(corps)


def copier_monde(source, ile, k):
    """Pose les fichiers d'une île dans la dimension donjons:<ile>_<k>. Rien n'est visible avant que tout soit copié."""
    cible, neuf = COPIES / f"{ile}_{k}", COPIES / f".neuf_{ile}_{k}"
    shutil.rmtree(neuf, ignore_errors=True)
    for d in ("region", "entities"):
        if not (source / d).is_dir(): continue
        (neuf / d).mkdir(parents=True)
        for f in (source / d).glob("*.mca"):
            b = f.read_bytes()
            (neuf / d / f.name).write_bytes(nouvelles_identites(b) if d == "entities" and b else b)
    if cible.exists() and not effacer_monde(ile, k): raise OSError(f"{cible.name} est encore ouvert")
    neuf.rename(cible)


def encore_ouvert(dossier):
    """Sous Linux, renommer un dossier ouvert réussit : on regarde donc qui s'en sert. Sous Windows, le renommage échoue."""
    if os.name == "nt": return False
    chemin = str(dossier) + "/"
    for p in Path("/proc").glob("[0-9]*/fd/*"):
        try:
            if os.readlink(p).startswith(chemin): return True
        except OSError: pass
    return False


def coffres_manquants(dossier, ile):
    """Coffres de la fiche de l'île absents des fichiers de la copie : le serveur ne les a pas encore enregistrés."""
    attendus = collections.Counter((c["x"] >> 4, c["z"] >> 4) for c in json.loads((DONJON / ile / "ile.json").read_text(encoding="utf-8")).get("coffres", []))
    manque = 0
    for (x, z), n in attendus.items():
        f = dossier / "region" / f"r.{x >> 5}.{z >> 5}.mca"
        b = f.read_bytes() if f.exists() else b""
        i = 4 * ((x & 31) + 32 * (z & 31))
        p = int.from_bytes(b[i:i + 3], "big") * 4096
        t = b""
        if p and p + 5 <= len(b):
            t = b[p + 5:p + 4 + int.from_bytes(b[p:p + 4], "big")]
            try: t = zlib.decompress(t, 47) if b[p + 4] in (1, 2) else t
            except zlib.error: t = b""
        manque += max(0, n - t.count(b"LootTable"))
    return manque


def effacer_monde(ile, k):
    """Efface une copie. Renvoie False si le serveur s'en sert encore."""
    cible, vieux = COPIES / f"{ile}_{k}", COPIES / f".vieux_{ile}_{k}_{time.time_ns()}"
    if not cible.exists(): return True
    if encore_ouvert(cible): return False
    try: cible.rename(vieux)
    except OSError: return False
    shutil.rmtree(vieux, ignore_errors=True)
    return True


def empreinte(ile, version):
    return hashlib.sha1((version + "|atelier 2").encode()).hexdigest()


# ------------------------------------------------------------------------------------------ le serveur Horizon
def trouver_horizon(r):
    exe = "horizon-server" + (".exe" if os.name == "nt" else "")
    if r["horizon"]:
        p = Path(r["horizon"])
        p = p / exe if p.is_dir() else p
        if p.exists(): return p
        raise SystemExit(f"reglages.json : {p} n'existe pas.")
    base = Path(os.environ.get("APPDATA", Path.home() / ".local/share")) / "horizon-launcher"
    choix = [p for p in list((base / "versions").glob("*/" + exe)) + list((base / "server-runtime").glob("current/" + exe))
             if p.parent.name == "current" or (p.parent / ".local").exists()]
    if not choix: raise SystemExit("Horizon n'est pas installé : ouvre le lanceur Horizon, lance le jeu une fois, puis recommence.")
    return max(choix, key=lambda p: p.stat().st_mtime)


def regler_serveur(adresse, sha):
    """Inscrit dans server.toml ce dont les donjons ont besoin. Le reste du fichier est à toi."""
    f = RACINE / "server.toml"
    t = f.read_text(encoding="utf-8")
    voulu = {"resource-pack": json.dumps(adresse), "resource-pack-sha1": json.dumps(sha), "require-resource-pack": "true",
             "resource-pack-prompt": json.dumps('{"text":"Les îles, les monstres et l\'affichage du groupe sont dans ce pack."}', ensure_ascii=False),
             "pause-when-empty-seconds": "0"}
    if "[properties]" not in t: t += "\n[properties]\n"
    tete, reste = t.split("[properties]", 1)
    m = re.search(r"(?m)^\[", reste)
    corps, suite = (reste[:m.start()], reste[m.start():]) if m else (reste, "")
    for k, v in voulu.items():
        corps = re.sub(rf"(?m)^{re.escape(k)} *=.*\n?", "", corps)
    corps = "\n" + "".join(f"{k} = {v}\n" for k, v in voulu.items()) + corps.lstrip("\n")
    f.write_text(tete + "[properties]" + corps + suite, encoding="utf-8")


class Console:
    """Les commandes passent par l'adresse locale que horizon-server ouvre pour ce PC seulement (.horizon/api.json)."""

    def __init__(self): self.acces = None

    def demander(self, chemin, corps=None):
        if not self.acces: self.acces = json.loads((RACINE / ".horizon" / "api.json").read_text(encoding="utf-8"))
        adresse = self.acces["address"]
        q = urllib.request.Request((adresse if adresse.startswith("http") else "http://" + adresse) + chemin,
                                   data=None if corps is None else json.dumps(corps).encode(),
                                   headers={"Authorization": "Bearer " + self.acces["token"], "Content-Type": "application/json"})
        with urllib.request.urlopen(q, timeout=30) as r: return r.read()

    def commande(self, ligne):
        r = json.loads(self.demander("/api/v1/command", {"line": ligne}))
        if "error" in r: raise ValueError(r["error"])
        return "\n".join(r["output"])

    def ouvertes(self):
        """Les copies ouvertes en ce moment. Contrairement à une commande, ça n'écrit rien dans la console."""
        return set(re.findall(r'horizon_loaded_chunks\{dimension="donjons:(\w+)"\}', self.demander("/api/v1/metrics/prometheus").decode()))

    def prete(self):
        try: return json.loads(self.demander("/api/v1/status")).get("phase") == "running"
        except (OSError, ValueError, KeyError): self.acces = None; return False


def lire_snbt(t):
    """Lit la réponse de « data get » : juste ce qu'il faut (objets, listes, nombres, textes)."""
    p = 0

    def blanc():
        nonlocal p
        while p < len(t) and t[p] in " \n\t,:": p += 1

    def valeur():
        nonlocal p
        blanc()
        c = t[p]
        if c == "{":
            p += 1; d = {}
            while True:
                blanc()
                if t[p] == "}": p += 1; return d
                k = valeur(); d[str(k)] = valeur()
        if c == "[":
            p += 1; l = []
            if t[p:p + 2] in ("I;", "B;", "L;"): p += 2
            while True:
                blanc()
                if t[p] == "]": p += 1; return l
                l.append(valeur())
        if c in "\"'":
            q = p + 1; s = ""
            while t[q] != c:
                if t[q] == "\\": q += 1
                s += t[q]; q += 1
            p = q + 1; return s
        m = re.compile(r"[^\s,:{}\[\]]+").match(t, p); p = m.end(); s = m.group(0)
        n = re.fullmatch(r"(-?\d+)[bsLl]?", s)
        return int(n.group(1)) if n else s
    return valeur()


class Gardien:
    """Garde des copies d'avance, prépare les îles neuves et efface les copies terminées."""

    def __init__(self, r, versions, commande):
        self.r, self.versions, self.commande = r, versions, commande
        self.iles = [n for n in r["depots"] if n != "socle"]
        self.sales = {}                                # copies à effacer dès que le serveur les a lâchées
        self.ateliers = {}                             # île -> numéro de la copie où on la prépare
        self.a_ranger = {}                             # copies préparées, pas encore enregistrées en entier : heure du dernier essai

    def pret(self, i): return DONJON / i / "pret"

    def est_prete(self, i):
        f = self.pret(i) / "empreinte.txt"
        return f.exists() and f.read_text() == empreinte(i, self.versions[i])

    def demarrer(self):
        shutil.rmtree(COPIES, ignore_errors=True)      # avant l'ouverture du serveur : plus personne n'est dedans
        COPIES.mkdir(parents=True, exist_ok=True)

    def ouvrir(self):
        self.commande("function donjons:programme/demarrage")
        for i, p in self.r["portails"].items():
            if i in self.iles:
                self.commande(f"function donjons:portail/premier {{ile:\"{i}\",axe:\"{p['axe']}\",x:{p['x']},y:{p['y']},z:{p['z']},rx:{p['rx']},rz:{p['rz']},yaw:{p['yaw']}}}")
        for i in self.iles:
            if not self.est_prete(i):
                k = self.r["copies_par_ile"]
                dire(f"{i} : je monte les bâtiments et remplis les coffres, une fois pour toutes...")
                copier_monde(DONJON / i / "monde" / "dimensions" / "minecraft" / "overworld", i, k)
                self.commande(f"function donjons:atelier/commencer {{ile:\"{i}\",k:{k}}}")
                self.ateliers[i] = k

    def etat(self):
        t = self.commande("data get storage donjons:etat")
        return lire_snbt(t[t.index("{"):])

    def tour(self, ouvertes=()):
        e = self.etat()
        for a in e.get("effacer", []):
            i, k = a["ile"], a["k"]
            if a.get("pret"): self.a_ranger[i, k] = 0
            else: self.sales[i, k] = time.time()
            self.commande("data remove storage donjons:etat effacer[0]")
        essais = [c for c, quand in self.a_ranger.items() if time.time() - quand > 20]
        if essais:                                     # sans cela, une partie des coffres n'est pas encore sur le disque
            self.commande("save-all flush")
            for i, k in essais:
                self.a_ranger[i, k] = time.time()
                manque = coffres_manquants(COPIES / f"{i}_{k}", i)
                if manque: dire(f"{i} : {manque} coffres pas encore enregistrés, je réessaie dans 20 secondes."); continue
                self.finir_atelier(i, k)
                del self.a_ranger[i, k]
                self.sales[i, k] = time.time()
        for (i, k), depuis in list(self.sales.items()):
            if effacer_monde(i, k):
                del self.sales[i, k]
                dire(f"{i} n°{k} : copie effacée.")
            elif time.time() - depuis > 120:
                dire(f"{i} n°{k} : encore ouverte, je réessaierai.")
                self.sales[i, k] = time.time()
        pris = {(a["ile"], a["k"]) for l in ("actifs", "fermes", "effacer") for a in e.get(l, [])} | set(self.sales) | {(i, k) for i, k in self.ateliers.items()}
        for i in self.iles:
            if not self.est_prete(i): continue
            prets = set(e.get("prets", {}).get(i, []))
            for k in range(1, self.r["copies_par_ile"] + 1):
                if len(prets) >= self.r["copies_d_avance"]: break
                if k in prets or (i, k) in pris or f"{i}_{k}" in ouvertes: continue
                try: copier_monde(self.pret(i), i, k)
                except OSError as x: dire(f"{i} n°{k} : {x}"); continue
                self.commande(f"data modify storage donjons:etat prets.{i} append value {k}")
                prets.add(k)

    def finir_atelier(self, i, k):
        source, cible = COPIES / f"{i}_{k}", self.pret(i)
        shutil.rmtree(cible, ignore_errors=True)
        for d in ("region", "entities"):
            if (source / d).is_dir(): shutil.copytree(source / d, cible / d)
        (cible / "empreinte.txt").write_text(empreinte(i, self.versions[i]))
        self.ateliers.pop(i, None)
        dire(f"{i} : prête. Les portails peuvent s'ouvrir.")


# ------------------------------------------------------------------------------------------ tout ensemble
def preparer(r):
    """Îles à jour, puis datapack et pack de textures, refaits seulement si quelque chose a changé."""
    DONJON.mkdir(exist_ok=True)
    for i in [i for i in r["depots"] if i != "socle" and i not in r["portails"]]:
        dire(f"{i} : pas encore de portail. Ajoute sa place dans « portails » de reglages.json. En attendant, je laisse cette île de côté.")
        del r["depots"][i]
    versions = {n: recuperer(n, d) for n, d in r["depots"].items()}
    datapack, textures, note = MONDE / "datapacks" / "portalrush-donjons.zip", SORTIE / "portalrush-textures.zip", SORTIE / "etat.txt"
    places = terrains.places(r, MONDE)
    h = hashlib.sha1(json.dumps([versions, r["copies_par_ile"], base_de_la_map(), places]).encode())
    for g in sorted(ICI.rglob("*")):
        if g.is_file() and "__pycache__" not in g.parts: h.update(g.relative_to(ICI).as_posix().encode() + g.read_bytes())
    if not (datapack.exists() and textures.exists() and note.exists() and note.read_text() == h.hexdigest()):
        les_iles = charger_iles(r)
        dessins, mesures = maquettes.toutes({i: x.dossier for i, x in les_iles.items()})
        fabriquer_datapack(r, les_iles, mesures, places, datapack)
        fabriquer_textures(les_iles, dessins, textures)
        note.write_text(h.hexdigest())
    return versions, textures, hashlib.sha1(textures.read_bytes()).hexdigest()


def main():
    r = reglages()
    versions, zipf, sha = preparer(r)
    if sys.argv[1:] == ["preparer"]: return
    exe = trouver_horizon(r)
    if not (RACINE / "server.toml").exists():
        dire("Premier lancement : réponds aux questions du serveur Horizon.")
        subprocess.run([str(exe), "init", "--dir", str(RACINE)], check=True)
    regler_serveur(partager_textures(zipf, sha, r), sha)
    console = Console()
    g = Gardien(r, versions, console.commande)
    g.demarrer()
    (RACINE / ".horizon" / "api.json").unlink(missing_ok=True)
    jeu = subprocess.Popen([str(exe), "run", "--dir", str(RACINE)])
    ouvert, avant, change = False, set(), 0.0
    try:
        while jeu.poll() is None:
            time.sleep(2)
            try:
                if not console.prete(): ouvert = False; continue
                if not ouvert:
                    g.ouvrir(); ouvert, change = True, time.time()
                    dire("Tout est en place. Tape stop pour arrêter le serveur.")
                    port = re.search(r"(?m)^port *= *(\d+)", (RACINE / "server.toml").read_text(encoding="utf-8"))
                    dire(f"Adresse pour un joueur sur la même connexion : {adresse_reseau()}:{port[1] if port else 25565}")
                # On ne pose des questions au serveur que si une copie vient de s'ouvrir ou de se fermer.
                copies = console.ouvertes()
                if copies != avant: avant, change = copies, time.time()
                if time.time() - change < 60 or g.ateliers or g.sales: g.tour(copies)
            except (OSError, ValueError, KeyError, IndexError) as e:
                if jeu.poll() is None: dire("Souci passager :", e)
    except KeyboardInterrupt:
        pass
    jeu.wait()


if __name__ == "__main__":
    main()
