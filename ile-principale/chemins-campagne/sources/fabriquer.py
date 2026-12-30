"""Fabrique le datapack portalrush-chemins : les chemins de campagne et le pont cassé, à poser ou à retirer."""
import gzip, hashlib, json, struct, sys, zipfile
from pathlib import Path
import numpy as np
from outils3d import *
import chemins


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
    t = Path(__file__).parent / "touche.json"                     # ce qu'une version précédente a changé : la suivante le remet en place
    for p in map(tuple, json.loads(t.read_text()) if t.exists() else []): change.setdefault(p, m.avant(*p))
    t.write_text(json.dumps(sorted(change), separators=(",", ":")))
    tuiles = {}
    for p, b in change.items(): tuiles.setdefault((p[2] // 32, p[0] // 32), {})[p] = b
    f, F, ordre = {}, {}, sorted(tuiles)
    nom = lambda k: f"{k[1]}_{k[0]}".replace("-", "m")
    for k in ordre:
        f[f"data/chemins/structure/pose/{nom(k)}.nbt"], _ = structure(tuiles[k]); f[f"data/chemins/structure/origine/{nom(k)}.nbt"], _ = structure({p: m.avant(*p) for p in tuiles[k]})
    version = hashlib.sha1(b"".join(f[n] for n in sorted(f))).hexdigest()[:10]
    F["charger"] = ["# Au chargement du monde : si cette version des chemins n'est pas encore posée, on la pose.",
        f'execute if data storage chemins:etat {{version:"{version}"}} run return 0', 'execute if data storage chemins:etat {version:"retiree"} run return 0', "schedule function chemins:installer 15s replace"]
    for quoi, dossier in (("installer", "pose"), ("retirer", "origine")):
        F[quoi] = [f"# {'Pose les chemins et le pont cassé' if quoi == 'installer' else 'Enlève les chemins et le pont, et remet le terrain comme avant'}, une tuile après l'autre.", f"function chemins:{quoi}/1"]
        for i, k in enumerate(ordre, 1):
            t = tuiles[k]; c = [min(p[a] for p in t) for a in range(3)]; x1, z1 = max(p[0] for p in t), max(p[2] for p in t); x0, _, z0 = c; moi = f"chemins:{quoi}/{i}"
            coins = {(x, z) for x in list(range(x0, x1, 16)) + [x1] for z in list(range(z0, z1, 16)) + [z1]}
            pose = f"execute in minecraft:overworld run place template chemins:{dossier}/{nom(k)} {c[0]} {c[1]} {c[2]}"
            F[f"{quoi}/{i}"] = [f"execute in minecraft:overworld run forceload add {x0} {z0} {x1} {z1}"] + [f"execute in minecraft:overworld unless loaded {x} 300 {z} run return run schedule function {moi} 10t replace" for x, z in sorted(coins)] + [
                pose] + ([pose] if quoi == "retirer" else []) + [f"execute in minecraft:overworld run forceload remove {x0} {z0} {x1} {z1}", f"schedule function chemins:{quoi}/{i + 1 if i < len(ordre) else 'fin'} 3t replace"]
    F["installer/fin"] = [f'data modify storage chemins:etat version set value "{version}"', 'tellraw @a {text:"Les chemins de campagne sont tracés.",color:"green"}']
    chutes = ("-80 80 -16 128", "64 32 112 80")                    # on garde les deux chutes actives le temps que l'eau descende
    F["installer/fin"] += [f"execute in minecraft:overworld run forceload add {c}" for c in chutes] + ["schedule function chemins:installer/calme 150s replace"]
    F["installer/calme"] = [f"execute in minecraft:overworld run forceload remove {c}" for c in chutes]
    F["retirer/fin"] = ['data modify storage chemins:etat version set value "retiree"', 'tellraw @a {text:"Les chemins et le pont cassé ont été retirés.",color:"yellow"}']
    for n, L in F.items(): f[f"data/chemins/function/{n}.mcfunction"] = ("\n".join(L) + "\n").encode()
    f["data/minecraft/tags/function/load.json"] = json.dumps({"values": ["chemins:charger"]}).encode()
    f["pack.mcmeta"] = json.dumps({"pack": {"description": "PortalRush : les chemins de campagne et le pont cassé", "min_format": 107, "max_format": 9999}}, ensure_ascii=False).encode()
    with zipfile.ZipFile(cible, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for n in sorted(f): zf.writestr(zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)), f[n], zipfile.ZIP_DEFLATED)
    return change, len(ordre), version


if __name__ == "__main__":
    d = np.load(Path(__file__).parent / "terrain_actuel.npz"); m, _, _ = chemins.batir(d["V"], [str(n) for n in d["noms"]])
    change, n, v = fabriquer(m, sys.argv[1] if len(sys.argv) > 1 else "portalrush-chemins.zip")
    print(len(change), "blocs,", n, "tuiles, version", v)
