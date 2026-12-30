"""Le gros bateau minier (marron) : coque de pin, foreuse à la proue, trois mâts, roues, cale ouverte, cabine du capitaine."""
from monde2 import *
CX, CZ, PONT, DEMI = -574, -132, 252, 47                    # l'avant regarde le nord (z décroissant)
H = 17; LARG = 12
def largeur(t, v):
    """Demi-largeur au point t (-1 proue, 1 poupe) et à la hauteur v (0 quille, H pont)."""
    q = 13 * max(0, -t) ** 3.2 + 6 * max(0, t) ** 4
    if v < q: return -1
    f = (1 - abs(t) ** 2.3) ** .75 if t < 0 else (1 - .62 * t ** 4) ** .9
    return LARG * f * ((v - q + .6) / (H - q + .6)) ** .42
SKULL = ["..#####..", ".#######.", "#..###..#", "#..###..#", "####.####", ".#######.", "..#.#.#..", "..#####.."]
PIC = ["#.......#", ".#.....#.", "..#...#..", "...#.#...", "....#....", "...#.#...", "..#...#..", ".#.....#.", "#.......#"]
def batir(m):
    P = lambda t: CZ + round(t * DEMI); S = set(); cot = {}
    haut = lambda t: H + (5 if t < -.62 else 6 if t > .52 else 0)
    for z in range(CZ - DEMI, CZ + DEMI + 1):
        t = (z - CZ) / DEMI
        for v in range(0, haut(t) + 1):
            w = largeur(t, min(v, H)) + (.12 * (v - H) if v > H else 0)
            for a in range(-16, 17):
                if abs(a) <= w: S.add((CX + a, PONT - H + v, z))
    for p in S:                                                             # la coque : seulement la peau
        x, y, z = p; peau = any((x + a, y + b, z + c) not in S for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)))
        if peau or ((x + 1, y - 1, z) not in S or (x - 1, y - 1, z) not in S or (x, y - 1, z + 1) not in S or (x, y - 1, z - 1) not in S) and False:
            v = y - PONT + H; m.mettre(x, y, z, "stripped_dark_oak_log[axis=z]" if v in (H - 1, H - 6) else "oak_planks" if v == H - 2 else "spruce_planks" if hz(x // 1, y, z // 4) > .22 else "dark_oak_planks")
        else: m.creux(x, y, z)
    haut_de = {}
    for x, y, z in S: haut_de[x, z] = max(haut_de.get((x, z), -99), y)
    def plancher(y, z0, z1, mat, bord=0):
        for (x, q, z) in S:
            if q == y and z0 <= z <= z1: m.mettre(x, y, z, mat(x, z) if callable(mat) else mat) if (x, y, z) not in m.W or m.W[x, y, z] == "air" else None
    lame = lambda x, z: "spruce_planks" if (x - CX) % 3 else "oak_planks"
    plancher(PONT, CZ - DEMI, CZ + DEMI, lame); plancher(PONT - 9, CZ - DEMI, CZ + DEMI, "spruce_planks")
    zf = max(z for z in range(CZ - DEMI, CZ) if (z - CZ) / DEMI < -.62); za = min(z for z in range(CZ, CZ + DEMI) if (z - CZ) / DEMI > .52) - 1
    plancher(PONT + 5, CZ - DEMI, zf, lame); plancher(PONT + 6, za + 1, CZ + DEMI, lame)
    for (x, z), y in haut_de.items():                                      # garde-corps
        bord = any((x + a, z + b) not in haut_de for a, b in DIR.values())
        gradin = z == math.floor(zf) or z == za + 1
        if bord or gradin and abs(x - CX) not in (3, 4, 5): m.mettre(x, y + 1, z, "stripped_spruce_log[axis=z]" if bord and y == PONT and (z % 7) == 0 else "spruce_fence")
    for x in range(CX - 11, CX + 12):                                       # cloisons des châteaux
        for y in range(PONT + 1, PONT + 6):
            if (x, y, zf) in S and m.lire(x, y, zf) == "air": m.mettre(x, y, zf, "spruce_planks")
            if (x, y, za + 1) in S and m.lire(x, y, za + 1) == "air": m.mettre(x, y, za + 1, "oak_planks" if y % 5 else "stripped_spruce_log[axis=x]")
    def porte(x, z, f):
        for q in (1, 2): m.mettre(x, PONT + q, z, f"spruce_door[facing={f},half={'lower' if q == 1 else 'upper'},hinge=left,open=false,powered=false]")
    porte(CX, zf, "north"); porte(CX, za + 1, "south")
    for s in (-1, 1):
        for q in (2, 3): m.mettre(CX + 3 * s, PONT + q, za + 1, "glass_pane"); m.mettre(CX + 6 * s, PONT + q, za + 1, "glass_pane")
    for k in range(1, 7):                                                  # escaliers vers les châteaux, à bâbord et tribord
        for a in (3, 4, 5):
            for s in (-1,):
                x = CX + a * s
                if k < 6:
                    z = zf + 6 - k; m.mettre(x, PONT + k, z, "spruce_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]"); [m.mettre(x, PONT + q, z, "spruce_planks") for q in range(1, k)]
                z = za + 1 - 7 + k; m.mettre(x + 0, PONT + k, z, "spruce_stairs[facing=south,half=bottom,shape=straight,waterlogged=false]"); [m.mettre(x, PONT + q, z, "spruce_planks") for q in range(1, k)]
    for a in (3, 4, 5): m.creux(CX - a, PONT + 6, zf); m.creux(CX - a, PONT + 7, za + 1)
    # grande cale ouverte au milieu, avec le minerai et un escalier
    z0, z1 = CZ - 8, CZ + 8
    for x in range(CX - 4, CX + 5):
        for z in range(z0, z1 + 1): m.creux(x, PONT, z)
    for x in range(CX - 5, CX + 6):
        for z in range(z0 - 1, z1 + 2):
            if (abs(x - CX) == 5 or z in (z0 - 1, z1 + 1)) and not (z == z1 + 1 and abs(x - CX) <= 1): m.mettre(x, PONT + 1, z, "spruce_fence")
    for k in range(9):
        z = z1 - k; y = PONT - k
        for a in (-1, 0, 1): m.mettre(CX + a, y, z, "spruce_stairs[facing=south,half=bottom,shape=straight,waterlogged=false]"); m.mettre(CX + a, y - 1, z, "spruce_planks") if k < 8 else None
    sol = PONT - 9
    for cx, cz, mat in ((CX - 5, CZ - 14, "raw"), (CX + 5, CZ - 14, "gres"), (CX + 6, CZ + 3, "raw"), (CX - 6, CZ + 1, "gres")):
        for a in range(-4, 5):
            for b in range(-4, 5):
                for q in range(1, 5):
                    if math.hypot(a, b) + q * .9 < 4.6 + .8 * hz(a, b, q) and m.lire(cx + a, sol + q, cz + b) == "air" and (cx + a, sol + q, cz + b) in S: m.mettre(cx + a, sol + q, cz + b, ("tuff", "dripstone_block", "granite", "terracotta")[int(4 * hz(a, q, b))] if mat == "raw" else ("sandstone", "smooth_sandstone", "calcite")[int(3 * hz(a, q, b))])
    for z in range(CZ - 34, CZ + 38, 6):
        for a in (-5, 5):
            if (CX + a, PONT - 2, z) in S and m.lire(CX + a, PONT - 1, z) == "air": m.mettre(CX + a, PONT - 1, z, "lantern[hanging=true,waterlogged=false]")
    for z in range(CZ + 14, CZ + 32, 3):                                    # hamacs et caisses de l'équipage
        for s in (-1, 1): m.mettre(CX + 7 * s, sol + 1, z, "red_bed[facing=south,occupied=false,part=head]"); m.mettre(CX + 7 * s, sol + 1, z - 1, "red_bed[facing=south,occupied=false,part=foot]"); m.mettre(CX + 3 * s, sol + 1, z, "barrel[facing=up,open=false]") if z % 2 else None
    for z in range(CZ - 36, CZ + 40, 6):                                    # clarté invisible dans la cale
        for a in (-8, -1, 8):
            if (CX + a, sol + 3, z) in S and m.lire(CX + a, sol + 3, z) == "air": m.mettre(CX + a, sol + 3, z, "light[level=13,waterlogged=false]")
    # cabine du capitaine
    for x, z, b in ((-6, 40, "bookshelf"), (-5, 40, "bookshelf"), (5, 40, "bookshelf"), (6, 40, "lectern[facing=north,has_book=false,powered=false]"), (0, 34, "cartography_table"), (1, 34, "spruce_planks"), (-1, 34, "spruce_planks"), (-6, 32, "barrel[facing=up,open=false]"), (6, 30, "brewing_stand[has_bottle_0=false,has_bottle_1=false,has_bottle_2=false]")): m.mettre(CX + x, PONT + 1, CZ + z, b)
    m.mettre(CX, PONT + 1, CZ + 36, "spruce_stairs[facing=south,half=bottom,shape=straight,waterlogged=false]"); m.mettre(CX - 6, PONT + 1, CZ + 37, "black_bed[facing=south,occupied=false,part=head]"); m.mettre(CX - 6, PONT + 1, CZ + 36, "black_bed[facing=south,occupied=false,part=foot]")
    for a, z in ((-3, 30), (3, 30), (0, 38), (-4, 40), (4, 40)): m.mettre(CX + a, PONT + 5, CZ + z, "lantern[hanging=true,waterlogged=false]")
    for a in range(-3, 4, 3): m.mettre(CX + a, PONT + 3, CZ + DEMI, "glass_pane"); m.mettre(CX + a, PONT + 2, CZ + DEMI, "glass_pane")
    m.mettre(CX, PONT + 5, zf - 4, "lantern[hanging=true,waterlogged=false]"); m.mettre(CX - 1, PONT + 4, zf - 4, "air")
    # barre et fanaux sur le château arrière
    m.mettre(CX, PONT + 7, CZ + 30, "spruce_fence"); m.mettre(CX, PONT + 8, CZ + 30, "dark_oak_trapdoor[facing=north,half=bottom,open=true,powered=false,waterlogged=false]")
    for s in (-1, 0, 1): 
        for q in range(7, 10): m.mettre(CX + 5 * s, PONT + q, CZ + DEMI - 1, "stripped_spruce_log[axis=y]")
        m.mettre(CX + 5 * s, PONT + 10, CZ + DEMI - 1, "lantern[hanging=false,waterlogged=false]")
    # mâts et voiles
    for zm, ht, vo in ((CZ - 24, 40, ((15, 27, 11), (30, 37, 7))), (CZ + 12, 47, ((14, 28, 13), (31, 41, 9))), (CZ + 33, 34, ((17, 28, 8),))):
        for q in range(-9, ht + 1):
            for a, b in (((0, 0), (1, 0), (0, 1), (1, 1)) if q < 26 else ((0, 0),)): m.mettre(CX + a, PONT + q, zm + b, "stripped_spruce_log[axis=y]")
        for bas, h2, l in vo:
            for q, l2 in ((h2 + 1, l + 1), (bas - 1, l + 2)):
                for a in range(-l2, l2 + 1): m.mettre(CX + a, PONT + q, zm - 1, "stripped_dark_oak_log[axis=x]")
            for q in range(bas, h2 + 1):
                f = (q - bas) / (h2 - bas)
                for a in range(-l, l + 1):
                    creu = round(4.2 * math.sin(math.pi * min(1, .12 + .88 * (1 - f))) * (1 - .55 * (a / l) ** 2) * (l / 13)); motif = False
                    if l == 13:
                        i, j = h2 - 3 - q, a + 4; motif = 0 <= i < 8 and 0 <= j < 9 and SKULL[i][j] == "#"
                    b = "black_wool" if motif else "white_wool" if (q - bas) % 5 else "light_gray_wool"
                    m.mettre(CX + a, PONT + q, zm - 2 - creu, b)
                    if q in (bas, h2): [m.mettre(CX + a, PONT + q, zm - 2 - c, b) for c in range(creu)]
        for a in range(-2, 4):                                              # hune
            for b in range(-2, 4):
                q = 28 if ht > 45 else 29 if ht == 40 else 30
                d = max(abs(a - .5), abs(b - .5))
        for k in range(1, 9):
            for q in range(5): m.mettre(CX, PONT + ht - q, zm + k, "black_wool" if not (q == 2 and k in (3, 5)) else "white_wool") if k + abs(q - 2) * .5 < 8.5 else None
    # la foreuse de proue
    yd = PONT - 5; zd = CZ - DEMI - 1
    for k in range(0, 22):
        r = 6.2 * (1 - k / 22) ** .85 if k > 3 else 5.2
        for a in range(-7, 8):
            for b in range(-7, 8):
                d = math.hypot(a, b)
                if d <= r: an = (math.atan2(b, a) / math.tau * 3 + k * .16) % 1; m.mettre(CX + a, yd + b, zd - k + 4, "waxed_cut_copper" if an < .3 and k > 3 else "waxed_oxidized_cut_copper" if k <= 3 and d > r - 1.2 else "polished_andesite" if hz(a, b, k) > .3 else "smooth_stone")
    # roues à aubes
    for s in (-1, 1):
        xw = CX + s * (LARG + 3); zw, yw = CZ + 20, PONT - 6
        for e in range(0, 4):
            for a in range(-10, 11):
                for b in range(-10, 11):
                    d = math.hypot(a, b); an = (math.atan2(b, a) / math.tau * 12) % 1; x = xw + s * e
                    if e in (0, 3) and 8.4 <= d <= 9.5: m.mettre(x, yw + b, zw + a, "stripped_dark_oak_log[axis=x]" if an < .25 else "dark_oak_planks")
                    elif e in (0, 3) and 1.5 < d < 8.4 and an < 1.6 / max(d, 1.6): m.mettre(x, yw + b, zw + a, "spruce_planks")
                    elif e in (1, 2) and 6 < d < 9.8 and an < 1.2 / 6: m.mettre(x, yw + b, zw + a, "oak_planks")
                    elif d <= 1.5: m.mettre(x, yw + b, zw + a, "polished_andesite")
        for x in range(LARG - 2, LARG + 4): m.mettre(CX + s * x, yw, zw, "polished_andesite")
    # cheminées
    for s in (-1, 1):
        for q in range(1, 16):
            for a in range(-1, 2):
                for b in range(-1, 2):
                    if (a or b) or q == 15: m.mettre(CX + 7 * s + a, PONT + q, CZ + 19 + b, "campfire[facing=north,lit=true,signal_fire=true,waterlogged=false]" if not (a or b) else "waxed_cut_copper" if q in (4, 5, 12, 15) else "bricks")
        m.mettre(CX + 7 * s, PONT + 14, CZ + 19, "bricks")
    # grue de pont, bras au-dessus de la cale
    x, z = CX + 8, CZ - 3
    for q in range(1, 14): m.mettre(x, PONT + q, z, "stripped_spruce_log[axis=y]")
    for a in range(-10, 4): m.mettre(x + a, PONT + 14, z, "stripped_spruce_log[axis=x]")
    for a in (-1, -2): m.mettre(x + a, PONT + 14 + a, z, "spruce_fence")
    for q in range(4, 14): m.mettre(x - 8, PONT + q, z, "iron_chain[axis=y,waterlogged=false]")
    for a in range(-1, 2):
        for b in range(-1, 2): m.mettre(x - 8 + a, PONT + 2, z + b, "spruce_planks"); m.mettre(x - 8 + a, PONT + 3, z + b, "dripstone_block" if (a or b) and hz(a, b, 3) > .4 else "iron_chain[axis=y,waterlogged=false]" if not (a or b) else "calcite")
    # ancres
    for s in (-1, 1):
        x, z = CX + s * 10, CZ - 26
        for q in range(2, 26): m.mettre(x + s, PONT - q, z, "iron_chain[axis=y,waterlogged=false]")
        for q in range(26, 32): m.mettre(x + s, PONT - q, z, "polished_andesite")
        for b, q in ((-1, 31), (1, 31), (-2, 30), (2, 30), (-3, 29), (3, 29), (-1, 27), (1, 27)): m.mettre(x + s, PONT - q, z + b, "polished_andesite")
    for z in range(CZ - 26, CZ + 24, 10):
        for s in (-1, 1):
            w = max((abs(x - CX) for x, zz in haut_de if zz == z), default=0) - 1
            if w > 5 and m.vide(CX + s * w, PONT + 1, z): lampe(m, CX + s * w, PONT, z)
    m.reperes["bateau"] = (CX, PONT, CZ); m.coque = S
def ouvrir(m, z, s):
    """Une coupée dans le garde-corps, pour un pont."""
    w = max(abs(x - CX) for x, y, zz in m.coque if zz == z and y == PONT)
    for k in range(-2, 3):
        for a in range(w - 2, w + 2):
            for q in range(1, 5): m.creux(CX + s * a, PONT + q, z + k)
    return CX + s * (w - 1), PONT, z
