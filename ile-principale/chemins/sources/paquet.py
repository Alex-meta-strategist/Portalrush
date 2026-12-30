"""Fabrique le datapack portalrush-chemins-carnaval, à poser ou à retirer (même méthode que chemins/fabriquer.py)."""
import gzip, hashlib, json, struct, zipfile
from outils3d import *
NS = "chemins_carnaval"


def structure(blocs, version=5141):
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


def fabriquer(m, cible):
    change = {p: b for p, b in m.W.items() if b != m.avant(*p)}
    tuiles = {}
    for p, b in change.items(): tuiles.setdefault((p[2] // 32, p[0] // 32), {})[p] = b
    f, F, ordre = {}, {}, sorted(tuiles); O = "execute in minecraft:overworld "
    nom = lambda k: f"{k[1]}_{k[0]}".replace("-", "m")
    for k in ordre:
        f[f"data/{NS}/structure/pose/{nom(k)}.nbt"], _ = structure(tuiles[k]); f[f"data/{NS}/structure/origine/{nom(k)}.nbt"], _ = structure({p: m.avant(*p) for p in tuiles[k]})
    version = hashlib.sha1(b"".join(f[n] for n in sorted(f))).hexdigest()[:10]
    F["charger"] = ["# Au chargement du monde : si cette version des chemins n'est pas encore posée, on la pose.",
        f'execute if data storage {NS}:etat {{version:"{version}"}} run return 0', f'execute if data storage {NS}:etat {{version:"retiree"}} run return 0', f"schedule function {NS}:installer 60s replace"]
    boites = {k: (min(p[0] for p in tuiles[k]), min(p[2] for p in tuiles[k]), max(p[0] for p in tuiles[k]), max(p[2] for p in tuiles[k])) for k in ordre}
    for quoi, dossier in (("installer", "pose"), ("retirer", "origine")):
        F[quoi] = [f"# {'Pose les chemins du carnaval' if quoi == 'installer' else 'Enlève les chemins du carnaval et remet le terrain comme avant'}, une tuile après l'autre.", f"function {NS}:{quoi}/1"]
        for i, k in enumerate(ordre, 1):
            t = tuiles[k]; y0 = min(p[1] for p in t); x0, z0, x1, z1 = boites[k]; moi = f"{NS}:{quoi}/{i}"
            coins = {(x, z) for x in list(range(x0, x1, 16)) + [x1] for z in list(range(z0, z1, 16)) + [z1]}
            pose = O + f"run place template {NS}:{dossier}/{nom(k)} {x0} {y0} {z0}"
            F[f"{quoi}/{i}"] = [O + f"run forceload add {x0} {z0} {x1} {z1}"] + [O + f"unless loaded {x} 260 {z} run return run schedule function {moi} 10t replace" for x, z in sorted(coins)] + [
                pose] + ([pose] if quoi == "retirer" else []) + [f"schedule function {NS}:{quoi}/{i + 1 if i < len(ordre) else 'fin'} 3t replace"]
    F["ranger"] = ["# Le jeu a eu dix secondes pour calculer la lumière : on libère les tronçons."] + [O + f"run forceload remove {' '.join(map(str, boites[k]))}" for k in ordre]
    F["installer/fin"] = [f'data modify storage {NS}:etat version set value "{version}"', 'tellraw @a {text:"Les chemins du carnaval sont tracés.",color:"green"}', f"schedule function {NS}:ranger 200t replace"]
    F["retirer/fin"] = [f'data modify storage {NS}:etat version set value "retiree"', 'tellraw @a {text:"Les chemins du carnaval ont été retirés.",color:"yellow"}', f"schedule function {NS}:ranger 200t replace"]
    for n, L in F.items(): f[f"data/{NS}/function/{n}.mcfunction"] = ("\n".join(L) + "\n").encode()
    f["data/minecraft/tags/function/load.json"] = json.dumps({"values": [f"{NS}:charger"]}).encode()
    f["pack.mcmeta"] = json.dumps({"pack": {"description": "PortalRush : les chemins du carnaval", "min_format": 107, "max_format": 9999}}, ensure_ascii=False).encode()
    with zipfile.ZipFile(cible, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for n in sorted(f): zf.writestr(zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)), f[n], zipfile.ZIP_DEFLATED)
    return change, len(ordre), version
