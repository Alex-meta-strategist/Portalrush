"""Saules pleureurs (zones rouges du créateur) et arbres morts (zones jaunes) du plateau, 29 décembre 2026.
python arbres.py <sortie.zip>   (lit donnees/carte.npz, donnees/zones.npy, donnees/interdit.json)"""
import json, math, random, sys
from pathlib import Path
import numpy as np
from outils3d import bruit, base
import paquet
ICI = Path(__file__).resolve().parent; X0, Y0, Z0 = -320, -64, -96
SOL = ("grass_block", "dirt", "rooted_dirt", "moss_block", "coarse_dirt", "packed_mud", "podzol", "dirt_path", "mud", "green_concrete_powder", "lime_concrete_powder")
AIR = ("air", "cave_air", "void_air")
FEUILLE = "[distance=7,persistent=true,waterlogged=false]"
def hz(*a):
    t = 7
    for v in a: t = (t * 1000003 ^ int(v) * 374761393) & 0xFFFFFFFF
    t = ((t ^ t >> 13) * 1274126177) & 0xFFFFFFFF
    return ((t ^ t >> 16) & 0xFFFF) / 65535

class M:
    def __init__(s):
        d = np.load(ICI / "donnees/carte.npz"); s.V = d["V"]; s.N = [str(n) for n in d["noms"]]; s.W = {}
        s.interdit = {tuple(p) for p in json.loads((ICI / "donnees/interdit.json").read_text())}   # décors des portails de Clignombre et de Malenuit
        s.colint = {(x, z) for x, y, z in s.interdit if 246 < y < 262}
        s.solmem = {}
    def avant(s, x, y, z):
        i, j, k = y - Y0, z - Z0, x - X0
        return s.N[s.V[i, j, k]] if 0 <= i < 384 and 0 <= j < s.V.shape[1] and 0 <= k < s.V.shape[2] else "air"
    def lire(s, x, y, z): return s.W.get((x, y, z)) or s.avant(x, y, z)
    def sol(s, x, z):
        if (x, z) not in s.solmem: s.solmem[x, z] = next((y for y in range(263, 240, -1) if base(s.avant(x, y, z)) in SOL), None)
        return s.solmem[x, z]
    def poser(s, x, y, z, b, force=False):
        """Seulement dans l'air ; force = du bois par-dessus nos propres feuilles."""
        p = (int(x), int(y), int(z))
        if p in s.interdit: return
        if s.avant(*p) in AIR and (p not in s.W or force and "leaves" in s.W[p]): s.W[p] = b
    def chemin(s, x, z):
        h = s.sol(x, z); return h is not None and (base(s.avant(x, h, z)) == "dirt_path")
    def plafond(s, x, z, h):
        return next((y - h for y in range(h + 3, min(h + 45, 319)) if s.avant(x, y, z) not in AIR and not s.avant(x, y, z).startswith("light")), 99)

def boudin(m, a, b, ra, rb, mat):
    L = math.dist(a, b); n = max(1, int(L * 2.2))
    for i in range(n + 1):
        t = i / n; c = [a[q] + (b[q] - a[q]) * t for q in range(3)]; r = ra + (rb - ra) * t; k = math.ceil(r)
        for x in range(math.floor(c[0]) - k, math.floor(c[0]) + k + 1):
            for y in range(math.floor(c[1]) - k, math.floor(c[1]) + k + 1):
                for z in range(math.floor(c[2]) - k, math.floor(c[2]) + k + 1):
                    if math.dist((x + .5, y + .5, z + .5), c) <= r or r < .8 and (x, y, z) == tuple(math.floor(v) for v in c): m.poser(x, y, z, mat(x, y, z), True)

def racines(m, cx, cz, h, r, n, mat, rnd):
    for i in range(n):
        a = i * math.tau / n + rnd.uniform(-.3, .3); L = r + rnd.uniform(1.2, 2.6)
        for k in range(int(L * 2) + 1):
            d = k / 2; x, z = math.floor(cx + d * math.cos(a)), math.floor(cz + d * math.sin(a)); s = m.sol(x, z)
            if s is None or abs(s - h) > 2: break
            for y in range(s + 1, s + 1 + max(1, round((1 - d / L) * 2.6))): m.poser(x, y, z, mat(x, y, z), True)

