"""Le terrain de la map autour des portails : le lire, le garder tel qu'il était, et préparer les décors en blocs.

Avant le premier décor, le terrain d'origine est rangé dans .donjons/terrains (un fichier par endroit). On peut donc toujours le remettre.
"""
import base64, gzip, json, re, struct, zlib
from pathlib import Path
import decors, maquettes

RAYON, BAS, HAUT = 80, -24, 40
COTE = 2 * RAYON + 1
DIAMANT = re.compile(r"^(red|white|purple)_stained_glass$|^pearlescent_froglight$")


def emballer(pal, g): return {"pal": pal, "g": base64.b64encode(zlib.compress(struct.pack(f"<{len(g)}H", *g), 9)).decode()}
def deballer(b): g = zlib.decompress(base64.b64decode(b["g"])); return [b["pal"][i] for i in struct.unpack(f"<{len(g) // 2}H", g)]


def nom(e):
    """« oak_log[axis=y] » pour un bloc du fichier de monde."""
    n = maquettes.nom_bloc(e).split(":")[-1]
    p = (e.get("Properties") or e.get("properties")) if isinstance(e, dict) else None
    return n + ("[" + ",".join(f"{k}={v}" for k, v in sorted(p.items())) + "]" if p else "")


def lire(regions, x, y, z):
    """Tous les blocs de la boîte autour de (x, y, z), dans l'ordre y, z, x."""
    chunks = {}
    for cx in range((x - RAYON) >> 4, ((x + RAYON) >> 4) + 1):
        for cz in range((z - RAYON) >> 4, ((z + RAYON) >> 4) + 1):
            f = Path(regions) / f"r.{cx >> 5}.{cz >> 5}.mca"
            if not f.exists(): continue
            with f.open("rb") as r:
                r.seek(4 * ((cx & 31) + (cz & 31) * 32)); o = struct.unpack(">I", r.read(4))[0] >> 8
                if not o: continue
                r.seek(o * 4096); n = struct.unpack(">I", r.read(4))[0]; r.read(1)
                c = maquettes.nbt(maquettes.deplier(r.read(n - 1)))
            for s in c.get("sections", []):
                e = s.get("block_states") or {}
                if e.get("palette"): chunks[cx, s["Y"], cz] = ([nom(b) for b in e["palette"]], e.get("data"))
    pal, g = {}, []
    for yy in range(y + BAS, y + HAUT):
        for zz in range(z - RAYON, z + RAYON + 1):
            for xx in range(x - RAYON, x + RAYON + 1):
                p, d = chunks.get((xx >> 4, yy >> 4, zz >> 4), (["air"], None))
                if d and len(p) > 1:
                    bits = max(4, (len(p) - 1).bit_length()); q, m = divmod((yy & 15) << 8 | (zz & 15) << 4 | xx & 15, 64 // bits)
                    b = p[d[q] >> m * bits & (1 << bits) - 1]
                else: b = p[0]
                g.append(pal.setdefault(b, len(pal)))
    return (list(pal), g) if chunks else None


def places(r, monde):
    """{île: (x, y, z, (devant x, devant z))} : là où sera chaque portail une fois le serveur lancé (voir portail/premier)."""
    f, note = monde / "data" / "donjons" / "command_storage.dat", {}
    if f.exists():
        d = maquettes.nbt(maquettes.deplier(f.read_bytes()))
        note = d.get("data", d).get("contents", {}).get("portails", {})
    res, signe = {}, lambda v: (v > 0) - (v < 0)
    for i, p in r["portails"].items():
        ici, prevu = note.get(i), note.get("prevu", {}).get(i)
        if ici and prevu and all(prevu[a] == p[a] for a in "xyz"): res[i] = (ici["x"], ici["y"], ici["z"], (signe(ici["sx"] - ici["x"]), signe(ici["sz"] - ici["z"])))
        else: res[i] = (p["x"], p["y"], p["z"], (signe(p["rx"]), signe(p["rz"])))
    return res


class Terrain:
    """Un endroit de la map, comme il était avant le portail."""

    def __init__(self, cle, x, y, z, boite, touche, arche=()):
        self.cle, self.x, self.y, self.z, self.blocs = cle, x, y, z, deballer(boite)
        self.arche = {tuple(a) for a in arche}
        self.touche = {tuple(t) for t in touche}                     # tout ce qu'un décor a déjà changé ici

    def indice(self, x, y, z):
        a, v, c = x - self.x + RAYON, y - self.y - BAS, z - self.z + RAYON
        return (v * COTE + c) * COTE + a if 0 <= a < COTE and 0 <= c < COTE and 0 <= v < HAUT - BAS else None

    def brut(self, x, y, z):
        i = self.indice(x, y, z)
        return "air" if i is None else self.blocs[i]

    def bloc(self, x, y, z): return re.sub(r"\[(axis=y|snowy=false|level=0)\]$", "", self.brut(x, y, z))


def ouvrir(dossier, ile, x, y, z, regions, arche):
    """Le terrain rangé, ou lu dans le monde la première fois. arche : {(dx, dy, dz)} des blocs du portail."""
    cle = f"{ile}_{x}_{y}_{z}"; f = dossier / f"{cle}.json.gz"
    if f.exists(): d = json.loads(gzip.decompress(f.read_bytes()))
    else:
        lu = lire(regions, x, y, z)
        if not lu: return None
        t = Terrain(cle, x, y, z, emballer(*lu), [])
        connus = json.loads((Path(__file__).parent / "sous_les_portails.json").read_text(encoding="utf-8")).get(cle)
        if connus:
            g = iter(deballer(connus))
            for v in range(-6, 20):
                for c in range(-6, 7):
                    for a in range(-6, 7): t.blocs[t.indice(x + a, y + v, z + c)] = next(g)
        elif t.bloc(x, y - 1, z) == t.bloc(x + 1, y - 1, z) != "grass_block" and t.bloc(x, y + 8, z) != "air":      # portail posé en jeu : on l'enlève
            for a, v, c in arche: t.blocs[t.indice(x + a, y + v, z + c)] = "air" if v >= 0 else "grass_block[snowy=false]"
        pal = {}; g = [pal.setdefault(b, len(pal)) for b in t.blocs]
        d = {"x": x, "y": y, "z": z, "boite": emballer(list(pal), g), "touche": []}
        ranger(f, d)
    return Terrain(cle, x, y, z, d["boite"], d["touche"], d.get("arche", ()))


def ranger(f, d):
    f.parent.mkdir(parents=True, exist_ok=True)
    p = f.with_suffix(".tmp"); p.write_bytes(gzip.compress(json.dumps(d, separators=(",", ":")).encode(), mtime=0)); p.replace(f)


# ------------------------------------------------------------------------------------------ structures du jeu
def structure(blocs, version):
    """Un fichier de structure (« place template ») : ({(x, y, z): bloc}) -> (octets, coin)."""
    coin = [min(p[a] for p in blocs) for a in range(3)]; taille = [max(p[a] for p in blocs) - coin[a] + 1 for a in range(3)]
    s = lambda t: struct.pack(">H", len(t.encode())) + t.encode()
    ent = lambda n, v: b"\x03" + s(n) + struct.pack(">i", v)
    liste = lambda n, t, e: b"\x09" + s(n) + bytes([t]) + struct.pack(">i", len(e)) + b"".join(e)
    pal, lignes = {}, []
    for p, b in sorted(blocs.items(), key=lambda x: (x[0][1], x[0])):
        lignes.append(ent("state", pal.setdefault(b, len(pal))) + liste("pos", 3, [struct.pack(">i", p[a] - coin[a]) for a in range(3)]) + b"\0")
    def matiere(b):
        n, _, q = b.partition("[")
        pr = b"".join(b"\x08" + s(k) + s(v) for k, v in (x.split("=") for x in q[:-1].split(",") if x))
        return b"\x08" + s("Name") + s("minecraft:" + n) + (b"\x0a" + s("Properties") + pr + b"\0" if pr else b"") + b"\0"
    corps = b"\x0a\0\0" + ent("DataVersion", version) + liste("size", 3, [struct.pack(">i", t) for t in taille]) + liste("palette", 10, [matiere(b) for b in pal]) + liste("blocks", 10, lignes) + liste("entities", 0, []) + b"\0"
    return gzip.compress(corps, mtime=0), coin


def poser(quoi, cle, coin):
    """Le terrain d'origine est posé deux fois : la première enlève l'eau, qui durcit la poudre de béton voisine."""
    return [f"place template donjons:{quoi}/{cle} {coin[0]} {coin[1]} {coin[2]}"] * (2 if quoi == "origine" else 1)


def a_remettre(t, arche=()):
    """Ce qu'il faut reposer quand un portail s'en va : le sol, le diamant et la place du portail."""
    avant = {p: t.brut(*p) for p in t.touche}
    for q in {(a, v, c) for a in range(-6, 7) for v in range(-6, 20) for c in range(-6, 7)} | set(arche):
        b = t.brut(t.x + q[0], t.y + q[1], t.z + q[2])
        if q in arche or DIAMANT.match(b.split("[")[0]): avant[t.x + q[0], t.y + q[1], t.z + q[2]] = b
    return avant


def decorer(dossier, ile, place, regions, arche, version):
    """({chemin: octets} pour le datapack, {fonction: [lignes]}) du décor d'une île, à l'endroit de son portail."""
    x, y, z, devant = place
    t = ouvrir(dossier, ile, x, y, z, regions, arche)
    if not t: return {}, {}
    change = {p: b for p, b in decors.decor(ile, t.bloc, x, y, z, devant).items() if t.indice(*p) is not None}
    touche = t.touche | set(change)
    if touche != t.touche or not t.arche:
        f = dossier / f"{t.cle}.json.gz"; d = json.loads(gzip.decompress(f.read_bytes())); d["touche"], d["arche"] = sorted(touche), sorted(arche); ranger(f, d)
        t.touche = touche
    if not touche: return {}, {}
    for p in touche - set(change): change[p] = t.brut(*p)              # ce qu'un ancien décor avait changé et que celui-ci ne touche plus
    avant = a_remettre(t, arche)
    fichiers, fonctions = {}, {}
    for quoi, blocs in (("decor", change), ("origine", avant)):
        fichiers[f"data/donjons/structure/{quoi}/{t.cle}.nbt"], coin = structure(blocs, version)
        fonctions[f"donjons:portail/{quoi}/{t.cle}"] = poser(quoi, t.cle, coin)
    return fichiers, fonctions


def anciens(dossier, faits, pack, version):
    """Les endroits où un portail a été, pour pouvoir y remettre le terrain même si le programme a déjà prévu le suivant."""
    r = {}
    for f in sorted(dossier.glob("*.json.gz")):
        cle = f.name[:-8]; n = f"donjons:portail/origine/{cle}"
        if n in faits: continue
        d = json.loads(gzip.decompress(f.read_bytes())); t = Terrain(cle, d["x"], d["y"], d["z"], d["boite"], d["touche"], d.get("arche", ()))
        blocs = a_remettre(t, t.arche)
        if not blocs: continue
        pack[f"data/donjons/structure/origine/{cle}.nbt"], c = structure(blocs, version)
        r[n] = poser("origine", cle, c)
    return r
