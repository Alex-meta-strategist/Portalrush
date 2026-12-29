"""python fabriquer.py <dossier region du monde, sans la sortie> <sortie.zip> : fabrique le datapack de la sortie du trou à slime."""
import hashlib, json, sys, zipfile
from pathlib import Path
import monde, sortie
reg, cible = sys.argv[1:3]
M = monde.Monde(reg)
blocs = sortie.forme(M.nom)
blocs = {p: b for p, b in blocs.items() if M.etat(*p) != b}
avant = {p: M.etat(*p) for p in blocs}
version = hashlib.sha1(json.dumps(sorted(map(str, blocs.items()))).encode()).hexdigest()[:10]
O, N = "execute in minecraft:overworld ", "sortie_slime"
ordre = lambda d: sorted(d.items(), key=lambda q: (q[0][1], q[0]))
xs, zs = [p[0] for p in blocs], [p[2] for p in blocs]
zone = f"{min(xs)} {min(zs)} {max(xs)} {max(zs)}"
coins = sorted({(cx, cz) for cx in range(min(xs) >> 4, (max(xs) >> 4) + 1) for cz in range(min(zs) >> 4, (max(zs) >> 4) + 1)})
def attendre(nom): return [O + f"run forceload add {zone}"] + [O + f"unless loaded {cx * 16 + 8} 253 {cz * 16 + 8} run return run schedule function {N}:{nom} 10t replace" for cx, cz in coins]
f = {
 "charger": ["# Au démarrage : pose la sortie une seule fois par version.",
             f'execute if data storage {N}:etat {{version:"{version}"}} run return run schedule function {N}:reparer 180s replace',
             f'execute if data storage {N}:etat {{version:"retiree"}} run return 0',
             f"schedule function {N}:poser 40s replace"],
 "installer": ["# /function sortie_slime:installer : pose (ou repose) la sortie", f"schedule function {N}:poser 1t replace"],
 "retirer": ["# /function sortie_slime:retirer : remet la grotte comme avant", f"schedule clear {N}:poser", f"schedule function {N}:remettre 1t replace"],
 "poser": attendre("poser") + [O + f"run setblock {x} {y} {z} minecraft:{b} replace" for (x, y, z), b in ordre(blocs)]
          + [f'data modify storage {N}:etat version set value "{version}"', "# 15 secondes pour que le jeu calcule la lumière avant de ranger ces tronçons", f"schedule function {N}:ranger 15s replace"],
 "remettre": attendre("remettre") + [O + f"run setblock {x} {y} {z} minecraft:{b} replace" for (x, y, z), b in ordre(avant)]
          + [f'data modify storage {N}:etat version set value "retiree"', f"schedule function {N}:ranger 15s replace"],
 "reparer": ["# À chaque démarrage : si le décor de Malenuit a été reposé, il a pu percer ces quelques murs.", *attendre("reparer")]
          + [O + f"if block {x} {y} {z} minecraft:{v} run setblock {x} {y} {z} minecraft:{blocs[x, y, z]}" for x, y, z in sortie.VOISINS if blocs.get((x, y, z), "air") not in ("air", "light[level=13]") for v in ("air", "light")]
          + [f"schedule function {N}:ranger 15s replace"],
 "ranger": [O + f"run forceload remove {zone}"]}
d = {f"data/{N}/function/{k}.mcfunction": "\n".join(v) + "\n" for k, v in f.items()}
d["data/minecraft/tags/function/load.json"] = json.dumps({"values": [f"{N}:charger"]})
d["pack.mcmeta"] = json.dumps({"pack": {"description": "Portalrush : la sortie du trou à slime", "min_format": 107, "max_format": 9999}}, ensure_ascii=False)
with zipfile.ZipFile(cible, "w", zipfile.ZIP_DEFLATED) as z:
    for k in sorted(d): z.writestr(zipfile.ZipInfo(k, (2026, 1, 1, 0, 0, 0)), d[k].encode(), zipfile.ZIP_DEFLATED)
json.dump([[*p, b] for p, b in ordre(blocs)], open(Path(cible).with_suffix(".json"), "w"))
print(version, len(blocs), "blocs,", zone)
