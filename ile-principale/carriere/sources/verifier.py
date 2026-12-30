import sys, collections; from pathlib import Path; from outils3d import base; import decor, marche, paquet
from carriere import *
s = decor.batir(str(Path(__file__).resolve().parent / "donnees/zone.npz")); ok, vu = marche.controle(s); print("tout relié :", ok)
c, n, v = paquet.fabriquer(s, sys.argv[1]); print(len(c), "blocs", n, "tuiles", v)
rem = collections.Counter(base(s.avant(*p)) for p in c); print("blocs remplacés", rem)
reste = [(int(k) + X0, int(i) + Y0, int(j) + Z0) for i, j, k in np.argwhere(s.V[150:, :, :290] == s.N.index("orange_wool")) for i in [i + 150] if s.lire(int(k) + X0, int(i) + Y0, int(j) + Z0) == "orange_wool"]; print("orange restant", len(reste), reste[:1])
import json; json.dump({f"{x} {y} {z}": b for (x, y, z), b in c.items()}, open("blocs.json", "w"))
print(collections.Counter(base(b) for b in c.values()).most_common(40))
