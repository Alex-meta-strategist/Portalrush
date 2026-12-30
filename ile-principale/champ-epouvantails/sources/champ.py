"""Champ de blé et de citrouilles avec épouvantails (zone rouge du créateur), plateau du carnaval, 29 décembre 2026.
python champ.py <sortie.zip>   (lit donnees/carte.npz = terrain relevé, donnees/zone.npy = trait du créateur reprojeté)"""
import json, math, sys, zipfile
from pathlib import Path
import numpy as np
from outils3d import bruit, base
import paquet
ICI = Path(__file__).resolve().parent; X0, Y0, Z0 = -320, -64, -96; NS = "champ_epouvantails"
SOL = ("grass_block", "dirt", "rooted_dirt", "moss_block", "coarse_dirt", "packed_mud", "podzol", "dirt_path", "mud", "green_concrete_powder", "lime_concrete_powder")
PLANTE = ("short_grass", "tall_grass", "fern", "large_fern", "dandelion", "poppy", "dead_bush", "leaf_litter", "bush")
AIR = ("air", "cave_air", "void_air") + PLANTE
def hz(*a):
    t = 7
    for v in a: t = (t * 1000003 ^ int(v) * 374761393) & 0xFFFFFFFF
    t = ((t ^ t >> 13) * 1274126177) & 0xFFFFFFFF
    return ((t ^ t >> 16) & 0xFFFF) / 65535
V4 = ((1, 0), (-1, 0), (0, 1), (0, -1)); V8 = V4 + ((1, 1), (1, -1), (-1, 1), (-1, -1))
NOM = {(0, -1): "north", (0, 1): "south", (1, 0): "east", (-1, 0): "west"}

class M:
    def __init__(s):
        d = np.load(ICI / "donnees/carte.npz"); s.V = d["V"]; s.N = [str(n) for n in d["noms"]]; s.W = {}; s.mem = {}
    def avant(s, x, y, z):
        i, j, k = y - Y0, z - Z0, x - X0
        return s.N[s.V[i, j, k]] if 0 <= i < 384 and 0 <= j < s.V.shape[1] and 0 <= k < s.V.shape[2] else "air"
    def lire(s, x, y, z): return s.W.get((x, y, z)) or s.avant(x, y, z)
    def sol(s, x, z):
        if (x, z) not in s.mem:
            r = None
            for y in range(263, 240, -1):
                b = base(s.avant(x, y, z))
                if b in SOL: r = y; break
                if b not in AIR and b != "light": break          # un décor est posé là : on n'y touche pas
            s.mem[x, z] = r
        return s.mem[x, z]
    def mettre(s, x, y, z, b): s.W[int(x), int(y), int(z)] = b
    def poser(s, x, y, z, b):
        if base(s.lire(int(x), int(y), int(z))) in AIR + ("wheat", "pumpkin_stem", "attached_pumpkin_stem", "pumpkin"): s.mettre(x, y, z, b)

CHEMINS = [[(-213, 9), (-219, 12), (-227, 16), (-236, 18), (-247, 19), (-256, 21), (-264, 22)], [(-236, 18), (-234, 26), (-236, 34), (-233, 44)]]
def ligne(P):
    for (a, b), (c, d) in zip(P, P[1:]):
        n = int(math.dist((a, b), (c, d)) * 3)
        for i in range(n + 1): yield a + (c - a) * i / n, b + (d - b) * i / n

