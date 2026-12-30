"""Le Saut du Fou : une ligne sinueuse d'étapes au-dessus du vide, avec contrôle de chaque saut."""
import math
# portée (de centre à centre des pieds) selon la différence de hauteur, calculée avec la physique du jeu
SANS = {1: 3.8, 0: 4.9, -1: 5.6, -2: 5.9, -3: 6.6, -4: 6.9, -5: 7.3}
AVEC = {2: 4.9, 1: 5.9, 0: 6.3, -1: 6.9, -2: 7.3, -3: 7.9, -4: 8.2, -5: 8.5}
# (type, différence de hauteur, vide à franchir). « corde » : on y marche, sans sauter.
SUITE = [("caisse", 0, 3.0), ("ballon", 2, 2.5), ("tambour", -3, 4.2), ("carte", -4, 4.4), ("caisse", 2, 2.6), ("ballon", -4, 4.4), ("corde", 0, 7), ("tambour", -3, 4.3), ("nacelle", 2, 2.4),
         ("carte", -3, 4.4), ("ballon", -4, 4.4), ("caisse", 2, 2.8), ("carte", -3, 4.4), ("tambour", -3, 4.4), ("corde", 0, 7), ("ballon", 2, 2.8), ("nacelle", -4, 4.4),
         ("tambour", -4, 4.6), ("carte", 2, 2.9), ("ballon", -4, 4.8), ("caisse", -4, 4.6), ("corde", 0, 7), ("carte", 2, 3.0), ("tambour", -4, 4.6), ("nacelle", -4, 4.4), ("ballon", -3, 4.4), ("caisse", 2, 3.0)]
DEMI = {"caisse": 1, "ballon": 1, "tambour": 1, "carte": 1, "corde": 1, "nacelle": 2}
def ecart(p, a, q, b):                                                                     # entre deux carrés de blocs : le vide, au plus court
    dx = max(0, abs(p[0] - q[0]) - a - b - 1); dz = max(0, abs(p[1] - q[1]) - a - b - 1); return math.hypot(dx, dz)
def trace(ampl, DEP, U, W, DY, per=46.0, sens=1):
    s, pts = 0.0, []; ampl *= sens
    f = lambda s: (DEP[0] + U[0] * s + W[0] * ampl * math.sin(2 * math.pi * s / per), DEP[1] + U[1] * s + W[1] * ampl * math.sin(2 * math.pi * s / per))
    prec, dem, y = (-229, 94), 0, DY
    for t, dh, vide in SUITE:
        d = DEMI[t]; y += dh
        while True:
            s += .05; x, z = f(s); c = (math.floor(x), math.floor(z))
            if ecart(prec, dem, c, d) >= vide - .35: break
        pts.append((t, c, y, d, vide)); prec, dem = c, d
    return pts, s
def raccourcis(pts):                                                                       # une étape plus loin, atteinte sans passer par la suivante ?
    r = []
    for i in range(len(pts)):
        for j in range(i + 2, len(pts)):
            dh = pts[j][2] - pts[i][2]; g = ecart(pts[i][1], pts[i][3], pts[j][1], pts[j][3])
            if g < AVEC.get(dh, 0 if dh > 2 else 8.5 + (-5 - dh) * .35): r.append((i, j, "dh", dh, "vide", round(g, 1)))
    return r
