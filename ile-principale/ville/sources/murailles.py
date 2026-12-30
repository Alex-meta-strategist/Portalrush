"""Deux autres murailles sur le tracé du créateur : des remparts maçonnés, et un mur vivant de racines et d'arbres géants."""
import math, random
import numpy as np
from outils3d import *

SOCLE = ("stone_bricks",) * 4 + ("cobblestone", "andesite", "mossy_stone_bricks", "mossy_cobblestone")
BRUN = ("mud_bricks",) * 6 + ("packed_mud",)
BANDE, ARDOISE = "polished_andesite", ("deepslate_tiles",) * 4 + ("deepslate_bricks", "cracked_deepslate_tiles")
POTERNE = (-10, 99)
TOURS = [(-29, 118), (1, 91), (56, 85), (88, 103), (110, 133)]


class Trace:
    """La ligne de la muraille : distance, côté, hauteur lissée du sol."""

    def __init__(self, sol, MUR):
        self.sol, self.MUR = sol, MUR; self.zone = MUR + [(200, 300), (-200, 300)]
        self.p = marcher(MUR, .5); self.l = np.array([(a, b) for a, b, *_ in self.p]); h = []
        for a, b, *_ in self.p:
            q = [v for v in (sol.h(a + i, b + j) for i in (-2, 0, 2) for j in (-2, 0, 2)) if v > 0]; h.append(sum(q) / len(q) if q else float("nan"))
        h = np.array(h); ok = ~np.isnan(h); h = np.interp(np.arange(len(h)), np.nonzero(ok)[0], h[ok]); self.haut = np.convolve(np.pad(h, 14, "edge"), np.ones(29) / 29, "valid")

    def pres(self, x, z):
        q = np.hypot(self.l[:, 0] - x, self.l[:, 1] - z); k = int(q.argmin()); return k, float(q[k]) * (1 if dans(x, z, self.zone) else -1)

    def g(self, k): return round(float(self.haut[min(k, len(self.haut) - 1)]))


def bas(sol, x, z, g):
    s = sol.h(x, z)
    if s > 0: return s
    return g - 3 if any(sol.h(x + a, z + b) > 0 for a in (-1, 0, 1) for b in (-1, 0, 1)) else None


# ------------------------------------------------------------------------------------------ remparts
def matiere(R, v):
    """Socle de pierre, corps brun, bandeau clair."""
    return R.choice(SOCLE) if v <= 4 else BANDE if v in (5, 11) else R.choice(BRUN)


def pierre(m, sol, MUR):
    R, T = random.Random(4), Trace(sol, MUR); porte = lambda x: 13 <= x <= 37
    for x in range(-42, 126):
        for z in range(66, 150):
            k, d = T.pres(x, z)
            if not -3.4 <= d <= 2.7 or porte(x) and z < 84: continue
            g = T.g(k); s = bas(sol, x, z, g); t = k * .5
            if s is None: continue
            H = g + 11; mur = d >= -2.1
            if mur:
                for y in range(min(s, g) - 1, H + 1): m.mettre(x, y, z, matiere(R, y - g) if y < H else "stone_bricks" if d < 2 else BANDE)
                for y in range(H + 1, H + 5): m.mettre(x, y, z, "air")
                if d > 1.9: m.mettre(x, H + 1, z, "mud_brick_wall")
                if d < -1.2 and t % 9 < .8:                            # meurtrières
                    for y in (g + 7, g + 8): m.mettre(x, y, z, "air")
            elif d >= -3.1:
                for y in range(min(s, g) - 1, g + 3): m.mettre(x, y, z, R.choice(SOCLE))       # le talus
                if t % 3 < 1.5: m.mettre(x, H - 1, z, "stone_bricks")                         # les corbeaux
                for y in (H, H + 1): m.mettre(x, y, z, "stone_bricks" if y > H else BANDE)
                if t % 5 < 3:
                    m.mettre(x, H + 2, z, R.choice(BRUN)); m.mettre(x, H + 3, z, "stone_brick_slab[type=bottom,waterlogged=false]")
    # la petite porte du lac
    k, _ = T.pres(*POTERNE); ux, uz = T.p[k][2], T.p[k][3]; g = T.g(k)
    for x in range(-22, 3):
        for z in range(86, 112):
            p, q = (x - POTERNE[0]) * ux + (z - POTERNE[1]) * uz, abs(-(x - POTERNE[0]) * uz + (z - POTERNE[1]) * ux)
            if q > 3.6 or abs(p) > 3: continue
            s = max(sol.h(x, z), g - 1)
            if abs(p) <= 1.7:
                for y in range(s + 1, g + 5 + (abs(p) < 1)): m.mettre(x, y, z, "air")
                if s > 0: m.mettre(x, s, z, "stone_bricks")
            elif base(m.lire(x, g + 2, z)) not in VIDE:
                for y in range(s + 1, g + 7): m.mettre(x, y, z, "polished_andesite" if y % 2 else "stone_bricks")
    for x, z in TOURS: tour_ronde(m, sol, T, x, z, 5, R)
    porte_de_pierre(m, sol, T, R)


