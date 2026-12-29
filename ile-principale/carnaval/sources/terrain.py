"""Relève dans la carte (lue par lire.py) le sol de la zone, le diamant vert et les blocs d'avant.  python terrain.py carte.npz"""
import json, sys, numpy as np
from pathlib import Path
D = Path(__file__).resolve().parent / "donnees"; d = np.load(sys.argv[1]); V = d["V"]; n = [str(s) for s in d["noms"]]
g = lambda x, y, z: n[V[y + 64, z + 256, x + 640]]
diam = [[x, y, z] for x in range(-222, -209) for z in range(93, 106) for y in range(248, 272) if "stained_glass" in g(x, y, z) or "froglight" in g(x, y, z)]
D.mkdir(exist_ok=True)
transp = lambda b: b == "air" or "glass" in b or "froglight" in b or b.startswith("light[") or b == "light" or b in ("short_grass", "fern") or "leaves" in b
sol = {}
for x in range(-340, -190):
    for z in range(36, 170):
        for y in range(262, 205, -1):
            if not transp(g(x, y, z)): sol[f"{x} {z}"] = y; break
(D / "sol.json").write_text(json.dumps({"sol": sol, "diamant": diam}))
if (D / "touche.json").exists():
    t = json.loads((D / "touche.json").read_text()); (D / "terrain.json").write_text(json.dumps({f"{x} {y} {z}": g(x, y, z) for x, y, z in t}))
    print(len(t), "blocs relevés")
print(len(diam), "blocs de diamant", len(sol), "colonnes")
