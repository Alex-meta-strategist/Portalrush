"""Le monde qu'on agrandit : carte relevée le 29 décembre 2026 (carrière posée), et outils communs."""
import json, math, random, sys
from pathlib import Path
import numpy as np
from outils3d import *
ICI = Path(__file__).resolve().parent; X0, Y0, Z0 = -688, -64, -320

def hz(*a):
    t = 7
    for v in a: t = (t * 1000003 ^ int(v) * 374761393) & 0xFFFFFFFF
    t = ((t ^ t >> 13) * 1274126177) & 0xFFFFFFFF
    return ((t ^ t >> 16) & 0xFFFF) / 65535
def norme(b):
    """La carte enregistrée tait les valeurs habituelles : on les redit."""
    n = base(b); p = props(b)
    if n.endswith("_slab"): p = {"type": "bottom", "waterlogged": "false", **p}
    elif n.endswith("_stairs"): p = {"facing": "north", "half": "bottom", "shape": "straight", "waterlogged": "false", **p}
    elif not p: return b
    return n + "[" + ",".join(f"{k}={v}" for k, v in sorted(p.items())) + "]"

class M2:
    def __init__(s):
        d = np.load(ICI / "donnees/zone2.npz"); s.V = d["V"]; s.N = [str(b) for b in d["noms"]]; s.L = [norme(b) for b in s.N]; s.W = {}; s.fixe = set(); s.reperes = {}
    def avant(s, x, y, z):
        i, j, k = y - Y0, z - Z0, x - X0
        return s.N[s.V[i, j, k]] if 0 <= i < 384 and 0 <= j < s.V.shape[1] and 0 <= k < s.V.shape[2] else "air"
    def lire(s, x, y, z):
        b = s.W.get((x, y, z))
        if b: return b
        i, j, k = y - Y0, z - Z0, x - X0
        return s.L[s.V[i, j, k]] if 0 <= i < 384 and 0 <= j < s.V.shape[1] and 0 <= k < s.V.shape[2] else "air"
    def mettre(s, x, y, z, b):
        p = (int(x), int(y), int(z))
        if p not in s.fixe and -60 < p[1] < 319: s.W[p] = b
    def vide(s, x, y, z): return base(s.lire(x, y, z)) in VIDE
    def creux(s, x, y, z): s.mettre(x, y, z, "air")
    def boite(s, a, b, m):
        for y in range(min(a[1], b[1]), max(a[1], b[1]) + 1):
            for z in range(min(a[2], b[2]), max(a[2], b[2]) + 1):
                for x in range(min(a[0], b[0]), max(a[0], b[0]) + 1): s.mettre(x, y, z, m(x, y, z) if callable(m) else m)
    def dessus(s, x, z, h=300, b=190):
        for y in range(h, b, -1):
            if not s.vide(x, y, z): return y
        return -999

def roche(x, y, z, R, dessus=False):
    v = y - R + 5 * bruit(x, z, 21, 1) + 2 * bruit(x, z, 6, 3); a = hz(x, y, z)
    b = "sandstone" if v > -3 else "smooth_sandstone" if v > -5 else "dripstone_block" if v > -10 else "granite" if v > -12 else "stone" if v > -19 else "andesite" if v > -21 else "stone"
    if a > .86: b = {"sandstone": "packed_mud", "smooth_sandstone": "sandstone", "dripstone_block": "packed_mud", "granite": "dripstone_block", "stone": "andesite", "andesite": "tuff"}[b]
    return b

def ile(m, cx, cz, rx, rz, R, prof, graine, haut=lambda x, z: 0, dessus=None):
    """Un îlot flottant : contour irrégulier, racines pointues. Rend {(x, z): hauteur du sol}."""
    sol = {}
    for x in range(cx - rx - 8, cx + rx + 9):
        for z in range(cz - rz - 8, cz + rz + 9):
            a = math.atan2(z - cz, x - cx); d = math.hypot((x - cx) / rx, (z - cz) / rz) + .30 * (bruit(9 * math.cos(a) + graine, 9 * math.sin(a), 3.1, graine) - .5) + .10 * (bruit(x, z, 3, graine) - .5)
            if d > 1: continue
            h = R + haut(x, z); f = (1 - d); p = 4 + prof * f ** .8 * (.45 + .9 * bruit(x, z, 8, graine + 1)) + 5 * f * bruit(x, z, 3, graine + 2)
            for y in range(int(R - p), h + 1): m.mettre(x, y, z, dessus(x, y, z) if dessus and y == h else roche(x, y, z, R))
            sol[x, z] = h
    return sol

