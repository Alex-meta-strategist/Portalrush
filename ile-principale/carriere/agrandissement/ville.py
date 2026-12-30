"""La ville minière (orange) : îlot neuf, place, maisons de pirates, taverne, forge, chevalement au-dessus d'un puits."""
from monde2 import *
R = 250; C = (-450, -228)
def etage(x, z):
    """Deux terrasses taillées au nord, comme dans la carrière."""
    i, j = math.floor((x - C[0] + 3) / 6), math.floor((z - C[1]) / 6)
    if j <= -4: return 8 if i >= 2 and j <= -4 and i <= 9 else 4
    return 4 if j <= -2 and not -2 <= i <= 1 or j == -3 else 0
def pave(x, y, z):
    """Dalles carrées de 6, joints taillés, comme les faces de la carrière ; terre battue par plaques."""
    i, a = (x - C[0] + 3) // 6, hz(x, y, z); j = (z - C[1]) // 6; t = bruit(x, z, 7, 31) + .2 * a
    if t > .87: return "packed_mud" if a < .6 else "coarse_dirt"
    if (x - C[0] + 3) % 6 == 0 or (z - C[1]) % 6 == 0: return "cut_sandstone"
    return "calcite" if hz(i, j, 77) > .8 else "smooth_sandstone" if hz(i, j, 78) > .35 else "sandstone"

