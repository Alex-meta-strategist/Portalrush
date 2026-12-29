"""Les chemins du plateau du carnaval, d'après les traits marron du créateur (29 décembre 2026), dans le style des chemins de l'île.

python chemins_carnaval.py <carte.npz> <pose-v2.json du carnaval> <sortie.zip>
Les traits ont été reprojetés sur la carte. carte.npz : V[y+64, z+96, x+400] et noms, relevée le 29 décembre à 9 h 36 UTC.
"""
import json, sys
from collections import deque
from pathlib import Path
import numpy as np
import chemins_ile as C
from outils3d import *
import paquet

TRACES = {
    "principal": [(-258, -18), (-247, -11.5), (-235.5, -6.5), (-227, -1.5), (-218.5, 4), (-211, 10.5), (-202.5, 19.5), (-195, 32), (-189.5, 47), (-183, 59), (-179.5, 68), (-176, 77.5), (-174, 86), (-169.5, 92.5), (-163, 95), (-155, 94), (-145, 90.5), (-134, 92), (-126, 99), (-119, 106), (-111, 108), (-105, 103)],
    "clignombre": [(-211, 10.5), (-204, 5.5), (-199, -2), (-191.5, -15), (-184, -23), (-171, -27)],
    "malenuit": [(-183, 59), (-176.5, 56), (-168, 59)],
    "carnaval": [(-176, 77.5), (-179, 82), (-187, 83.5), (-196, 84.5)],
}
ALLEE = ("smooth_sandstone",) * 6 + ("cut_sandstone",) * 3 + ("sandstone",) * 2
ARRIVEES = {("clignombre", -1): (2.2, ("smooth_stone", "stone_bricks", "andesite", "gravel")), ("malenuit", -1): (2.6, ("cobblestone", "andesite", "stone_bricks", "mossy_cobblestone")), ("carnaval", -1): (2.4, ALLEE),
            ("principal", -1): (3.0, ("coarse_dirt", "packed_mud", "mossy_cobblestone"))}
Y0, D = C.Y0, C.D


def protege(x, z):
    """Le sol des entrées et de la sortie du trou à slime n'est pas à nous."""
    if -52 <= z <= -4 and x >= -170: return True                      # Clignombre
    if 36 <= z <= 86 and x >= -169 and not (57 <= z <= 61 and x <= -167): return True   # Malenuit
    return z < 103 and x >= -116 or x > -99                           # la grotte


def main(carte, pose, sortie):
    d = np.load(carte); V0, noms = d["V"], [str(n) for n in d["noms"]]
    V = np.zeros((120, 600, 400), V0.dtype); V[:, 304:592, :336] = V0[Y0 + 64:]      # z de -96 à 191
    ix = {n: i for i, n in enumerate(noms)}; prises = set()
    for k, b in json.loads(Path(pose).read_text()).items():           # la carte telle qu'elle sera, carnaval déplacé
        x, y, z = map(int, k.split()); b = b.replace("minecraft:", ""); prises.add((x, z)) if b.split("[")[0] != "air" else None
        if not Y0 <= y < Y0 + 120: continue
        if b not in ix: ix[b] = len(noms); noms.append(b)
        V[y - Y0, z + D, x + D] = ix[b]
    m = Monde(V, noms, Y0, D); t = C.Terrain(m)
    mou = np.array([base(n) in VIDE or bool(C.HERBE.search(n)) for n in noms])[V]
    H = np.full((600, 400), -1); f = deque([(-190, 60)]); H[60 + D, -190 + D] = 252          # le sol où l'on marche, même sous la falaise
    while f:
        x, z = f.popleft(); h = H[z + D, x + D]
        for a, b in DIR.values():
            i, j = z + b + D, x + a + D
            if not (304 <= i < 592 and 0 <= j < 336) or H[i, j] >= 0: continue
            for k in (0, -1, 1, -2, 2):
                y = h + k - Y0
                if 0 < y < 116 and not mou[y, i, j] and mou[y + 1:y + 4, i, j].all(): H[i, j] = h + k; f.append((x + a, z + b)); break
    t.H = H; i, j = np.indices(H.shape); k = np.clip(H - Y0, 0, None)
    nat = np.array([base(n) in C.NATUREL for n in noms]); eau = np.array(["water" in n for n in noms]); dur = np.array([bool(C.DUR.search(base(n))) and "leaves" not in n for n in noms])
    t.nat = nat[V[k, i, j]] & (H > 0); t.eau = eau[V[np.clip(k + 1, 0, 119), i, j]]; t.tronc = sum(dur[V[np.clip(k + q, 0, 119), i, j]] for q in (1, 2, 3)) > 0
    for x in range(-330, -66):
        for z in range(-96, 190):
            if protege(x, z) or (x, z) in prises: t.nat[z + D, x + D] = False
    couvert = lambda x, z: any((V[t.h(a, b) - Y0 + 4:, b + D, a + D] != ix["air"]).any() for a in range(int(x) - 14, int(x) + 15, 2) for b in range(int(z) - 14, int(z) + 15, 2) if H[b + D, a + D] > 0 and b + D < 592 and a > -190)
    C.TRACES, C.ARRIVEES, C.CROISEMENTS = TRACES, ARRIVEES, ((-211, 10), (-183, 59), (-176, 78))
    C.SANS_LANTERNE = couvert                                         # Le créateur a fait enlever les lumières de la falaise : pas de lanterne tout près
    axes, sol, haut = C.tracer(m, t); C.decorer(m, t, axes, sol, haut)
    for (x, y, z), b in list(m.W.items()):                            # la poudre de béton tomberait si on creuse dessous
        if (b in VIDE or "slab" in b) and "concrete_powder" in m.lire(x, y + 1, z): m.mettre(x, y + 1, z, "moss_block")
    raccords(m)
    change, n, v = paquet.fabriquer(m, sortie)
    return m, t, axes, sol, haut, change, n, v


if __name__ == "__main__":
    r = main(*sys.argv[1:4]); print(len(r[5]), "blocs,", r[6], "tuiles, version", r[7])
    for n, (a, h) in r[2].items(): print(n, len(a), "pas, hauteurs", min(h), max(h))