def pont(m, A, B, larg=1.55):
    """Même tablier que la carrière : demi-marches, rives, garde-corps, poteaux à lanternes."""
    (xa, ya, za), (xb, yb, zb) = A, B; L = math.hypot(xb - xa, zb - za); ux, uz = (xb - xa) / L, (zb - za) / L
    sag = min(1.5, L / 28) if abs(yb - ya) < .25 * L else 0; tab, rive = {}, {}
    h = lambda t: (lambda t: round(2 * (ya + (yb - ya) * t - sag * 4 * t * (1 - t))) / 2)(min(1, max(0, t)))
    for x in range(int(min(xa, xb)) - 4, int(max(xa, xb)) + 5):
        for z in range(int(min(za, zb)) - 4, int(max(za, zb)) + 5):
            t = (x - xa) * ux + (z - za) * uz; e = abs((x - xa) * uz - (z - za) * ux)
            if -.5 <= t <= L + .5:
                if e <= larg: tab[x, z] = h(t / L)
                elif e <= larg + 1.05: rive[x, z] = h(t / L)
    porte = {}
    for (x, z), v in {**rive, **tab}.items():
        for y in range(math.floor(v) + 1, math.floor(v) + 5):
            if not m.vide(x, y, z): m.creux(x, y, z)
        porte[x, z] = plein(m.lire(x, math.floor(v), z)) or plein(m.lire(x, math.floor(v) - 1, z)) and v == math.floor(v) and False
    for (x, z), v in tab.items():
        y = math.floor(v); bois = "spruce" if hz(x, z, 1) > .25 else "oak"
        if porte[x, z]:
            if v != y: m.mettre(x, y + 1, z, bois + "_slab[type=bottom,waterlogged=false]")
        elif v == y: m.mettre(x, y, z, bois + "_slab[type=top,waterlogged=false]")
        else: m.mettre(x, y + 1, z, bois + "_slab[type=bottom,waterlogged=false]")
    for (x, z), v in rive.items():
        y = math.ceil(v)
        if porte[x, z]: continue
        m.mettre(x, y, z, "stripped_spruce_log[axis=%s]" % ("x" if abs(ux) > abs(uz) else "z")); m.mettre(x, y + 1, z, "spruce_fence")
    n = max(1, round(L / 9))
    for k in range(n + 1):
        t = k / n * L
        for c in (-1, 1):
            q = min(((abs((x - xa) * ux + (z - za) * uz - t), x, z) for x, z in rive if ((x - xa) * uz - (z - za) * ux) * c > 0), default=None)
            if not q or q[0] > 1.5: continue
            _, x, z = q; v = math.ceil(rive[x, z]); bout = 1 if k in (0, n) else 0
            for y in range(v if porte[x, z] is False else v + 1, v + 3 + bout): m.mettre(x, y, z, "stripped_spruce_log[axis=y]")
            m.mettre(x, v + 3 + bout, z, "lantern[hanging=false,waterlogged=false]")

def lampe(m, x, y, z):
    m.mettre(x, y + 1, z, "spruce_fence"); m.mettre(x, y + 2, z, "spruce_fence"); m.mettre(x, y + 3, z, "lantern[hanging=false,waterlogged=false]")

def boule(m, cx, cy, cz, r, b, ecrase=1.0, seulement_vide=True, graine=0):
    k = math.ceil(r) + 1
    for x in range(int(cx) - k, int(cx) + k + 1):
        for y in range(int(cy) - k, int(cy) + k + 1):
            for z in range(int(cz) - k, int(cz) + k + 1):
                d = math.sqrt((x - cx) ** 2 + ((y - cy) / ecrase) ** 2 + (z - cz) ** 2) + 1.7 * (hz(x, y, z, graine) - .5)
                if d <= r and (not seulement_vide or m.vide(x, y, z)): m.mettre(x, y, z, b(x, y, z, d / r) if callable(b) else b)

def tube(m, a, b, ra, rb, mat):
    L = math.dist(a, b); n = max(1, int(L * 1.6))
    for i in range(n + 1):
        t = i / n; c = [a[q] + (b[q] - a[q]) * t for q in range(3)]; r = ra + (rb - ra) * t; k = math.ceil(r)
        for x in range(math.floor(c[0]) - k, math.floor(c[0]) + k + 1):
            for y in range(math.floor(c[1]) - k, math.floor(c[1]) + k + 1):
                for z in range(math.floor(c[2]) - k, math.floor(c[2]) + k + 1):
                    if math.dist((x + .5, y + .5, z + .5), (c[0] + .5, c[1] + .5, c[2] + .5)) <= max(r, .6): m.mettre(x, y, z, mat(x, y, z) if callable(mat) else mat)
def butte(m, x, z, y, h, r=3.2):
    """Termitière de boue séchée, percée de trous."""
    for q in range(-2, h + 1):
        k = r * (1 - max(q, 0) / (h + 1.5)) ** .8; ox, oz = .9 * math.sin(q * .7 + x), .9 * math.cos(q * .6 + z)
        for a in range(-5, 6):
            for b in range(-5, 6):
                d = math.hypot(a - ox, b - oz)
                if d <= k + .5 * hz(a, q, b, x) and (q > 0 or m.vide(x + a, y + q, z + b)): m.mettre(x + a, y + q, z + b, "brown_terracotta" if d > k - 1 and hz(a, q, b, 9) > .9 else ("packed_mud", "terracotta", "packed_mud", "coarse_dirt")[int(4 * hz(a, q, b, 5))])