def tour_ronde(m, sol, T, xc, zc, r, R, plus=0):
    k, _ = T.pres(xc, zc); g = max(T.g(max(0, k + i)) for i in (-12, 0, 12)); W = g + 11; P = W + 7 + plus; ux, uz = T.p[k][2], T.p[k][3]
    nx, nz = (-uz, ux) if dans(xc - uz * 6, zc + ux * 6, T.zone) else (uz, -ux)          # vers la ville
    for a in range(-r - 3, r + 4):
        for b in range(-r - 3, r + 4):
            e = math.hypot(a, b); x, z = xc + a, zc + b
            if e > r + 1.9: continue
            s = bas(sol, x, z, g)
            if s is None: s = g - 5 if e <= r + .3 else None
            if e <= r + .3:
                for y in range(min(s, g) - 1, P + 1):
                    creux = e < r - 1.2 and y > g; v = y - g
                    m.mettre(x, y, z, ("spruce_planks" if y in (W, P) else "air") if creux else matiere(R, v) if v <= 11 else BANDE if y == P else R.choice(BRUN))
            elif s is not None and e <= r + 1.2:
                for y in range(min(s, g) - 1, g + 3): m.mettre(x, y, z, R.choice(SOCLE))
            if r - .4 < e <= r + 1.5:                                  # couronne en surplomb, sous le toit
                t = math.atan2(b, a) / math.tau * 16
                for y in (P - 1, P, P + 1): m.mettre(x, y, z, BANDE if y == P else "stone_bricks") if y > P - 1 or round(t * 2) % 2 == 0 else None
                m.mettre(x, P + 2, z, "stone_brick_slab[type=bottom,waterlogged=false]") if t % 2 < 1 else None
                if abs(t - round(t / 2) * 2) < .3 and e > r + .2:
                    for y in range(P + 2, P + 5): m.mettre(x, y, z, "dark_oak_log[axis=y]")
    for y in range(12 + 0):                                            # le cône d'ardoise
        q = (r + 2.4) * (1 - y / 12) ** .9 + .3
        for a in range(-r - 3, r + 4):
            for b in range(-r - 3, r + 4):
                e = math.hypot(a, b)
                if e <= q and (e > q - 1.9 or y > 9): m.mettre(xc + a, P + 5 + y, zc + b, "dark_oak_planks" if y == 0 else R.choice(ARDOISE))
    for y in range(P + 17, P + 22): m.mettre(xc, y, zc, "dark_oak_fence")
    for a, y in ((1, 21), (2, 21), (3, 21), (4, 21), (1, 20), (2, 20), (3, 20), (1, 19), (2, 19)): m.mettre(xc - a, P + y, zc, "white_wool")
    # portes, échelle, lumière
    for i in np.arange(0, r + 2, .5):
        for w in (-.5, .5):
            x, z = round(xc + nx * i - nz * w), round(zc + nz * i + nx * w)
            for y in range(g + 1, g + 4): m.mettre(x, y, z, "air") if r - 2 < math.hypot(x - xc, z - zc) <= r + .5 else None
        for s in (-1, 1):
            x, z = round(xc + ux * i * s), round(zc + uz * i * s)
            if r - 1.8 < math.hypot(x - xc, z - zc) <= r + 1.6:
                for y in range(W + 1, W + 4): m.mettre(x, y, z, "air")
    L = g                                                              # un petit perron rejoint le terrain, plus haut ou plus bas
    for i in range(r, r + 9):
        c = [(round(xc + nx * i - nz * w), round(zc + nz * i + nx * w)) for w in (-1, -.5, 0, .5, 1)]; q = sol.h(*c[2])
        if q < 0: break
        L += (q > L) - (q < L)
        for x, z in dict.fromkeys(c):
            if sol.h(x, z) < 0 or math.hypot(x - xc, z - zc) <= r + .3 and i > r: continue
            for y in range(L + 1, L + 5): m.mettre(x, y, z, "air")
            for y in range(min(sol.h(x, z), L), L + 1): m.mettre(x, y, z, "stone_bricks")
        if L == q and i > r + 2: break
    ex = xc + round(r - 2)
    for y in range(g + 1, P + 1): m.mettre(ex, y, zc, "ladder[facing=west,waterlogged=false]"); m.mettre(ex + 1, y, zc, R.choice(SOCLE))
    for y in (W - 1, P - 1, P + 4): m.mettre(xc, y, zc, "lantern[hanging=true,waterlogged=false]"); m.mettre(xc, y + 1, zc, "spruce_planks")
    for i in range(1, 4):                                              # de quoi tenir la lanterne du haut
        m.mettre(xc, P + 5 + i, zc, "iron_chain[axis=y,waterlogged=false]") if i > 1 else None