# allure : (rayon, hauteur / rayon, penché, longueur des rameaux (1 = au sol), part de rideau, nombre de branches)
SAULES = {"vieux": (8.4, 1.75, .6, .95, .36, 7), "saule": (6.3, 1.9, .8, .8, .42, 6), "haut": (5.2, 3.0, .5, .62, .40, 5), "penche": (5.6, 1.9, 4.2, .9, .40, 5), "jeune": (3.5, 2.1, .4, 1.0, .30, 4)}
FEUILLAGES = (("azalea_leaves", "oak_leaves", .72), ("oak_leaves", "azalea_leaves", .75), ("azalea_leaves", "birch_leaves", .55), ("azalea_leaves", "flowering_azalea_leaves", .90))
def saule(m, x, z, R, H, graine, sorte="saule", teinte=0):
    rnd = random.Random(graine); _, _, PEN, LONG, SEUIL, n = SAULES[sorte]; F1, F2, PART = FEUILLAGES[teinte]; h = m.sol(x, z); cx, cz = x + .5, z + .5
    ecorce = lambda x, y, z: "moss_block" if hz(x, y, z, 4) < .10 and y < h + 6 else "oak_wood[axis=y]"
    def f(x, y, z):
        a = .6 * bruit(x + z, z - x, 2.2, graine) + .4 * hz(x, y // 3, z)      # par mèches verticales
        return (F1 if (a - .2) / .6 < PART else F2) + FEUILLE
    # tronc penché, qui se divise
    pen = rnd.uniform(0, math.tau); fk = H * .48; r0 = (.95 if R > 4.5 else .45) + R * .09
    p = (cx, h + .5, cz); q = (cx + max(.9, PEN * .45) * math.cos(pen), h + fk * .55, cz + max(.9, PEN * .45) * math.sin(pen)); t = (cx + PEN * math.cos(pen + .3), h + fk, cz + PEN * math.sin(pen + .3))
    boudin(m, p, q, r0 * 1.12, r0 * .9, ecorce); boudin(m, q, t, r0 * .9, r0 * .8, ecorce); racines(m, cx, cz, h, r0, 6, ecorce, rnd)
    noeuds = [(t[0], h + H - 1.8, t[2], R * .46)]; boudin(m, t, (t[0], h + H - 2.6, t[2]), r0 * .7, .6, ecorce)
    for i in range(n):
        a = pen + i * math.tau / n + rnd.uniform(-.25, .25); d = R * rnd.uniform(.56, .70); top = h + H * rnd.uniform(.74, .84)
        mi = (t[0] + d * .5 * math.cos(a), top - .8, t[2] + d * .5 * math.sin(a)); bo = (t[0] + d * math.cos(a), top - .2, t[2] + d * math.sin(a))
        boudin(m, t, mi, r0 * .55, .7, ecorce); boudin(m, mi, bo, .7, .5, ecorce); noeuds.append((*bo, R * rnd.uniform(.36, .44)))
    # dôme de feuillage, creux dessous
    bas = {}
    for (a, b, c, r) in noeuds:
        k = math.ceil(r) + 1
        for X in range(math.floor(a) - k, math.floor(a) + k + 1):
            for Z in range(math.floor(c) - k, math.floor(c) + k + 1):
                for Y in range(math.floor(b) - k, math.floor(b) + k + 1):
                    dy = Y + .5 - b; e = math.sqrt((X + .5 - a) ** 2 + (dy / (.72 if dy > 0 else .42)) ** 2 + (Z + .5 - c) ** 2) + 1.1 * (hz(X, Y, Z, graine) - .5)
                    if e <= r and Y > h + (4 if R > 4.5 else 3): m.poser(X, Y, Z, f(X, Y, Z)); bas[X, Z] = min(bas.get((X, Z), 999), Y)
    # les rameaux qui pleurent : rideaux par mèches, plus longs au bord
    for (X, Z), Y in sorted(bas.items()):
        d = math.hypot(X + .5 - t[0], Z + .5 - t[2]) / R; ang = math.atan2(Z + .5 - t[2], X + .5 - t[0])
        g = m.sol(X, Z); g = h if g is None or abs(g - h) > 4 else g
        meche = bruit(ang * R * 1.0 + 50, d * 3, 1.6, graine)
        bord = sum((X + i, Z + j) not in bas for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)))
        if bord and meche > SEUIL: fin = g + 1.3 + (Y - g) * (1 - LONG) + 6 * (1 - meche) * (1 if R > 4.5 else .5) + 1.6 * hz(X, Z, 8)
        elif d > .5 and hz(X, Z, 3) > .88: fin = g + 3.4 + 4 * hz(X, Z, 9)
        elif bord: fin = Y - 1 - 2 * hz(X, Z, 6)
        else: continue
        if any(m.chemin(X + i, Z + j) for i in (-1, 0, 1) for j in (-1, 0, 1)): fin = max(fin, g + 5)
        for y in range(Y - 1, int(fin), -1):
            if m.lire(X, y, Z) not in AIR: break
            m.poser(X, y, Z, f(X, y, Z))