BOIS = [("spruce", "stripped_oak_log", "oak_planks"), ("dark_oak", "stripped_spruce_log", "spruce_planks"), ("spruce", "stripped_spruce_log", "white_terracotta"), ("oak", "stripped_dark_oak_log", "smooth_sandstone")]
def maison(m, x, z, y, face, W=7, P=7, H=4, style=0, niv=1, enseigne=None, graine=1):
    """x, z : coin gauche de la façade ; la façade regarde « face ». Toit à deux pentes, pignon devant."""
    toit, pot, mur = BOIS[style]; r = Repere(m, x, y, z, face, graine); T = H * niv
    for u in range(-1, W + 1):
        for w in range(-1, P + 1):
            for v in range(1, T + W): r.met(u, v, w, "air")
            for v in range(-5, 1):
                X, Z = r.xz(u, w)
                if v == 0 and 0 <= u < W and 0 <= w < P: r.met(u, 0, w, "spruce_planks")
                elif m.vide(X, y + v, Z) and 0 <= u < W and 0 <= w < P: r.met(u, v, w, "cobblestone")
    r.murs(0, W - 1, 1, T, 0, P - 1, mur)
    for u in range(W):
        for w in (0, P - 1): r.met(u, 1, w, "sandstone" if mur != "smooth_sandstone" else "cobblestone")
    for w in range(P):
        for u in (0, W - 1): r.met(u, 1, w, "sandstone" if mur != "smooth_sandstone" else "cobblestone")
    for u in (0, W - 1):
        for w in (0, P - 1): r.boite(u, u, 1, T, w, w, pot + "[axis=y]")
    for n in range(1, niv + 1):
        for u in range(W):
            for w in (0, P - 1): r.met(u, n * H, w, pot + "[axis=@u]")
        for w in range(1, P - 1):
            for u in (0, W - 1): r.met(u, n * H, w, pot + "[axis=@w]")
        if n < niv: r.boite(1, W - 2, n * H, n * H, 1, P - 2, "spruce_planks")
    mil = W // 2
    for n in range(niv):                                                   # fenêtres
        v = n * H + 2
        for u in ({1, W - 2} if W >= 7 else {1}) | ({mil} if n else set()):
            if n or u != mil: r.met(u, v, 0, "glass_pane"); r.met(u, v, P - 1, "glass_pane")
        for w in range(2, P - 2, 2):
            for u in (0, W - 1): r.met(u, v, w, "glass_pane")
    r.met(mil, 1, 0, f"{toit}_door[facing=@b,half=lower,hinge=left,open=false,powered=false]"); r.met(mil, 2, 0, f"{toit}_door[facing=@b,half=upper,hinge=left,open=false,powered=false]"); r.met(mil, 3, 0, pot + "[axis=@u]")
    k = 0
    while k <= W // 2 + 1:                                                  # toit
        g, d = -1 + k, W - k
        if g > d: break
        for w in range(-1, P + 1):
            if g == d: r.met(g, T + k, w, f"{toit}_slab[type=bottom,waterlogged=false]" if k == 0 else f"{toit}_planks")
            else:
                r.met(g, T + k, w, f"{toit}_stairs[facing=@r,half=bottom,shape=straight,waterlogged=false]"); r.met(d, T + k, w, f"{toit}_stairs[facing=@l,half=bottom,shape=straight,waterlogged=false]")
            if g == d: r.met(g, T + k + 1, w, f"{toit}_slab[type=bottom,waterlogged=false]")
        for u in range(g + 1, d):
            for w in (0, P - 1): r.met(u, T + k, w, mur if k else pot + "[axis=@u]")
        k += 1
    r.met(mil, T + 2, 0, "glass_pane")
    r.boite(1, W - 2, T, T, 1, P - 2, "air"); r.met(mil, T + 1, P // 2, f"{toit}_planks"); r.boite(0, W - 1, T, T, P // 2, P // 2, pot + "[axis=@u]"); r.met(mil, T - 1, P // 2, "lantern[hanging=true,waterlogged=false]"); r.met(mil, T + 1, P // 2, "air")
    for s in (-1, 1): r.met(mil + s, 3, -1, "air")
    r.met(mil + 1, 2, -1, "wall_torch[facing=@f]")
    for v in range(1, T + W // 2 + 3): r.met(W - 2, v, P - 2, "bricks")       # cheminée
    r.met(W - 2, 1, P - 2, "furnace[facing=@f,lit=false]"); r.met(W - 2, T + W // 2 + 3, P - 2, "campfire[facing=north,lit=true,signal_fire=false,waterlogged=false]")
    c = r.r.choice(["red", "blue", "yellow", "green"])
    r.met(1, 1, P - 2, f"{c}_bed[facing=@b,occupied=false,part=head]"); r.met(1, 1, P - 3, f"{c}_bed[facing=@b,occupied=false,part=foot]")
    r.met(1, 1, 1, "barrel[facing=up,open=false]"); r.met(W - 2, 1, 1, "crafting_table")
    if niv > 1:                                                             # échelle vers l'étage
        for v in range(1, H + 1): r.met(1, v, 3, "ladder[facing=@r,waterlogged=false]")
        r.met(mil, H - 1, P // 2, "lantern[hanging=true,waterlogged=false]"); r.met(W - 2, H + 1, 2, "bookshelf"); r.met(W - 3, H + 1, P - 2, "barrel[facing=up,open=false]"); r.met(1, H + 1, P - 2, f"{c}_carpet")
    [m.pris.add(r.xz(u, w)) for u in range(-1, W + 1) for w in range(-1, P + 1)]; x_, z_ = r.xz(mil, -1); m.portes.append((x_, y, z_)); return r

def taverne(m, x, z, y, face):
    r = maison(m, x, z, y, face, W=11, P=10, H=5, style=1, niv=2, graine=5)
    r.boite(1, 9, 1, 1, 6, 8, "air"); r.boite(1, 9, 2, 4, 6, 8, "air")
    for u in range(2, 9): r.met(u, 1, 6, "spruce_slab[type=top,waterlogged=false]" if u % 3 else "barrel[facing=@f,open=false]")
    for u in range(1, 10): r.met(u, 1, 8, ("barrel[facing=@f,open=false]", "bookshelf", "barrel[facing=@f,open=false]")[u % 3]); r.met(u, 2, 8, "barrel[facing=@f,open=false]" if u % 2 else "air")
    for u in (2, 8):
        r.met(u, 1, 3, "spruce_fence"); r.met(u, 2, 3, "spruce_pressure_plate[powered=false]"); r.met(u - 1, 1, 3, "spruce_stairs[facing=@l,half=bottom,shape=straight,waterlogged=false]"); r.met(u + 1, 1, 3, "spruce_stairs[facing=@r,half=bottom,shape=straight,waterlogged=false]")
        r.met(u, 4, 3, "lantern[hanging=true,waterlogged=false]")
    for v in range(1, 6): r.met(9, v, 5, "ladder[facing=@l,waterlogged=false]"); r.met(1, v, 4, "air")
    r.met(1, 5, 4, "spruce_planks"); r.met(9, 1, 6, "air")
    for u in (2, 5, 8): r.met(u, 6, 7, "white_bed[facing=@b,occupied=false,part=head]"); r.met(u, 6, 6, "white_bed[facing=@b,occupied=false,part=foot]")
    r.met(1, 6, 8, "air"); r.met(1, 6, 7, "air")
    for q in range(3):                                                     # enseigne : tonneau suspendu
        r.met(8, 4, -1 - q, "stripped_spruce_log[axis=@w]")
    r.met(8, 3, -3, "iron_chain[axis=y,waterlogged=false]"); r.met(8, 2, -3, "barrel[facing=up,open=false]")
    for u in (1, 9): r.met(u, 1, -2, "barrel[facing=up,open=false]")

def forge(m, x, z, y, face):
    r = Repere(m, x, y, z, face, 3); [m.pris.add(r.xz(u, w)) for u in range(-1, 10) for w in range(-1, 8)]
    for u in range(-1, 10):
        for w in range(-1, 8):
            for v in range(1, 12): r.met(u, v, w, "air")
            r.met(u, 0, w, r.r.choice(["stone_bricks", "andesite", "polished_andesite", "cobblestone"]))
    for u in (0, 8):
        for w in (0, 6): r.boite(u, u, 1, 5, w, w, "stripped_dark_oak_log[axis=y]")
    r.boite(0, 8, 1, 5, 6, 6, "bricks"); r.boite(0, 0, 1, 2, 1, 5, "stone_brick_wall")
    for k in range(5):
        for w in range(-1, 8):
            a = "dark_oak_stairs[facing=@r,half=bottom,shape=straight,waterlogged=false]"; b = a.replace("@r", "@l")
            if k < 4: r.met(-1 + k + (1 if k == 9 else 0), 5 + k, w, a); r.met(9 - k, 5 + k, w, b)
            else: r.boite(3, 5, 8, 8, w, w, "dark_oak_planks")
    for u in range(3, 6):
        for w in (4, 5): r.met(u, 1, w, "blast_furnace[facing=@f,lit=true]" if w == 4 and u != 4 else "bricks")
    r.met(4, 1, 4, "campfire[facing=north,lit=true,signal_fire=false,waterlogged=false]"); r.boite(3, 5, 2, 2, 5, 5, "bricks"); r.boite(4, 4, 3, 11, 5, 5, "bricks"); r.met(4, 12, 5, "campfire[facing=north,lit=true,signal_fire=true,waterlogged=false]")
    r.met(2, 1, 2, "anvil[facing=@r]"); r.met(6, 1, 2, "grindstone[face=floor,facing=@f]"); r.met(7, 1, 4, "smithing_table"); r.met(1, 1, 5, "water_cauldron[level=3]")
    r.met(4, 4, 2, "lantern[hanging=true,waterlogged=false]"); r.met(4, 5, 2, "iron_chain[axis=y,waterlogged=false]"); r.met(4, 6, 2, "iron_chain[axis=y,waterlogged=false]"); r.met(4, 7, 2, "iron_chain[axis=y,waterlogged=false]")

def etal(m, x, z, y, face, c):
    r = Repere(m, x, y, z, face, 4); [m.pris.add(r.xz(u, w)) for u in range(-1, 6) for w in range(-1, 5)]
    for u in range(5):
        for w in range(4):
            for v in range(1, 6): r.met(u, v, w, "air")
    for u in (0, 4):
        for w in (0, 3): r.boite(u, u, 1, 3, w, w, "spruce_fence")
    for u in range(5):
        for w in range(-1, 4): r.met(u, 4 if w > 0 else 3 if w < 0 else 4, w, (c if u % 2 == 0 else "white") + "_wool")
    for u in range(1, 4): r.met(u, 1, 0, "barrel[facing=up,open=false]" if u != 2 else "spruce_planks"); r.met(u, 2, 0, ("potted_cactus", "red_candle[candles=3,lit=true,waterlogged=false]", "potted_dead_bush")[u - 1])
    r.met(2, 3, 2, "lantern[hanging=true,waterlogged=false]"); r.met(1, 1, 3, "hay_block[axis=y]"); r.met(3, 1, 3, "barrel[facing=up,open=false]")

def chevalement(m, x, z, y):
    """La tour du puits : quatre jambes, deux roues, une cage ; le puits mène à une galerie qui sort au flanc de l'îlot."""
    for q in range(1, 23):
        e = 5 - round(q * 3.2 / 22)
        for a in (-1, 1):
            for b in (-1, 1): m.mettre(x + a * e, y + q, z + b * e, "stripped_spruce_log[axis=y]")
        if q % 6 == 0:
            for t in range(-e + 1, e):
                for s in (-1, 1): m.mettre(x + t, y + q, z + s * e, "stripped_oak_log[axis=x]"); m.mettre(x + s * e, y + q, z + t, "stripped_oak_log[axis=z]")
        elif q % 6 in (2, 3, 4) and q < 20:
            t = (q % 6 - 3) * max(1, e // 2)
            for s in (-1, 1): m.mettre(x + t, y + q, z + s * e, "spruce_fence"); m.mettre(x + s * e, y + q, z - t, "spruce_fence")
    for a in range(-3, 4):
        for b in range(-3, 4): m.mettre(x + a, y + 23, z + b, "spruce_planks" if max(abs(a), abs(b)) < 3 else "spruce_slab[type=top,waterlogged=false]")
    for s in (-1, 1):
        for a in range(-4, 5):
            for b in range(-4, 5):
                d = math.hypot(a, b)
                if 3.4 <= d <= 4.4: m.mettre(x + a, y + 28 + b, z + s, "dark_oak_planks")
                elif d < 1: m.mettre(x + a, y + 28 + b, z + s, "iron_block" if False else "polished_andesite")
                elif d < 3.4 and (a == 0 or b == 0): m.mettre(x + a, y + 28 + b, z + s, "spruce_fence")
    for q in range(24, 29): m.mettre(x, y + q, z, "stripped_spruce_log[axis=y]")
    for q in range(5, 23): m.mettre(x, y + q, z, "iron_chain[axis=y,waterlogged=false]")
    bas = y - 17
    for q in range(bas, y + 5):                                            # puits 3 x 3, échelle au nord
        for a in range(-2, 3):
            for b in range(-2, 3):
                if max(abs(a), abs(b)) == 2:
                    if q <= y: m.mettre(x + a, q, z + b, "cobblestone" if hz(a, q, b) < .5 else "stone_bricks")
                elif q > bas: m.creux(x + a, q, z + b)
                else: m.mettre(x + a, q, z + b, "spruce_planks")
        if bas < q <= y: m.mettre(x, q, z - 1, "ladder[facing=south,waterlogged=false]")
        if q % 5 == 0 and bas < q < y: m.mettre(x + 1, q, z + 1, "lantern[hanging=true,waterlogged=false]"); m.mettre(x + 1, q + 1, z + 1, "iron_chain[axis=y,waterlogged=false]")
    for a in range(-2, 3):
        for b in range(-2, 3):
            if max(abs(a), abs(b)) == 2 and not (a == 0 and b == -2): m.mettre(x + a, y + 1, z + b, "spruce_fence")
    for a in (-1, 0, 1): m.mettre(x + a, y + 1, z - 2, "air" if a == 0 else "spruce_fence")
    for a in (-1, 1): m.mettre(x + a, y + 5, z, "spruce_planks")
    m.mettre(x, y + 4, z, "lantern[hanging=true,waterlogged=false]"); m.reperes["puits"] = (x, y, z)
    galerie(m, (x, bas + 1, z + 2), (0, 1), 60, sortie=True); m.reperes["fond du puits"] = (x, bas + 1, z)

def galerie(m, p, d, n, sortie=False, abandon=False):
    """Galerie 3 x 3 boisée, avec rails ; s'arrête en sortant de la roche sur un petit balcon."""
    x, y, z = p; dx, dz = d; px, pz = -dz, dx; ax = "x" if px else "z"; vide = 0
    for q in range(n):
        X, Z = x + dx * q, z + dz * q; roc = plein(m.lire(X, y + 1, Z)) or plein(m.lire(X, y + 4, Z)) or plein(m.lire(X + px * 2, y + 1, Z + pz * 2))
        vide = 0 if roc else vide + 1
        for k in range(-1, 2):
            A, B = X + px * k, Z + pz * k
            for h in range(3): m.creux(A, y + h, B)
            if vide < 4 and (not vide or m.vide(A, y - 1, B)): m.mettre(A, y - 1, B, "coarse_dirt" if not vide and hz(A, B) > .8 else "packed_mud" if not vide and hz(A, B) > .5 else "spruce_planks")
        if vide == 0:
            for k in (-2, 2):
                for h in range(-1, 4):
                    if m.vide(X + px * k, y + h, Z + pz * k): m.mettre(X + px * k, y + h, Z + pz * k, "cobblestone" if hz(X, h, Z, k) > .4 else "andesite")
            for k in range(-1, 2):
                if m.vide(X + px * k, y + 3, Z + pz * k): m.mettre(X + px * k, y + 3, Z + pz * k, "cobblestone")
            if q % 4 == 1:
                for k in (-1, 1): m.mettre(X + px * k, y, Z + pz * k, "spruce_fence"); m.mettre(X + px * k, y + 1, Z + pz * k, "spruce_fence")
                for k in (-1, 0, 1): m.mettre(X + px * k, y + 2, Z + pz * k, f"stripped_spruce_log[axis={ax}]")
            if q % 4 == 3: m.mettre(X, y + 2, Z, "lantern[hanging=true,waterlogged=false]")
            if abandon and q % 4 == 2 and hz(X, Z, 6) > .3: m.mettre(X + px * (1 if q % 8 == 2 else -1), y + 2, Z + pz * (1 if q % 8 == 2 else -1), "cobweb")
            if not abandon or hz(X, Z, 8) > .35: m.mettre(X, y, Z, "rail[shape=%s,waterlogged=false]" % ("east_west" if dx else "north_south"))
        elif vide < 4:
            for k in (-2, 2): m.mettre(X + px * k, y - 1, Z + pz * k, "stripped_spruce_log[axis=%s]" % ("x" if dx else "z")); m.mettre(X + px * k, y, Z + pz * k, "spruce_fence")
            if vide == 3:
                for k in range(-1, 2): m.mettre(X + px * k, y, Z + pz * k, "spruce_fence")
        else: break
    return q

def batir(m):
    m.portes = getattr(m, "portes", []); m.pris = set(); rues = set()
    sol = ile(m, *C, 41, 37, R, 34, 3, etage, pave); m.sol_ville = sol; cx, cz = C
    # rues : du pont sud à la place, puis montée vers la terrasse
    def rue(a, b, l=2):
        for x, z, *_ in marcher([a, b], .5):
            for i in range(-l, l + 1):
                for j in range(-l, l + 1):
                    p = (round(x) + i, round(z) + j)
                    if p in sol and i * i + j * j <= l * l + 1: rues.add(p); m.mettre(p[0], sol[p], p[1], ("gravel", "packed_mud", "rooted_dirt", "coarse_dirt", "packed_mud")[int(5 * hz(*p))])
    rue((cx, cz + 40), (cx, cz - 6)); rue((cx - 36, cz + 8), (cx + 34, cz + 8)); rue((cx - 26, cz - 21), (cx + 12, cz - 21)); 
    for a in range(-8, 9):                                                  # place ronde
        for b in range(-8, 9):
            d = math.hypot(a, b); p = (cx + a, cz + 8 + b)
            if d <= 8.4 and p in sol: rues.add(p); m.mettre(p[0], sol[p], p[1], "polished_andesite" if 7.2 < d or d < 2 else "stone_bricks" if hz(a, b) < .6 else "andesite")
    for s in range(4):                                                      # escalier vers la terrasse, large de 5
        for a in range(-2, 3):
            z = cz - 9 - s; y = R + 1 + s
            for q in range(R + 1, y): m.mettre(cx + a, q, z - 0, "sandstone")
            for q in range(y, y + 4): m.creux(cx + a, q, z)
            m.mettre(cx + a, y, z, "smooth_sandstone_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]")
    for s in range(4):                                                      # et vers la terrasse haute
        for b in range(-1, 2):
            x, z = cx + 5 + s, cz - 27 + b; y = R + 5 + s
            for q in range(R + 5, y): m.mettre(x, q, z, "sandstone")
            for q in range(y, y + 4): m.creux(x, q, z)
            m.mettre(x, y, z, "smooth_sandstone_stairs[facing=east,half=bottom,shape=straight,waterlogged=false]")
    # au centre de la place : un wagonnet monument
    for a in range(-1, 2):
        for b in range(-1, 2): m.mettre(cx + a, R + 1, cz + 8 + b, "polished_andesite")
    m.mettre(cx, R + 2, cz + 8, "chiseled_sandstone"); m.mettre(cx, R + 3, cz + 8, "anvil[facing=east]"); m.mettre(cx, R + 4, cz + 8, "lantern[hanging=false,waterlogged=false]")
    # maisons
    taverne(m, cx + 12, cz + 26, R, "W")
    maison(m, cx - 11, cz + 14, R, "E", 7, 8, 4, 0, 2, graine=2)
    maison(m, cx - 11, cz + 24, R, "E", 7, 8, 4, 2, 1, graine=3); maison(m, cx - 26, cz + 5, R, "S", 7, 8, 4, 3, 2, graine=4)
    maison(m, cx - 14, cz - 24, R + 4, "S", 7, 7, 4, 0, 1, graine=8); maison(m, cx - 26, cz - 24, R + 4, "S", 8 - 1, 7, 4, 3, 2, graine=9)
    forge(m, cx + 13, cz + 4, R, "S"); maison(m, cx + 25, cz + 4, R, "S", 7, 7, 4, 1, 1, graine=11)
    etal(m, cx + 3, cz - 3, R, "S", "yellow"); etal(m, cx - 8, cz - 3, R, "S", "red")
    chevalement(m, cx + 20, cz - 21 - 3 + 1, R + 4 if etage(cx + 20, cz - 23) == 4 else R + 8)
    for a in range(-7, 8):
        for b in range(-7, 8): m.pris.add((cx + 20 + a, cz - 23 + b))
    for x0, z0, f in ((cx - 2, cz - 13, 1), (cx + 4, cz - 28, 1)): [m.pris.add((x0 + a, z0 + b)) for a in range(6) for b in range(6)]
    # d'autres maisons, là où il reste de la place au bord d'une rue
    rnd = random.Random(21); faits = 0; cand = [(x, z, f) for x, z in sorted(sol) for f in "NSEW"]; rnd.shuffle(cand)
    for x, z, f in cand:
        if faits == 6: break
        W, P = rnd.choice(((7, 7), (7, 6), (5, 7), (7, 8))); y = sol[x, z]; r = Repere(m, x, y, z, f, 1); T = [r.xz(u, w) for u in range(-1, W + 1) for w in range(-1, P + 1)]
        if any(q in m.pris or q in rues or sol.get(q) != y for q in T): continue
        if not any(r.xz(W // 2, -k) in rues for k in (2, 3)) or any(sol.get(r.xz(W // 2 + a, -k)) != y for k in (1, 2, 3) for a in (-1, 0, 1)): continue
        maison(m, x, z, y, f, W, P, 4, faits % 4, 1 if W == 5 or P == 6 else 1 + faits % 2, graine=30 + faits); faits += 1
    print("maisons ajoutées", faits)
    for x in range(cx - 33, cx + 32):                                       # une voie traverse la ville, avec des wagonnets chargés
        p = (x, cz + 8 + 0); q = (x, cz + 10)
        if abs(x - cx) > 9 and q in sol and q not in m.pris and sol[q] == R and m.vide(q[0], R + 1, q[1]): m.mettre(q[0], R + 1, q[1], "rail[shape=east_west,waterlogged=false]")
    n = 0
    for x, z in rnd.sample(sorted(sol), len(sol)):                          # tas de caisses, de pierre et de foin
        T = [(x + a, z + b) for a in range(-2, 3) for b in range(-2, 3)]
        if n == 16 or any(q in m.pris or q in rues or sol.get(q) != sol[x, z] or not m.vide(q[0], sol[x, z] + 1, q[1]) for q in T): continue
        n += 1; y = sol[x, z]; k = n % 4; [m.pris.add(q) for q in T]
        for a, b, v in ((0, 0, 1), (1, 0, 1), (0, 1, 1), (-1, 0, 1), (0, 0, 2), (1, 1, 1)) if k != 1 else ((a, b, v) for a in (-1, 0, 1) for b in (-1, 0, 1) for v in (1, 2) if v == 1 or not (a and b)):
            m.mettre(x + a, y + v, z + b, ("barrel[facing=up,open=false]" if hz(x, a, b, v) > .5 else "stripped_spruce_log[axis=x]", "calcite" if hz(x, a, b, v) > .5 else "sandstone", "hay_block[axis=y]", "dripstone_block" if hz(x, a, b) > .5 else "granite")[k])
    # bord : garde-corps par morceaux, lampes, termitières
    for (x, z), h in sol.items():
        if any((x + a, z + b) not in sol for a, b in DIR.values()) and m.vide(x, h + 1, z) and bruit(x, z, 7, 4) > .42 and abs(x - cx) > 4: m.mettre(x, h + 1, z, "spruce_fence")
    for x, z in ((-7, 38 - 6), (4, 30), (-4, 21), (4, 18), (-34, 5), (-20, 11), (22, 11), (32, 11), (-4, -5), (4, -8), (-20, -18), (2, -18), (-6, -17), (10, -18)):
        p = (cx + x, cz + z)
        if p in sol and p not in m.pris and m.vide(p[0], sol[p] + 1, p[1]) and m.vide(p[0], sol[p] + 2, p[1]): lampe(m, p[0], sol[p], p[1])
    for x, z, h in ((-33, -7, 9), (-29, -12, 5), (34, -6, 8), (30, 22, 7)):
        p = (cx + x, cz + z)
        if p in sol and p not in m.pris: butte(m, p[0], p[1], sol[p], h, 3.4)