def porte_de_pierre(m, sol, T, R):
    g, H = 301, 15
    for x in range(13, 38):                                            # le mur entre la porte et la suite
        for z in range(73, 81):
            if 21 <= x <= 29: continue
            s = bas(sol, x, z, g)
            if s is None or not (74 <= z <= 79): continue
            for y in range(min(s, g) - 1, g + 12): m.mettre(x, y, z, matiere(R, y - g) if y < g + 11 else "stone_bricks")
            for y in range(g + 12, g + 16): m.mettre(x, y, z, "air")
            if z == 74 and x % 5 < 3: m.mettre(x, g + 12, z, "stone_bricks"); m.mettre(x, g + 13, z, R.choice(BRUN)); m.mettre(x, g + 14, z, "stone_brick_slab[type=bottom,waterlogged=false]")
            elif z == 74: m.mettre(x, g + 12, z, "stone_bricks")
            if z == 79: m.mettre(x, g + 12, z, "mud_brick_wall")
    for xc in (15, 35): tour_ronde(m, sol, T, xc, 77, 6, R, 3)
    for x in range(21, 30):
        for z in range(72, 82):
            s = max(sol.h(x, z), 290); q = abs(x - 25)
            haut = 7 if q <= 1 else 6 if q == 2 else 5 if q == 3 else -1       # une arche de sept de large
            for y in range(s, g + H + 1):
                v = y - g
                if y == s and haut > 0: continue
                if 0 < v <= haut: m.mettre(x, y, z, "air"); continue
                if z in (72, 81) and v > 8 and v < H - 2: continue
                arc = q == 4 and v <= 5 or haut > 0 and v == haut + 1
                m.mettre(x, y, z, ("polished_andesite" if (x + v) % 2 else "stone_bricks") if arc else matiere(R, v) if v <= 11 else BANDE if v == H else R.choice(BRUN))
            if z in (72, 81):
                m.mettre(x, g + H + 1, z, "stone_bricks")
                if x % 3 != 1: m.mettre(x, g + H + 2, z, R.choice(BRUN)); m.mettre(x, g + H + 3, z, "stone_brick_slab[type=bottom,waterlogged=false]")
        if abs(x - 25) <= 3:
            for y in range(g + 5, g + 9): m.mettre(x, y, 74, "iron_bars") if base(m.lire(x, y, 74)) in VIDE else None
    for x in (22, 28): m.mettre(x, g + 5, 77, "lantern[hanging=true,waterlogged=false]")


