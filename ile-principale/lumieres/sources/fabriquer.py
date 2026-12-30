"""fabriquer.py <portalrush-lumieres.zip installé> <l12.json> <sortie.zip> : enlève pour de bon les lumières de la falaise (z -9 à 38), entre Clignombre et Malenuit."""
import json, re, sys, zipfile
src, lst, dst = sys.argv[1:4]
Q = [tuple(p) for p in json.load(open(lst))]
O = "execute in minecraft:overworld "
with zipfile.ZipFile(src) as z: f = {n: z.read(n).decode() for n in z.namelist() if not n.endswith("/")}
D = "data/lumieres/function/"; anc = re.search(r'version:"(\w{10})"', f[D + "charger.mcfunction"])[1]; neuf = anc + "-2"
n = 0
for k in f:
    if k.startswith(D + "poser/"):
        l = f[k].splitlines(); r = [x for x in l if not any(f" setblock {a} {b} {c} minecraft:light" in x for a, b, c in Q)] if "setblock" in f[k] else l
        n += len(l) - len(r); f[k] = "\n".join(r) + "\n"
assert n == len(Q), (n, len(Q))
f[D + "poser/fin.mcfunction"] = f[D + "poser/fin.mcfunction"].replace(anc, neuf); assert neuf in f[D + "poser/fin.mcfunction"]
x0, x1, z0, z1 = min(p[0] for p in Q), max(p[0] for p in Q), min(p[2] for p in Q), max(p[2] for p in Q)
C = [(a, c) for a in range(x0 >> 4, (x1 >> 4) + 1) for c in range(z0 >> 4, (z1 >> 4) + 1)]
f[D + "falaise.mcfunction"] = "\n".join(["# Demande du créateur (2026-12-29) : plus de lumières sur la falaise entre Clignombre et Malenuit.", O + f"run forceload add {x0} {z0} {x1} {z1}"]
    + [O + f"unless loaded {a * 16 + 8} 260 {c * 16 + 8} run return run schedule function lumieres:falaise 10t replace" for a, c in C]
    + [O + f"if block {a} {b} {c} minecraft:light[level=12] run setblock {a} {b} {c} minecraft:air" for a, b, c in Q]
    + ["# le jeu a 10 secondes pour recalculer la lumière avant de ranger ces tronçons", "schedule function lumieres:falaise_fin 200t replace"]) + "\n"
f[D + "falaise_fin.mcfunction"] = O + f"run forceload remove {x0} {z0} {x1} {z1}\n" + f'data modify storage lumieres:etat version set value "{neuf}"\n'
f[D + "charger.mcfunction"] = f"""# Au chargement : pose les lumières une seule fois, après les portails des donjons.
execute if data storage lumieres:etat {{version:"{neuf}"}} run return 0
execute if data storage lumieres:etat {{version:"retiree"}} run return 0
execute if data storage lumieres:etat {{version:"{anc}"}} run return run schedule function lumieres:falaise 120s replace
schedule function lumieres:poser/1 120s replace
"""
with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
    for k in sorted(f): z.writestr(zipfile.ZipInfo(k, (2026, 1, 1, 0, 0, 0)), f[k], zipfile.ZIP_DEFLATED)
print(anc, "->", neuf, len(Q), "lumières", len(C), "tronçons", x0, x1, z0, z1)
