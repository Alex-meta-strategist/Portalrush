"""L'arbre géant et la mine abandonnée (jaune)."""
from monde2 import *
from ville import galerie
C = (-462, -8); R = 252
def ecorce(x, y, z):
    a = hz(x, y, z); return "jungle_wood[axis=y]" if a < .66 else "oak_wood[axis=y]" if a < .78 else "stripped_jungle_wood[axis=y]" if a < .94 else "moss_block"
def herbe(x, y, z):
    a = bruit(x, z, 5, 7) + .3 * hz(x, z); return "moss_block" if a > .85 else "grass_block[snowy=false]" if a > .5 else "podzol[snowy=false]" if a > .38 else "coarse_dirt"
def feuille(x, y, z, d):
    a = hz(x, y, z, 2); return ("oak_leaves" if a < .7 else "azalea_leaves" if a < .93 else "flowering_azalea_leaves") + "[distance=1,persistent=true,waterlogged=false]"
def batir(m):
    cx, cz = C; sol = ile(m, cx, cz, 26, 25, R, 40, 11, lambda x, z: round(2.4 * max(0, 1 - math.hypot(x - cx, z - cz) / 17)), herbe); m.sol_arbre = sol; rnd = random.Random(8)
    axe = lambda q: (cx + 3.2 * math.sin(q / 26), cz + 2.6 * math.sin(q / 19 + 1) - 2.2); ray = lambda q: 5.2 + 5.2 * math.exp(-q / 7) - q * .035
    haut = 40
    for q in range(-1, haut + 1):
        ax, az = axe(q); r = ray(q)
        for x in range(cx - 18, cx + 19):
            for z in range(cz - 18, cz + 19):
                a = math.atan2(z - az, x - ax); d = math.hypot(x - ax, z - az); k = r * (1 + .16 * math.sin(5 * a + q * .05) * math.exp(-q / 14) + .05 * math.sin(9 * a))
                if d <= k: m.mettre(x, R + q, z, ecorce(x, R + q, z))
    for i in range(9):                                                    # racines, qui passent par-dessus le bord
        a = i * math.tau / 9 + .25; p = (cx + 7 * math.cos(a), R + 3, cz + 7 * math.sin(a)); r = 2.5
        for k in range(1, 9):
            a += rnd.uniform(-.22, .22); d = 7 + 3.4 * k; y = R + 1.3 - (0 if d < 21 else (d - 21) * 1.9); n = (cx + d * math.cos(a), y, cz + d * math.sin(a))
            if abs(((a - math.atan2(-14, 20) + math.pi) % math.tau) - math.pi) < .28 and k > 2: break       # on laisse l'arrivée du pont libre
            tube(m, p, n, r, max(.7, r - .27), ecorce); p = n; r = max(.7, r - .27)
    bouts = []
    for i in range(10):                                                   # branches
        q = 24 + i * 1.7; a = i * 2.4 + .5; ax, az = axe(q); p = (ax, R + q, az); L = rnd.uniform(13, 19); r = 2.3
        for k in range(3):
            n = (p[0] + L / 3 * math.cos(a), min(p[1] + 3.2 - k * .5, 300), p[2] + L / 3 * math.sin(a)); tube(m, p, n, r, r - .5, ecorce); p = n; r -= .5; a += rnd.uniform(-.35, .35)
            if k: bouts.append(p)
    ax, az = axe(haut); bouts += [(ax, R + haut + 4, az), (ax + 6, R + haut + 1, az + 5), (ax - 6, R + haut + 1, az - 4)]
    for i, p in enumerate(bouts):
        r = rnd.uniform(6.2, 8.4); boule(m, p[0], min(p[1] + 1.5, 309), p[2], r, lambda x, y, z, d: feuille(x, y, z, d) if d > .52 else "air", .68, graine=i)
        for _ in range(3):                                                # lianes
            x, z = int(p[0] + rnd.uniform(-r, r) * .7), int(p[2] + rnd.uniform(-r, r) * .7); y = int(p[1])
            while y > R + 12 and not m.vide(x, y, z): y -= 1
            if "leaves" in m.lire(x, y + 1, z):
                n = rnd.randint(3, 9); m.mettre(x, y + 1, z, "moss_block")
                for k in range(n):
                    if m.vide(x, y - k, z): m.mettre(x, y - k, z, "cave_vines_plant[berries=%s]" % ("true" if hz(x, k, z) > .6 else "false") if k < n - 1 else "cave_vines[age=25,berries=true]")
                    else: break
    # tronc creux, escalier tournant du fond de la mine à la plate-forme
    fond, top = R - 15, R + 26
    for y in range(fond, top + 5):
        ax, az = axe(max(0, y - R)) if y >= R else axe(0)
        for x in range(cx - 12, cx + 13):
            for z in range(cz - 12, cz + 13):
                d = math.hypot(x - cx, z - cz + 1)
                if d <= 4.2: m.creux(x, y, z) if d > 1.5 else m.mettre(x, y, z, "stripped_spruce_log[axis=y]")
                elif d <= 5.6 and (y < R or m.vide(x, y, z)) and y < R + 27: m.mettre(x, y, z, ecorce(x, y, z))
    for x in range(cx - 4, cx + 5):
        for z in range(cz - 5, cz + 4):
            if math.hypot(x - cx, z - cz + 1) <= 4.2 and (x, z) != (cx, cz - 1): m.mettre(x, fond - 1, z, "packed_mud")
    TOUR = 9
    for x in range(cx - 4, cx + 5):
        for z in range(cz - 5, cz + 4):
            d = math.hypot(x - cx, z - cz + 1)
            if not 1.5 < d <= 4.2: continue
            t = (math.atan2(z - cz + 1, x - cx) / math.tau) % 1
            for n in range(-1, 7):
                v = math.floor(2 * (fond - 1 + (n + t) * TOUR)) / 2       # dessus, en demi-blocs
                if fond - 1 < v <= top + .5:
                    y = math.floor(v); m.mettre(x, y if v == y else y + 1, z, "spruce_slab[type=%s,waterlogged=false]" % ("top" if v == y else "bottom"))
    for y in range(fond + 3, top + 2, 4): m.mettre(cx + (3 if y % 8 < 4 else -3), y, cz + 2 if False else cz - 1, "air") if False else None
    for y in range(fond + 1, top + 4, 3): [m.mettre(cx + a, y, cz - 1 + b, "ochre_froglight[axis=y]") for a, b in (((1, 0), (-1, 0)) if y % 2 else ((0, 1), (0, -1)))]
    return sol, fond, top