# ------------------------------------------------------------------------------------------ mur vivant
ECORCE = {"a": ("oak_wood[axis=y]",) * 5 + ("stripped_oak_wood[axis=y]",), "b": ("dark_oak_wood[axis=y]",) * 6 + ("oak_wood[axis=y]",), "c": ("spruce_wood[axis=y]",) * 5 + ("dark_oak_wood[axis=y]",)}
FEUILLES = ("azalea_leaves",) * 5 + ("oak_leaves",) * 3 + ("flowering_azalea_leaves",)


def boule(m, R, x, y, z, r, b, force=True):
    k = math.ceil(r)
    for a in range(-k, k + 1):
        for c in range(-k, k + 1):
            for v in range(-k, k + 1):
                if (a + round(x) - x) ** 2 + (c + round(z) - z) ** 2 + (v + round(y) - y) ** 2 <= r * r:
                    p = (round(x) + a, round(y) + v, round(z) + c)
                    if force or base(m.lire(*p)) in VIDE: m.mettre(*p, R.choice(b))


def feuillage(m, R, x, y, z, rx, ry, dens=.75):
    for a in range(-math.ceil(rx), math.ceil(rx) + 1):
        for c in range(-math.ceil(rx), math.ceil(rx) + 1):
            for v in range(-math.ceil(ry), math.ceil(ry) + 1):
                if (a * a + c * c) / rx ** 2 + v * v / ry ** 2 + (bruit(x + a * 2 + v * 3, z + c * 2, 2.5, 13) - .5) * dens <= 1:
                    p = (round(x) + a, round(y) + v, round(z) + c)
                    if base(m.lire(*p)) in VIDE: m.mettre(*p, R.choice(FEUILLES) + "[distance=1,persistent=true,waterlogged=false]")