def batir():
    m = M(); zone = np.load(ICI / "donnees/zone.npy")
    route = {(x, z) for x in range(-270, -200) for z in range(-15, 50) if m.sol(x, z) and base(m.avant(x, m.sol(x, z), z)) == "dirt_path"}
    ch = set()
    for P in CHEMINS:
        for x, z in ligne(P):
            r = 1.45 + .45 * bruit(x, z, 5, 3)
            for i in range(-3, 4):
                for j in range(-3, 4):
                    c = (math.floor(x) + i, math.floor(z) + j)
                    if math.dist((c[0] + .5, c[1] + .5), (x + .5, z + .5)) <= r and m.sol(*c) and c not in route: ch.add(c)
    libre = lambda x, z: m.sol(x, z) is not None and all(base(m.avant(x, y, z)) in AIR + ("light",) for y in range(m.sol(x, z) + 1, m.sol(x, z) + 14))
    brut = {(int(i) + X0, int(j) + Z0) for j, i in np.argwhere(zone)}
    plein = {(x, z) for x in range(-270, -200) for z in range(-15, 50) if sum((x + a, z + b) in brut for a in range(-2, 3) for b in range(-2, 3)) >= 13}   # contour lissé
    F = {(x, z) for x, z in plein if libre(x, z) and all(m.sol(x + a, z + b) is not None and abs(m.sol(x + a, z + b) - m.sol(x, z)) < 2 for a in range(-2, 3) for b in range(-2, 3)) and not any((x + a, z + b) in route for a in range(-2, 3) for b in range(-2, 3))}
    for _ in range(3): F = {c for c in F if sum((c[0] + a, c[1] + b) in F for a, b in V8) >= 5}
    pile, bon = [(-240, 25)], {(-240, 25)}
    while pile:
        x, z = pile.pop()
        for a, b in V4:
            q = (x + a, z + b)
            if q in F and q not in bon: bon.add(q); pile.append(q)
    F = bon; bord = {c for c in F if any((c[0] + a, c[1] + b) not in F for a, b in V4)}
    # ---- chemins
    for x, z in ch:
        h = m.sol(x, z); a = hz(x, z, 1)
        if (x, z) not in F and not libre(x, z): continue
        m.mettre(x, h, z, "dirt_path" if a < .66 else "coarse_dirt" if a < .82 else "packed_mud" if a < .92 else "rooted_dirt")
        if base(m.avant(x, h + 1, z)) in PLANTE: m.mettre(x, h + 1, z, "air")
        if any((x + i, z + j) in ch and (m.sol(x + i, z + j) or 0) == h + 1 for i, j in V4):
            m.mettre(x, h, z, "packed_mud"); m.mettre(x, h + 1, z, "mud_brick_slab[type=bottom,waterlogged=false]")
    pres = lambda c, r: any((c[0] + a, c[1] + b) in ch for a in range(-r, r + 1) for b in range(-r, r + 1) if a * a + b * b <= r * r + .5)
    # ---- clôture
    clo = {c for c in bord if not pres(c, 1)}
    for x, z in clo:
        h = m.sol(x, z); m.poser(x, h + 1, z, "spruce_fence")
        if any((x + a, z + b) in clo and m.sol(x + a, z + b) == h + 1 for a, b in V4): m.poser(x, h + 2, z, "spruce_fence")
    int_ = {c for c in F if c not in bord and c not in ch}
    cult = {c for c in int_ if not pres(c, 1) and not any((c[0] + a, c[1] + b) in bord for a, b in V4)}
    axe = sorted(ligne(CHEMINS[0])); zc = lambda x: min(axe, key=lambda p: abs(p[0] - x))[1]
    ble = {c for c in cult if c[1] > zc(c[0])}; cit = cult - ble
    # ---- eau : rigoles, seulement là où elle ne peut pas couler
    eau = {(x, z) for x, z in cult if z in (-2, 7, 25, 34) and all((x + a, z + b) in cult and m.sol(x + a, z + b) >= m.sol(x, z) for a, b in V4)}
    eau = {(x, z) for x, z in eau if (x + 1, z) in eau or (x - 1, z) in eau}
    for x, z in eau:
        m.mettre(x, m.sol(x, z), z, "water[level=0]")
        for a, e, b in ((0, -1, 0), (1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1)):   # la poudre durcirait au contact de l'eau
            q = (x + a, m.sol(x, z) + e, z + b)
            if "powder" in m.lire(*q): m.mettre(*q, "green_concrete")
    TERRE = "farmland[moisture=7]"
    def planter(x, z, terre, b=None):
        h = m.sol(x, z); m.mettre(x, h, z, terre)
        if b: m.mettre(x, h + 1, z, b)
        elif base(m.avant(x, h + 1, z)) in PLANTE: m.mettre(x, h + 1, z, "air")
    for x, z in ble - eau:
        n = bruit(x, z, 6, 11) * .8 + hz(x, z, 2) * .2; planter(x, z, TERRE, f"wheat[age={7 if n > .34 else 6 if n > .2 else 5}]")
    # ---- citrouilles : un rang de tiges, un rang de fruits, une allée de terre
    fruits = set()
    for x, z in sorted(cit - eau):
        r = z % 3
        if r == 1 and hz(x, z, 5) < .82 and (x, z + 1) in cit - eau and m.sol(x, z + 1) == m.sol(x, z): fruits.add((x, z))
    for x, z in cit - eau:
        r = z % 3
        if (x, z) in fruits: planter(x, z, "rooted_dirt" if hz(x, z, 6) < .5 else "coarse_dirt", "pumpkin")
        elif r == 2: planter(x, z, TERRE, "attached_pumpkin_stem[facing=north]" if (x, z - 1) in fruits else f"pumpkin_stem[age={3 + int(4 * hz(x, z, 7))}]")
        else:
            a = hz(x, z, 8); planter(x, z, "coarse_dirt" if a < .55 else "rooted_dirt", "leaf_litter[facing=%s,segment_amount=%d]" % (("north", "south", "east", "west")[int(hz(x, z, 9) * 3.99)], 1 + int(3.9 * hz(x, z, 10))) if hz(x, z, 11) < .16 else None)
    # ---- citrouilles géantes, épouvantails, foin, lanternes
    pris = []
    def degager(cx, cz, r, terre="coarse_dirt"):
        pris.append((cx, cz, r))
        for x in range(cx - r - 1, cx + r + 2):
            for z in range(cz - r - 1, cz + r + 2):
                if (x, z) in int_ and math.hypot(x - cx, z - cz) <= r + .3:
                    h = m.sol(x, z); m.mettre(x, h, z, terre if hz(x, z, 12) < .7 else "rooted_dirt"); m.mettre(x, h + 1, z, "air")
    for cx, cz, R in ((-232, 1, 3.3), (-251, 8, 2.6), (-240, 11, 2.0)):
        degager(cx, cz, math.ceil(R)); h = m.sol(cx, cz); H = R * .82; cy = h + .4 + H
        for x in range(cx - 5, cx + 6):
            for z in range(cz - 5, cz + 6):
                for y in range(h + 1, h + 9):
                    dx, dz, dy = x - cx, z - cz, y + .5 - cy; d = math.hypot(dx, dz); t = math.atan2(dz, dx)
                    if (d / (R * (1 + .05 * math.cos(8 * t)))) ** 2 + (dy / H) ** 2 <= 1.02: m.mettre(x, y, z, "orange_terracotta" if math.cos(8 * t) < -.25 and d > 1 else "orange_concrete")
        top = max(y for (x, y, z), b in m.W.items() if (x, z) == (cx, cz)); m.mettre(cx, top, cz, "green_terracotta"); m.mettre(cx, top + 1, cz, "stripped_mangrove_log[axis=y]" if R > 3 else "mangrove_fence")
        if R > 3: m.mettre(cx + 1, top + 1, cz, "mangrove_fence")
        for i in range(14):                                            # feuilles rampantes
            t = i * 2.4; d = R + .8 + 1.4 * hz(i, cx); x, z = round(cx + d * math.cos(t)), round(cz + d * math.sin(t))
            if (x, z) in int_ and (x, z) not in eau and base(m.lire(x, m.sol(x, z), z)) != "farmland": m.poser(x, m.sol(x, z) + 1, z, "azalea_leaves[distance=7,persistent=true,waterlogged=false]" if i % 3 == 0 else "moss_carpet")
    def vers(cx, cz):
        px, pz = min(ch, key=lambda c: math.dist(c, (cx, cz))); dx, dz = px - cx, pz - cz
        return ((1 if dx > 0 else -1), 0) if abs(dx) > abs(dz) else (0, 1 if dz > 0 else -1)
    def epouvantail(cx, cz, veste, bas, chapeau, lanterne, bras):
        f = vers(cx, cz); r = (-f[1], f[0]); h = m.sol(cx, cz); degager(cx, cz, 1)
        P = lambda a, y, b: m.mettre(cx + a * r[0], h + y, cz + a * r[1], b)
        P(0, 1, "spruce_fence"); P(0, 2, bas); P(0, 3, veste); P(0, 4, f"carved_pumpkin[facing={NOM[f]}]")
        for s in (-1, 1):
            y = 3 + (bras if s > 0 else 0)
            if y > 3: P(s, 3, "spruce_fence")
            P(s, y, "spruce_fence"); P(2 * s, y, "spruce_fence")
        if lanterne: P(-2, 2, "lantern[hanging=true,waterlogged=false]")
        P(0, 5, chapeau)
    HAUT = {"feutre": "dark_oak_slab[type=bottom,waterlogged=false]", "paille": "yellow_carpet", "brun": "brown_carpet", "noir": "black_carpet"}
    for cx, cz, v, b, c, l, br in ((-226, 23, "red_wool", "blue_wool", "paille", 1, 0), (-218, 27, "brown_wool", "hay_block[axis=y]", "feutre", 0, 1), (-227, 34, "green_wool", "brown_wool", "brun", 1, 0), (-259, 28, "blue_wool", "hay_block[axis=y]", "paille", 1, 1), (-243, 38, "purple_wool", "black_wool", "noir", 1, 0),
                                (-257, 3, "orange_wool", "brown_wool", "feutre", 1, 0), (-243, 1, "red_wool", "hay_block[axis=y]", "noir", 0, 1), (-226, 8, "cyan_wool", "brown_wool", "paille", 1, 0)):
        cx, cz = min((q for q in cult if all((q[0] + a, q[1] + e) in cult - eau for a, e in V8)), key=lambda q: math.dist(q, (cx, cz))); epouvantail(cx, cz, v, b, HAUT[c], l, br)
    grand(m, -248, 30, degager)
    for cx, cz in ((-229, 13), (-243, 15), (-231, 31), (-254, 25), (-240, 40)):  # bottes de foin
        for (a, y, b), k in zip(((0, 1, 0), (1, 1, 0), (0, 1, 1), (0, 2, 0)), "xzxz"):
            x, z = cx + a, cz + b
            if (x, z) in int_ and (x, z) not in eau and m.sol(x, z) == m.sol(cx, cz) and not any(math.dist((x, z), q[:2]) <= q[2] + .5 for q in pris):
                h = m.sol(x, z)
                if base(m.lire(x, h, z)) == "farmland": m.mettre(x, h, z, "coarse_dirt")
                if y == 1 or base(m.lire(x, h + 1, z)) == "hay_block": m.mettre(x, h + y, z, f"hay_block[axis={k}]")
    portes = []
    for x, z in sorted(clo, key=lambda c: min(math.dist(c, q) for q in ch)):   # de chaque côté des entrées
        if pres((x, z), 2) and all(math.dist((x, z), q) > 3 for q in portes):
            portes.append((x, z))
            h = m.sol(x, z); y = h + 1
            while base(m.lire(x, y, z)) == "spruce_fence": y += 1
            m.mettre(x, y, z, "spruce_fence"); f = vers(x, z); m.mettre(x, y + 1, z, f"jack_o_lantern[facing={NOM[f]}]")
    L = [(x, z) for x, z in sorted(int_) if pres((x, z), 1) and (x, z) not in ch and base(m.lire(x, m.sol(x, z) + 1, z)) in AIR]; mis = []
    for c in L:
        if all(math.dist(c, q) > 9 for q in mis) and min(math.dist(c, q) for q in clo) > 4:
            mis.append(c); m.mettre(c[0], m.sol(*c) + 1, c[1], f"jack_o_lantern[facing={NOM[vers(*c)]}]")
    feux = [(x, z) for (x, y, z), b in m.W.items() if base(b) in ("jack_o_lantern", "lantern", "shroomlight")]
    for x, z in sorted(clo, key=lambda c: math.atan2(c[1] - 17, c[0] + 240)):   # une citrouille allumée de loin en loin sur la clôture
        if all(math.dist((x, z), q) > 7.5 for q in feux):
            y = m.sol(x, z) + 1
            while base(m.lire(x, y, z)) == "spruce_fence": y += 1
            m.mettre(x, y, z, f"jack_o_lantern[facing={NOM[vers(x, z)]}]"); feux.append((x, z))
    for (x, y, z), b in list(m.W.items()):
        if b.startswith("attached_pumpkin_stem") and m.lire(x, y, z - 1) != "pumpkin": m.W[x, y, z] = "pumpkin_stem[age=5]"
    for x, z in int_:                                                  # herbes et fleurs des bordures
        h = m.sol(x, z); g = base(m.lire(x, h, z)); a = hz(x, z, 20)
        if (x, z) not in cult and g in ("grass_block", "moss_block", "rooted_dirt") and base(m.lire(x, h + 1, z)) == "air":
            b = "short_grass" if a < .30 else "poppy" if a < .35 else "cornflower" if a < .39 else "oxeye_daisy" if a < .43 else None
            if b: m.mettre(x, h + 1, z, b)
    PLEIN = ("_wool", "_fence", "_log", "_wood", "hay_block", "_terracotta", "_concrete", "grass_block", "dirt", "moss_block", "packed_mud", "_powder")
    for (x, y, z), b in list(m.W.items()):
        if b in ("spruce_fence", "mangrove_fence"):
            m.W[x, y, z] = b + "[" + ",".join(f"{d}={str(base(m.lire(x + i, y, z + j)).endswith(PLEIN)).lower()}" for d, (i, j) in (("east", (1, 0)), ("north", (0, -1)), ("south", (0, 1)), ("west", (-1, 0)))) + ",waterlogged=false]"
    print("champ", len(F), "blé", len(ble - eau), "citrouilles", len(fruits), "eau", len(eau), "clôture", len(clo), "chemin", len(ch), "lanternes", len(mis))
    return m, dict(F=F, ch=ch, clo=clo, eau=eau, route=route)