def plateforme(m, top):
    cx, cz = C; y = top
    for x in range(cx - 13, cx + 14):
        for z in range(cz - 14, cz + 13):
            d = math.hypot(x - cx, z - cz + 1)
            if 4.2 < d <= 11.4:
                for q in range(1, 5): m.creux(x, y + q, z)
                m.mettre(x, y, z, "spruce_planks" if (x + z) % 4 else "oak_planks")
                if d > 10.5: m.mettre(x, y + 1, z, "spruce_fence")
            t = (math.atan2(z - cz + 1, x - cx) / math.tau) % 1
            if 4.2 < d <= 5.2 and not .6 < t < .74: m.mettre(x, y + 1, z, 'spruce_fence')
    for a in range(8):
        t = a * math.tau / 8; x, z = round(cx + 9.6 * math.cos(t)), round(cz - 1 + 9.6 * math.sin(t)); lampe(m, x, y, z)
        tube(m, (cx + 4 * math.cos(t), y - 6, cz - 1 + 4 * math.sin(t)), (cx + 9 * math.cos(t), y - 1, cz - 1 + 9 * math.sin(t)), .6, .6, "stripped_spruce_log[axis=y]")
    for q in range(0, 9):                                                  # le tronc continue au-dessus : quatre piliers
        for a, b in ((-4, -5), (4, -5), (-4, 3), (4, 3)): m.mettre(cx + a, y + q, cz + b, ecorce(cx + a, y + q, cz + b)) if q else None
    m.reperes["plate-forme de l'arbre"] = (cx + 7, y, cz - 1)
def entree(m, sol, fond):
    """La porte au pied du tronc, vers l'arrivée du pont, puis les galeries du fond."""
    cx, cz = C; y = None
    for q in range(5, 17):
        for k in range(-1, 2):
            x, z = cx + q, cz - 1 + k; h = R + 2 if q < 9 else sol.get((x, z), R)
            for v in range(1, 5 if q < 12 else 4): m.creux(x, h + v, z)
            if q < 12: m.mettre(x, h, z, "coarse_dirt" if q > 5 else "spruce_planks")
    for k in range(-1, 2):                                                  # allée en demi-marches jusqu'au plat
        prec = R + 2
        for q in range(9, 21):
            x, z = cx + q, cz - 1 + k; h = min(prec, max(sol.get((x, z), prec), R)) if q > 11 else R + 2
            for v in range(1, 4): m.creux(x, h + v, z)
            m.mettre(x, h, z, "coarse_dirt" if hz(x, z) > .4 else "packed_mud")
            if h < prec: m.mettre(x, h + 1, z, "spruce_slab[type=bottom,waterlogged=false]")
            prec = h
    for k in (-2, 2):
        for v in range(1, 5): m.mettre(cx + 11, R + 2 + v if True else 0, cz - 1 + k, "stripped_spruce_log[axis=y]")
    for k in range(-2, 3): m.mettre(cx + 11, R + 7, cz - 1 + k, "stripped_spruce_log[axis=z]")
    m.mettre(cx + 11, R + 6, cz - 1, "lantern[hanging=true,waterlogged=false]"); m.mettre(cx + 10, R + 5, cz - 2, "cobweb")
    for a, b in ((-1, 0), (0, 1)):                                          # galeries abandonnées
        galerie(m, (cx + 5 * a, fond, cz - 1 + 5 * b), (a, b), 50, abandon=True)
    for a in range(-8, 9):                                                  # salle du fond, racines pendantes
        for b in range(-8, 9):
            d = math.hypot(a, b)
            if 4.2 < d <= 8:
                x, z = cx + a, cz - 1 + b
                if not plein(m.lire(x, fond - 2, z)): continue
                m.mettre(x, fond - 1, z, "packed_mud" if hz(a, b) > .4 else "coarse_dirt")
                for v in range(0, 4): m.creux(x, fond + v, z) if not (d <= 5.4 and v < 9 and (round(math.atan2(b, a) / math.tau * 8) % 2)) else None
                if hz(a, b, 5) > .9: m.mettre(x, fond + 3, z, "hanging_roots[waterlogged=false]")
                elif hz(a, b, 6) > .95: m.mettre(x, fond + 3, z, "cobweb")
    for a, b in ((6, 0), (-6, -3), (0, 6), (3, -6), (-5, 4)): m.mettre(cx + a, fond + 3, cz - 1 + b, "lantern[hanging=true,waterlogged=false]") if m.vide(cx + a, fond + 3, cz - 1 + b) else None
    for q in range(4, 46, 5):                                               # clarté invisible : le feuillage cache le ciel
        for i in range(10):
            a = (i + q % 2 / 2) * math.tau / 10
            for r in ((9, 17) if q < 8 else (9.5,)) if q < 26 else (8, 15):
                p = (round(cx + r * math.cos(a)), R + q, round(cz - 1 + r * math.sin(a)))
                if m.lire(*p) == "air": m.mettre(*p, "light[level=15,waterlogged=false]")
    for a, b in ((6, 3), (-6, 2), (2, -6), (-2, 7)):
        if m.lire(cx + a, fond + 2, cz - 1 + b) == "air": m.mettre(cx + a, fond + 2, cz - 1 + b, "light[level=14,waterlogged=false]")
    m.reperes["salle du fond"] = (cx + 6, fond - 1, cz + 2)