def mort(m, x, z, H, graine, sorte="tordu", clair=False):
    rnd = random.Random(graine); h = m.sol(x, z); cx, cz = x + .5, z + .5; BOIS = "stripped_poplar" if clair else "pale_oak"; CLO = "poplar_fence" if clair else "dark_oak_fence"
    if sorte == "couche": souche(m, x, z, graine, BOIS, CLO, rnd); pieds(m, x, z, graine, 3); return
    bois = lambda x, y, z: BOIS + "_wood[axis=y]"
    r0 = .55 + H * .05 + (.45 if sorte == "casse" else 0); a = rnd.uniform(0, math.tau); racines(m, cx, cz, h, r0, 5, bois, rnd)
    def brindille(b, a):
        x, y, z = (math.floor(v) for v in b)
        for i in range(rnd.randint(1, 2)):
            if abs(math.cos(a)) > abs(math.sin(a)): x += 1 if math.cos(a) > 0 else -1
            else: z += 1 if math.sin(a) > 0 else -1
            m.poser(x, y, z, CLO)
        if rnd.random() < .75: m.poser(x, y + 1, z, CLO)
    def branche(o, a, L, r, niveau, pente=(.6, 1.2)):
        p = o; monte = rnd.uniform(*pente)
        for i in range(3):
            q = (p[0] + L / 3 * math.cos(a), min(p[1] + L / 3 * monte, h + H), p[2] + L / 3 * math.sin(a)); boudin(m, p, q, r, max(.5, r - .15), bois); p = q; a += rnd.uniform(-.55, .55); monte += rnd.uniform(-.1, .45); r = max(.5, r - .15)
            if niveau and i: branche(p, a + rnd.choice((-1, 1)) * rnd.uniform(.7, 1.2), L * .5, .5, niveau - 1, pente)
        brindille(p, a)
    def tronc(base_, a, haut, pen, r0, tord=1.0, n=5):
        P = [base_]; p = base_; b = rnd.uniform(0, math.tau)
        for i in range(1, n + 1):
            b += rnd.uniform(.5, 1.5); d = rnd.uniform(.4, 1.3) * tord; t = i / n
            q = (base_[0] + d * math.cos(b) + pen * t * math.cos(a), base_[1] + haut * t, base_[2] + d * math.sin(b) + pen * t * math.sin(a)); boudin(m, p, q, r0 * (1 - .13 * (i - 1)), r0 * (1 - .13 * i), bois); p = q; P.append(q)
        return P
    pied = (cx, h + .5, cz); b = rnd.uniform(0, math.tau)
    if sorte == "casse":                                                  # tronc brisé net, une ou deux branches
        P = tronc(pied, a, H * .55, .8, r0, .5); X, Y, Z = (math.floor(v) for v in P[-1])
        for i, k in ((0, 0), (1, 0), (0, 1)):
            for y in range(rnd.randint(1, 3)): m.poser(X + i, Y + 1 + y, Z + k, bois(0, 0, 0))
        branche(P[3], b, H * .38, .5, 1)
        if rnd.random() < .6: branche(P[2], b + 2.6, H * .25, .5, 0)
    elif sorte == "fourche":                                              # deux troncs en V
        P = tronc(pied, a, H * .32, .5, r0, .4, 3)
        for s, e in ((0, .52), (math.pi + rnd.uniform(-.5, .5), .42)):
            Q = tronc(P[-1], a + s, H * e, H * .26, r0 * .75, .5, 4)
            for k in (2, 3, 4): branche(Q[k], a + s + rnd.uniform(-1.3, 1.3), H * rnd.uniform(.22, .34), .5, 1 if k == 4 else 0)
    elif sorte == "penche":                                               # couché par le vent, branches du même côté
        P = tronc(pied, a, H * .68, H * .36, r0, .5)
        for k in (2, 3, 4, 5, 5): branche(P[k], a + rnd.uniform(-1.0, 1.0), H * rnd.uniform(.26, .40), .5, 1 if k > 3 else 0, (.2, .8))
    elif sorte == "fin":                                                  # grand mât presque nu
        P = tronc(pied, a, H * .9, .8, r0 * .8, .6, 6)
        for i, k in enumerate((3, 4, 5, 6)): branche(P[k], b + 2.4 * i, H * rnd.uniform(.16, .26), .5, 0, (.1, .7))
    else:                                                                 # tordu, large ramure
        P = tronc(pied, a, H * .82, 0, r0)
        for i, k in enumerate((2, 3, 4, 5, 5)): b += 2.4 + rnd.uniform(-.4, .4); branche(P[k], b, H * rnd.uniform(.30, .46) * (1 if k < 5 else .75), .5, 1)
    pieds(m, x, z, graine, 3 if sorte in ("fin", "casse") else 4)