def grand(m, cx, cz, degager):
    """Le grand épouvantail, 17 blocs de haut, tourné vers le chemin (nord-est) : f = avant, r = côté."""
    f, r = (0, -1), (1, 0); h = m.sol(cx, cz); degager(cx, cz, 3)
    def P(a, y, b, q): m.mettre(cx + a * r[0] + b * f[0], h + y, cz + a * r[1] + b * f[1], q)
    laine = lambda a, y, b: "red_wool" if (a + y) % 4 == 0 or y % 3 == 0 and hz(a, y, b) < .8 else "brown_wool"
    for y in range(1, 5): P(0, y, 0, "spruce_log[axis=y]")
    for a, b in V4: P(a, 1, b, "spruce_fence")
    for y in range(4, 10):                                              # veste rapiécée, paille en bas
        for a in range(-2, 3):
            for b in (-1, 0, 1):
                if y == 4 and hz(a, b, 3) < .35: continue
                P(a, y, b, "hay_block[axis=y]" if y == 4 or y == 5 and hz(a, b, 4) < .4 else "yellow_wool" if (a, y, b) in ((1, 7, 1), (-2, 6, 1)) else "black_wool" if a == 0 and b == 1 and y in (6, 8) else laine(a, y, b))
    for s in (-1, 1):                                                   # bras en croix, manches, mains de paille
        for i in range(3, 9):
            if i < 7:
                for y in (8, 9):
                    for b in (0, 1): P(s * i, y, b, laine(i, y, b))
            else: P(s * i, 9, 0, "hay_block[axis=x]")
        for i, k in ((4, 7), (6, 7), (7, 8), (8, 8)): P(s * i, k, 0, "hay_block[axis=y]" if i > 6 or hz(s, i) < .5 else "spruce_fence")
        P(s * 8, 7, 0, "lantern[hanging=true,waterlogged=false]")
    P(0, 10, 0, "hay_block[axis=y]")
    for a, b in ((-1, 0), (1, 0), (0, 1), (0, -1)): P(a, 10, b, "hay_block[axis=x]")
    visage = ("#####", "#n#n#", "#o#o#", "n###n", "#nnn#")                # yeux luisants et large sourire
    for y in range(5):
        for a in range(-2, 3):
            for b in range(-2, 3):
                coin = (abs(a) == 2) + (abs(b) == 2) + (y in (0, 4))
                if coin == 3 or abs(a) == 2 and abs(b) == 2 and not (b == 2 and 0 < y < 4): continue
                q = "orange_terracotta" if (a in (-1, 1)) != (abs(b) == 1) and y < 4 else "orange_concrete"
                if b == 2: q = {"o": "shroomlight", "n": "black_concrete"}.get(visage[4 - y][a + 2], "orange_concrete")
                P(a, 11 + y, b, q)
    for a in range(-3, 4):                                              # chapeau
        for b in range(-3, 4):
            if abs(a) + abs(b) < 6: P(a, 16, b, "dark_oak_slab[type=bottom,waterlogged=false]" if max(abs(a), abs(b)) > 1 else "brown_wool")
            if max(abs(a), abs(b)) <= 1: P(a, 17, b, "brown_wool" if (a, b) != (1, 1) else "yellow_wool")
    P(0, 18, 0, "brown_wool"); P(1, 18, 0, "dark_oak_slab[type=bottom,waterlogged=false]")