def racines(m, sol, MUR):
    R, T = random.Random(9), Trace(sol, MUR); L = len(T.p)
    ok = lambda x, z: not (16 <= x <= 34 and z < 86) and math.hypot(x - POTERNE[0], z - POTERNE[1]) > 3.4
    for n, (y0, amp, per, ph, lat, r, b) in enumerate(((1.0, 1.2, 31, 0, 1.0, 2.7, "b"), (3.6, 2.2, 23, 2, 1.5, 2.2, "a"), (6.3, 2.4, 27, 4, 1.4, 2.0, "b"), (8.8, 2.0, 21, 1, 1.3, 1.8, "a"), (5.0, 4.2, 37, 5, 2.4, 1.4, "c"), (10.6, 1.6, 17, 3, 1.0, 1.3, "b"))):
        for k in range(0, L, 1):                                       # de grosses racines tressées
            a, c, ux, uz, t = T.p[k]; o = lat * math.cos(t / per * math.tau + ph * 1.7); x, z = a - uz * o, c + ux * o; y = T.haut[k] + y0 + amp * math.sin(t / per * math.tau + ph)
            if ok(a, c) and bas(sol, round(a), round(c), 300) is not None: boule(m, R, x, y, z, r * (1 + .12 * math.sin(t * .9 + n)), ECORCE[b])
    for i, (a, c, ux, uz, t) in enumerate(marcher(MUR, 3.3)):          # une haie qui pousse dessus
        if not ok(a, c) or bas(sol, round(a), round(c), 300) is None: continue
        k, _ = T.pres(a, c); feuillage(m, R, a + R.uniform(-.8, .8), T.haut[k] + 12.2 + R.uniform(-.8, 1.2), c, 2.7 + R.random(), 1.9 + R.random() * .7)
        if i % 3 == 0:
            s = R.choice((-1, 1)); feuillage(m, R, a - uz * 2.8 * s, T.haut[k] + R.uniform(3, 8), c + ux * 2.8 * s, 1.7, 1.4)
    for x, z in TOURS: geant(m, sol, T, R, x, z, 3.2, 21)
    for x in (14.5, 35.5): geant(m, sol, T, R, x, 77, 3.9, 25)
    for i in range(0, 41):                                             # l'arche de la porte : deux branches qui se rejoignent
        a = math.pi * i / 40; x, y = 25 - 8.2 * math.cos(a), 302 + 10.5 * math.sin(a)
        for d, r in ((0, 1.9), (2.6, 1.4), (-2.4, 1.4)): boule(m, R, x, y + math.sin(i * .5 + d) * .5, 77 + d, r, ECORCE["b" if d else "a"])
        if 6 < i < 34 and i % 4 == 0: feuillage(m, R, x, y + 2.4, 77 + R.uniform(-1, 1), 2.6, 1.7)
    for x in range(22, 29):
        for z in range(71, 84):
            for y in range(sol.h(x, z) + 1, 309 if abs(x - 25) < 3 else 307): m.mettre(x, y, z, "air")
    for x in (23, 27): 
        y = next((y for y in range(307, 316) if base(m.lire(x, y, 77)) not in VIDE), None)
        if y: m.mettre(x, y - 1, 77, "lantern[hanging=true,waterlogged=false]")
    k, _ = T.pres(*POTERNE); ux, uz = T.p[k][2], T.p[k][3]; g = T.g(k)
    for i in range(0, 25):                                             # et celle du lac, plus petite
        a = math.pi * i / 24; o, y = 3.9 * math.cos(a), g + 6.4 * math.sin(a)
        for d in (-1.2, 1.2): boule(m, R, POTERNE[0] + ux * o - uz * d, y, POTERNE[1] + uz * o + ux * d, 1.6, ECORCE["b"])
    feuillage(m, R, POTERNE[0], g + 9.5, POTERNE[1], 4, 2)


def geant(m, sol, T, R, xc, zc, r, H):
    """Un arbre géant en guise de tour, avec son poste de garde en bois et sa lumière."""
    k, _ = T.pres(xc, zc); g = T.g(k)
    for y in range(-3, H + 1):
        q = r * (1 + 1.1 * max(0, 1 - (y + 1) / 6) ** 2) * (1 - .25 * y / H)
        for a in range(-9, 10):
            for b in range(-9, 10):
                e = math.hypot(a, b); an = math.atan2(b, a); cote = 1 + .16 * math.sin(an * 5 + y * .12)
                if e <= q * cote and (bas(sol, round(xc) + a, round(zc) + b, g) is not None): m.mettre(round(xc) + a, g + y, round(zc) + b, R.choice(ECORCE["a"] if math.sin(an * 5 + y * .12) > -.4 else ECORCE["b"]))
    for i in range(6):                                                 # les branches
        an = math.tau * i / 6 + .4
        for j in range(8): boule(m, R, xc + math.cos(an) * j, g + H - 3 + j * .75, zc + math.sin(an) * j, 1.3 - j * .08, ECORCE["a"])
        feuillage(m, R, xc + math.cos(an) * 7, g + H + 4, zc + math.sin(an) * 7, 4.4, 3.2)
    feuillage(m, R, xc, g + H + 6, zc, 7, 4.2)
    P = g + H - 7                                                      # le poste de garde
    for a in range(-7, 8):
        for b in range(-7, 8):
            e = math.hypot(a, b); p = (round(xc) + a, P, round(zc) + b)
            if e <= r + 2.7 and base(m.lire(*p)) not in ("oak_wood", "dark_oak_wood"):
                m.mettre(*p, "spruce_planks")
                for v in range(1, 4): m.mettre(p[0], P + v, p[2], "air")
                if e > r + 1.7: m.mettre(p[0], P + 1, p[2], "spruce_fence")
                if e > r + 1.7 and (a * b == 0): m.mettre(p[0], P + 2, p[2], "lantern[hanging=false,waterlogged=false]")