def pieds(m, x, z, graine, R):
    """Terre nue et broussailles sèches au pied des arbres morts."""
    for X in range(x - R, x + R + 1):
        for Z in range(z - R, z + R + 1):
            d = math.hypot(X - x, Z - z) + 2 * (hz(X, Z, graine) - .5); g = m.sol(X, Z)
            if d > R or g is None or m.chemin(X, Z) or (X, g, Z) in m.interdit: continue
            haut = m.lire(X, g + 1, Z)
            if d < R - .6 and base(m.avant(X, g, Z)) in ("grass_block", "moss_block", "dirt", "rooted_dirt"): m.W[X, g, Z] = "coarse_dirt" if hz(X, Z, 3) < .7 else "rooted_dirt"
            if haut in AIR and base(m.lire(X, g, Z)) in ("coarse_dirt", "rooted_dirt", "grass_block"):
                a = hz(X, Z, 12)
                if a < .07: m.poser(X, g + 1, Z, "dead_bush")

def souche(m, x, z, graine, BOIS, CLO, rnd):
    """Un tronc tombé à côté de sa souche, dans la direction la plus longue."""
    h = m.sol(x, z); mieux = (0, 0)
    for a, (dx, dz) in enumerate(((1, 0), (0, 1), (-1, 0), (0, -1))):
        L = 0
        while L < 8 and m.sol(x + dx * (L + 2), z + dz * (L + 2)) == h and not m.chemin(x + dx * (L + 2), z + dz * (L + 2)) and m.avant(x + dx * (L + 2), h + 1, z + dz * (L + 2)) in AIR: L += 1
        mieux = max(mieux, (L, a))
    L, a = mieux; dx, dz = ((1, 0), (0, 1), (-1, 0), (0, -1))[a]; axe = "xz"[a % 2]
    racines(m, x + .5, z + .5, h, .9, 5, lambda *q: BOIS + "_wood[axis=y]", rnd)
    for y in range(h + 1, h + 3): m.poser(x, y, z, BOIS + "_log[axis=y]")
    for i in range(2, L + 2):
        m.poser(x + dx * i, h + 1, z + dz * i, f"{BOIS}_log[axis={axe}]")
        if i in (L - 1, L + 1):
            for c in (-1, 1):
                if hz(x, z, i, c) > .4 and m.sol(x + dx * i + c * dz, z + dz * i + c * dx) == h: m.poser(x + dx * i + c * dz, h + 1, z + dz * i + c * dx, CLO)
        if i == L: m.poser(x + dx * i, h + 2, z + dz * i, CLO)

def places(m, zones, k, voulus, marge, haut_min, chemin, graine):
    """voulus = [(allure, écart)] du plus grand au plus petit. Loin des chemins, des décors, du vide et de la roche ; deux voisins n'ont jamais la même allure."""
    C = []
    for j, i in np.argwhere(zones == k):
        x, z = int(i) + X0, int(j) + Z0; h = m.sol(x, z)
        if h is None: continue
        if any(m.chemin(x + a, z + b) or m.sol(x + a, z + b) is None or abs(m.sol(x + a, z + b) - h) > 3 or (x + a, z + b) in m.colint for a in range(-chemin, chemin + 1) for b in range(-chemin, chemin + 1) if a * a + b * b <= chemin * chemin): continue
        if any(not (0 <= j + b < 256 and 0 <= i + a < 256) or zones[j + b, i + a] != k for a, b in ((marge, 0), (-marge, 0), (0, marge), (0, -marge))): continue
        p = min(m.plafond(x + a, z + b, h) for a in range(-6, 7, 2) for b in range(-6, 7, 2))
        if p >= haut_min: C.append((x, z, p))
    best, note = [], -1
    for e in range(80):
        rnd = random.Random(graine * 100 + e); r = []
        for s, ec in voulus:
            c = rnd.sample(C, min(len(C), 160))
            for q in c:
                D = [(math.hypot(q[0] - o[0], q[1] - o[1]), o) for o in r]
                if s == "haut" and q[2] < 18: continue
                if all(d >= ec + o[4] for d, o in D) and not (D and min(D)[1][3] == s and min(D)[0] < ec * 3): r.append((*q, s, ec)); break
        v = sum(o[4] for o in r) + 2 * len(r)
        if v > note: best, note = r, v
    return best, len(C)