def zipper(m, cible):
    paquet.NS = NS; r = paquet.fabriquer(m, cible); z = zipfile.ZipFile(cible); f = {n: z.read(n) for n in z.namelist()}; z.close()
    for n in f:
        if n.endswith((".mcfunction", "pack.mcmeta")):
            t = f[n].decode()
            for a, b in (("Les chemins du carnaval sont tracés.", "Le champ aux épouvantails est planté."), ("Les chemins du carnaval ont été retirés.", "Le champ aux épouvantails a été retiré."), ("les chemins du carnaval", "le champ aux épouvantails"), ("cette version des chemins", "cette version du champ"), ("installer 60s", "installer 90s")): t = t.replace(a, b)
            if "/retirer/" in n and "run place template" in t:            # les cultures d'abord, sinon elles tombent en objets
                L = t.split("\n"); i = next(i for i, l in enumerate(L) if "run place template" in l); x0, y0, z0 = map(int, L[i].split()[-3:]); x1, z1 = map(int, L[0].split()[-2:])
                L[i:i] = [f"execute in minecraft:overworld run fill {x0} 250 {z0} {x1} 256 {z1} air replace #{NS}:cultures strict"]; t = "\n".join(L)
            f[n] = t.encode()
    f[f"data/{NS}/tags/block/cultures.json"] = json.dumps({"values": ["minecraft:" + b for b in ("wheat", "pumpkin_stem", "attached_pumpkin_stem", "short_grass", "poppy", "cornflower", "oxeye_daisy", "leaf_litter", "moss_carpet")]}).encode()
    with zipfile.ZipFile(cible, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as o:
        for n in sorted(f): o.writestr(zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)), f[n], zipfile.ZIP_DEFLATED)
    return r

if __name__ == "__main__":
    m, _ = batir(); c, n, v = zipper(m, sys.argv[1]); print(len(c), "blocs,", n, "tuiles, version", v)
    Path(sys.argv[1]).with_suffix(".json").write_text(json.dumps({"%d %d %d" % p: [b, m.avant(*p)] for p, b in sorted(c.items())}))