def vieillir(m, vu):
    """Les deux îlots voisins deviennent la mine abandonnée : mousse, éboulis, entrée condamnée, wagonnet renversé."""
    pas = {(x, z) for x, y, z in vu}
    for x0, x1, z0, z1 in ((-441, -411, -58, -26), (-406, -386, -48, -27)):
        for x in range(x0, x1):
            for z in range(z0, z1):
                y = m.dessus(x, z, 280)
                if y < 200: continue
                b = base(m.lire(x, y, z)); a = bruit(x, z, 6, 12) + .35 * hz(x, z, 3)
                if b in ("smooth_sandstone", "cut_sandstone", "sandstone", "calcite", "polished_diorite", "packed_mud", "coarse_dirt"):
                    if a > .82: m.mettre(x, y, z, "moss_block" if hz(x, z, 4) < .6 else "grass_block[snowy=false]")
                    elif a > .7: m.mettre(x, y, z, "coarse_dirt")
                    if a > .82 and hz(x, z, 7) > .55: m.mettre(x, y + 1, z, ("short_grass", "fern", "moss_carpet", "short_dry_grass")[int(4 * hz(x, z, 8))])
                for q in range(y, y - 12, -1):                             # lierre sur les parois taillées
                    if hz(x, z, 21) > .86 and plein(m.lire(x, q, z)):
                        for f, (dx, dz) in DIR.items():
                            if m.vide(x + dx, q, z + dz) and base(m.lire(x, q, z)) in ("smooth_sandstone", "cut_sandstone", "calcite", "polished_diorite"): m.mettre(x + dx, q, z + dz, "glow_lichen[%s]" % ",".join(f"{k}={'true' if DIR.get(k) == (-dx, -dz) else 'false'}" for k in ("down", "east", "north", "south", "up", "west")) + "")
    y = 258                                                                 # l'entrée condamnée de l'îlot sud, face à l'est
    for q in range(8):
        x = -427 - q
        for k in range(-1, 2):
            for v in range(4): m.creux(x, y + v, -33 + k) if v < 3 else None
            m.mettre(x, y - 1, -33 + k, "coarse_dirt" if hz(x, k) > .5 else "packed_mud")
        if q % 3 == 0:
            for k in (-1, 1): m.mettre(x, y, -33 + k, "spruce_fence"); m.mettre(x, y + 1, -33 + k, "spruce_fence")
            for k in (-1, 0, 1): m.mettre(x, y + 2, -33 + k, "stripped_spruce_log[axis=z]")
        elif q % 3 == 1: m.mettre(x, y + 2, -33 + (1 if q == 1 else -1), "cobweb")
        else: m.mettre(x, y + 2, -33, "lantern[hanging=true,waterlogged=false]")
        if q < 5: m.mettre(x, y, -33, "rail[shape=east_west,waterlogged=false]")
        else:
            for k in range(-1, 2):
                for v in range(3 if q > 5 else 1 + (k == 0)): m.mettre(x, y + v, -33 + k, ("cobblestone", "andesite", "sandstone", "packed_mud")[int(4 * hz(q, k, v))] if v == 0 or q > 5 else "cobblestone")