def parcours(bloc, zone, B, DEP, ARR, U, W, DY, piece, texte, corde, G):
    but = math.dist(DEP, ARR) - 3.2; choix = []
    for per in [2 * but / k for k in (2, 3, 4, 5, 6)]:                                   # l'onde repasse par zéro à l'arrivée
        for sens in (1, -1):
            for a in range(16, 120, 2):
                p, s = trace(a / 4, DEP, U, W, DY, per, sens)
                if abs(s - but) < 1.2: choix.append((len(raccourcis(p)) * 10 + a / 4 / 5 + 3 * abs(s - but), a / 4, per, sens))
    best = min(choix); pts, s = trace(best[1], DEP, U, W, DY, best[2], best[3])
    print(f"ondulation {best}, fin à {s:.1f} sur {but:.1f}, hauteur finale {pts[-1][2]}")
    def carre(c, d, y, b):
        for x in range(c[0] - d, c[0] + d + 1):
            for z in range(c[1] - d, c[1] + d + 1): bloc(x, y, z, b(x - c[0], z - c[1]) if callable(b) else b)
    prec = None; n = 0; NAC = []
    for i, (t, c, y, d, v) in enumerate(pts):
        if t == "corde":                                                                   # un fil de bois d'un bloc de large, puis une petite plate-forme
            (x0, z0), (x1, z1) = prec, c; L = max(abs(x1 - x0), abs(z1 - z0)) * 6; pv = None
            for k in range(L + 1):
                p = (round(x0 + (x1 - x0) * k / L), round(z0 + (z1 - z0) * k / L))
                if pv and p[0] != pv[0] and p[1] != pv[1]: B.setdefault((p[0], y, pv[1]), "stripped_birch_wood")
                B.setdefault((*(p[0], y), p[1]), "stripped_birch_wood"); pv = p
        if t in ("caisse",):
            carre(c, 1, y, lambda a, b: "red_wool" if not a and not b else "spruce_planks"); carre(c, 1, y - 1, lambda a, b: "ochre_froglight" if not a and not b else "stripped_dark_oak_wood" if abs(a) == abs(b) else "barrel[facing=up]"); carre(c, 1, y - 2, "spruce_planks")
        elif t == "ballon":
            coul = ("red", "yellow", "light_blue", "magenta", "lime")[n % 5]; n += 1
            for x in range(-2, 3):
                for z in range(-2, 3):
                    for yy in range(-4, 1):
                        r = math.dist((x, yy, z), (0, -2, 0))
                        if r <= 2.5 and (yy < -1 or max(abs(x), abs(z)) <= 1): bloc(c[0] + x, y + yy, c[1] + z, "ochre_froglight" if r < 1 else coul + "_wool")
            carre(c, 1, y, lambda a, b: "white_wool" if not a and not b else coul + "_wool"); bloc(c[0], y - 5, c[1], "yellow_wool")
            piece((c[0] + .5, y - 5, c[1] + .5), "white_wool", (0, -2.5, 0), (.07, 5, .07))
        elif t in ("tambour", "corde"):
            carre(c, 1, y, lambda a, b: "smooth_quartz" if abs(a) + abs(b) < 2 else "yellow_wool"); carre(c, 1, y - 1, lambda a, b: "pearlescent_froglight" if not a and not b else "red_wool" if (a + b) % 2 else "white_wool"); carre(c, 1, y - 2, "yellow_wool")
        elif t == "carte":
            carre(c, 1, y, lambda a, b: ("red_concrete" if i % 2 else "black_concrete") if not a and not b else "white_concrete"); bloc(c[0], y - 1, c[1], "sea_lantern")
        elif t == "nacelle":
            NAC.append(i); k = len(NAC); co = ("red", "yellow", "purple")[k - 1]
            carre(c, 2, y, lambda a, b: "yellow_terracotta" if max(abs(a), abs(b)) < 2 else "spruce_planks"); carre(c, 1, y - 1, lambda a, b: "ochre_froglight" if not a and not b else "spruce_planks")
            for a in (-2, 2):
                for b in (-2, 2): zone(c[0] + a, y + 1, c[1] + b, c[0] + a, y + 9, c[1] + b, "spruce_fence")
            for x in range(-5, 6):
                for z in range(-5, 6):
                    for yy in range(0, 11):
                        r = math.dist((x, yy * 1.0, z), (0, 5, 0)) if yy > 4 else math.hypot(x, z) + (5 - yy) * .55
                        if 3.7 < r <= 4.9 or (yy == 0 and r <= 4.9): bloc(c[0] + x, y + 10 + yy, c[1] + z, co + "_wool" if int((math.atan2(x, z) + math.pi) / math.pi * 5) % 2 else "white_wool")
            bloc(c[0], y + 9, c[1], "lantern[hanging=true]")
            texte(c[0] + .5, y + 6.4, c[1] + .5, 0, 1.6, {"text": f"Nacelle {k} sur 3", "color": "#ffe9b0", "bold": True}, centre=True, portee=1)
        bloc(c[0], y + 4, c[1], "light[level=13]"); prec = c
    # ------------------------------------------------ contrôles
    ecarts, prec, dem, py = [], (-229, 94), 0, DY
    for i, (t, c, y, d, v) in enumerate(pts):
        dh = y - py; g = ecart(prec, dem, c, d)
        if t != "corde":
            m = AVEC[dh] - g; ecarts.append((i, t, dh, round(g, 1), round(m, 1), "impossible sans" if dh >= 2 else ""))
            assert g + .1 <= AVEC[dh] - .3, ("saut trop long", i, t, dh, g)
        prec, dem, py = c, d, y
    solides = {p for p, b in B.items() if b != "air" and not b.startswith("light[")}
    for i, (t, c, y, d, v) in enumerate(pts):                                              # rien au-dessus de la tête, là où l'on saute
        for x in range(c[0] - d, c[0] + d + 1):
            for z in range(c[1] - d, c[1] + d + 1):
                for yy in range(y + 1, y + 6):
                    if (x, yy, z) in solides and B[x, yy, z] != "spruce_fence": print("  gêne au-dessus de l'étape", i, t, (x, yy, z), B[x, yy, z])
        if i + 1 < len(pts):
            a, b, hy = c, pts[i + 1][1], max(y, pts[i + 1][2])
            for k in range(41):
                px, pz = a[0] + .5 + (b[0] - a[0]) * k / 40, a[1] + .5 + (b[1] - a[1]) * k / 40
                for yy in range(hy + 1, hy + 4):
                    q = (math.floor(px), yy, math.floor(pz))
                    if q in solides and B[q] != "spruce_fence" : print("  gêne entre", i, i + 1, q, B[q])
    for r in raccourcis(pts): print("  raccourci possible", *r)
    for e in ecarts: print("  ", *e)
    return pts, NAC, None
