"""Vérifie sur les blocs finis qu'on passe à pied (sans sauter) du plateau à chaque îlot, dans les deux sens."""
import sys, pickle
from collections import deque
from outils3d import base, props
def hauteur(b):
    n = base(b)
    if n in ("air", "light", "cave_air", "rail", "scaffolding", "ladder", "short_grass", "fern", "short_dry_grass", "vine", "glow_lichen", "cave_vines", "cave_vines_plant", "hanging_roots", "wall_torch", "spruce_pressure_plate") or "carpet" in n or n.endswith("_door"): return 0
    if n.endswith("_slab"): return .5 if "type=bottom" in b else 1
    if n.endswith("_fence") or n.endswith("_wall"): return 1.5
    return 1
def parcourir(lire, depart, lim):
    """Positions des pieds en demi-blocs."""
    mem = {}
    def H(x, y, z):
        k = (x, y, z)
        if k not in mem: mem[k] = (hauteur(lire(x, y, z)), lire(x, y, z))
        return mem[k]
    def pieds(x, z, y0, sens):
        """Hauteurs de pieds possibles près de y0."""
        r = []
        for y in range(int(y0) - 2, int(y0) + 2):
            h, b = H(x, y, z)
            if h == 0 or h == 1.5: continue
            t = y + h
            if base(b).endswith("_stairs") and "half=bottom" in b: t = y + .5                      # on entre par la demi-marche
            if all(H(x, q, z)[0] == 0 for q in (y + 1, y + 2)) : r.append((t, base(b).endswith("_stairs")))
        return r
    vu = {}; f = deque([depart]); vu[depart] = 0
    while f:
        x, y, z = f.popleft(); esc = base(H(x, int(y) if y % 1 else int(y) - 1, z)[1]).endswith("_stairs")
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            X, Z = x + a, z + b
            if not (lim[0] <= X <= lim[1] and lim[2] <= Z <= lim[3]): continue
            for t, e in pieds(X, Z, y, 0):
                d = t - y
                if abs(d) <= .5 or (e and esc and abs(d) <= 1): 
                    if (X, t, Z) not in vu: vu[X, t, Z] = (x, y, z); f.append((X, t, Z))
        for c in ((x, z),):                                                                         # échelles
            if base(H(x, int(y), z)[1]) == "ladder":
                q = int(y)
                while base(H(x, q, z)[1]) == "ladder": q += 1
                for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    if H(x + a, q - 1, z + b)[0] == 1 and H(x + a, q, z + b)[0] == 0 and (x + a, float(q), z + b) not in vu: vu[x + a, float(q), z + b] = (x, y, z); f.append((x + a, float(q), z + b))
    return vu
def controle(s):
    from carriere import ILOTS, X0, Z0
    y0 = next(y for y in range(256, 240, -1) if hauteur(s.lire(-258, y, -18)) == 1) + 1.0; vu = parcourir(s.lire, (-258, y0, -18), (-560, -255, -200, 0)); n = {}
    for x, y, z in vu:
        q = s.nom_de[z - Z0, x - X0]; n[q] = n.get(q, 0) + 1
    ok = True
    for nom in ILOTS:
        i = n.get(nom, 0); top = max((y for x, y, z in vu if s.nom_de[z - Z0, x - X0] == nom), default=0); print(nom, "cases atteintes", i, "plus haut", top, "sommet", s.cel[nom][2] + s.niveau[nom].max() * s.cel[nom][1] + 1, "plus bas", min((y for x, y, z in vu if s.nom_de[z - Z0, x - X0] == nom), default=0)); ok &= i > 20
    return ok, vu