def batir():
    m = M(); Z = np.load(ICI / "donnees/zones.npy"); L = []
    G = {"vieux": 7.0, "saule": 5.6, "penche": 5.6, "haut": 4.8, "jeune": 3.6}
    for k, V in ((11, ["vieux"] * 4 + ["saule", "penche", "haut"] * 4 + ["saule"] * 2 + ["jeune"] * 11), (12, ["vieux"] * 2 + ["saule", "haut", "penche"] * 2 + ["jeune"] * 6)):
        P, n = places(m, Z, k, [(s, G[s]) for s in V], 3, 12, 4, 3); print("zone", k, n, "places possibles,", len(P), "saules")
        for i, (x, z, p, s, _) in enumerate(P):
            R = SAULES[s][0] * (.9 + .2 * hz(x, z, 1)); H = min(max(R * SAULES[s][1] * (.92 + .16 * hz(x, z, 2)), 7.5), p - 2); t = (i * 3 + int(4 * hz(x, z, 7))) % 4; saule(m, x, z, R, H, x * 1000 + z, s, t); L.append(("saule", s, x, m.sol(x, z), z, round(R, 1), round(H, 1), t))
    g = {"tordu": 3.2, "fourche": 3.0, "penche": 3.0, "casse": 2.4, "fin": 2.2, "couche": 2.4}; HM = {"tordu": 13, "fourche": 13, "penche": 12, "casse": 13, "fin": 15, "couche": 3}
    for k, V in ((21, "tordu fourche penche casse fin couche fin casse"), (22, "fourche fin casse"), (23, "tordu penche fourche fin casse couche")):
        P, n = places(m, Z, k, [(s, g[s]) for s in V.split()], 1 if k == 21 else 0, 9, 2, 5); print("zone", k, n, "places possibles,", len(P), "arbres morts")
        for i, (x, z, p, s, _) in enumerate(P):
            H = min(HM[s] * (.85 + .3 * hz(x, z, 1)), p - 2); c = s in ("casse", "fin") and hz(x, z, 6) < .6 or s == "couche"; mort(m, x, z, H, x * 1000 + z, s, c); L.append(("mort", s, x, m.sol(x, z), z, round(H, 1), "clair" if c else "sombre"))
    for (x, y, z), b in list(m.W.items()):                                # les clôtures se touchent
        if b in ("dark_oak_fence", "poplar_fence"):
            c = {}
            for d, (i, j) in {"east": (1, 0), "north": (0, -1), "south": (0, 1), "west": (-1, 0)}.items():
                v = base(m.lire(x + i, y, z + j)); c[d] = v.endswith(("_wood", "_log", "_fence"))
            m.W[x, y, z] = b + "[" + ",".join(f"{d}={str(v).lower()}" for d, v in c.items()) + ",waterlogged=false]"
    return m, L

def zipper(m, cible):
    import zipfile
    paquet.NS = "arbres_plateau"; r = paquet.fabriquer(m, cible); z = zipfile.ZipFile(cible); f = {n: z.read(n) for n in z.namelist()}; z.close()
    for n in f:
        if n.endswith((".mcfunction", "pack.mcmeta")):
            t = f[n].decode()
            for a, b in (("Les chemins du carnaval sont tracés.", "Les arbres du plateau sont plantés."), ("Les chemins du carnaval ont été retirés.", "Les arbres du plateau ont été retirés."), ("les chemins du carnaval", "les arbres du plateau"), ("cette version des chemins", "cette version des arbres"), ("installer 60s", "installer 75s")): t = t.replace(a, b)
            f[n] = t.encode()
    with zipfile.ZipFile(cible, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as o:
        for n in sorted(f): o.writestr(zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)), f[n], zipfile.ZIP_DEFLATED)
    return r

if __name__ == "__main__":
    m, L = batir(); [print(*l) for l in L]
    c, n, v = zipper(m, sys.argv[1]); print(len(c), "blocs,", n, "tuiles, version", v)
    Path(sys.argv[1]).with_suffix(".json").write_text(json.dumps({"%d %d %d" % p: [b, m.avant(*p)] for p, b in sorted(c.items())}))
