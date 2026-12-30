"""La sortie du trou à slime, sur l'île principale : une bouche ronde au fond de la grotte, d'où l'on ressort.

forme(lire) -> {(x, y, z): bloc} ; lire(x, y, z) donne l'identifiant du bloc en place, sans « minecraft: ».
Repère : u = x - X0 (gauche-droite), v = y - Y0 (hauteur au-dessus du sol), z = profondeur ; la façade regarde le sud (z croissant).
"""
X0, Y0 = -105, 253
FOND, FACADE = 87, 97                 # le bouchon, et le devant de l'arche
# Le décor du portail de Malenuit avait des lumières ici : s'il est reposé un jour, il percerait ces murs (voir « reparer »)
VOISINS = [(-109, 255, 95), (-110, 254, 96), (-111, 254, 98), (-111, 253, 97), (-112, 253, 97), (-108, 254, 93), (-107, 254, 95), (-103, 254, 95), (-107, 255, 94), (-107, 255, 95), (-105, 255, 93), (-104, 255, 93), (-106, 253, 91), (-108, 255, 97)]
VIDE = {"air", "cave_air", "light", "short_grass", "tall_grass", "fern", "vine", "glow_lichen"}


def trou(u, v):
    """L'ouverture : 7 blocs de large, 7 de haut, le dessus arrondi."""
    return v >= 0 and abs(u) <= {5: 2, 6: 1}.get(v, 3) and v <= 6


def anneau(n):
    """Les blocs à n pas de l'ouverture (1 : le bord, 2 : le tour)."""
    def pres(u, v, r): return any(trou(u + a, v + b) for a in range(-r, r + 1) for b in range(-r, r + 1) if a * a + b * b <= r * r + 1)
    return {(u, v) for u in range(-6, 7) for v in range(0, 10) if pres(u, v, n) and not (pres(u, v, n - 1) if n > 1 else trou(u, v))}


def hasard(*p):                       # toujours le même tirage, pour que la pose soit la même à chaque fabrication
    h = 17
    for a in p: h = (h * 31 + a * 7919) & 0xFFFFFFFF; h ^= h >> 13; h = h * 1274126177 & 0xFFFFFFFF
    return (h >> 8) % 100


def forme(lire):
    b = {}
    bord, tour = anneau(1), anneau(2)
    # --- le conduit : un gosier de prismarine, une côte tous les trois blocs
    for z in range(FOND - 1, FACADE - 1):
        cote = (z - FOND) % 3 == 0
        for u in range(-3, 4):
            for v in range(0, 7):
                if trou(u, v): b[u, v, z] = "air"
        for u, v in bord: b[u, v, z] = "dark_prismarine" if cote else ("prismarine" if hasard(u, v, z) < 70 else "light_blue_concrete")
        for u in range(-3, 4): b[u, -1, z] = "dark_prismarine" if cote else "prismarine"
        if cote and z > FOND: b[0, 7, z] = "verdant_froglight"
    # --- le bouchon au fond : on ne repart pas par là
    for u in range(-3, 4):
        for v in range(0, 7):
            if trou(u, v):
                b[u, v, FOND - 1] = "sea_lantern" if (u + v) % 2 == 0 and abs(u) < 3 else "light_blue_concrete"
                b[u, v, FOND] = "slime_block" if hasard(u, v, 5) < 35 else "light_blue_stained_glass"
    # --- on dégage la roche devant l'arche, pour la voir en entier
    for z in range(FACADE + 1, FACADE + 5):
        for u in range(-6, 7):
            for v in range(0, 10):
                if (trou(u, v) or (u, v) in bord or (u, v) in tour) and lire(u + X0, v + Y0, z) not in VIDE: b[u, v, z] = "air"
    # --- l'arche, deux blocs d'épaisseur
    for z in (FACADE - 1, FACADE):
        for u in range(-3, 4):
            b[u, -1, z] = "prismarine_bricks"
            for v in range(0, 7):
                if trou(u, v): b[u, v, z] = "air"
        for u, v in bord: b[u, v, z] = "prismarine_bricks"
        for u, v in tour: b[u, v, z] = "dark_prismarine"
    for u in (-4, 4): b[u, 3, FACADE] = "verdant_froglight"
    b[0, 7, FACADE] = "verdant_froglight"
    for u in (-5, -4, 4, 5):          # le pied des piliers avance d'un bloc
        for v in range(0, 3 if abs(u) == 4 else 2): b[u, v, FACADE + 1] = "dark_prismarine" if v == 0 else "prismarine_bricks"
    # --- le slime déborde par-dessus l'arche et goutte
    longueur = {-5: 2, -4: 4, -3: 2, -2: 3, -1: 1, 0: 2, 1: 4, 2: 2, 3: 3, 4: 1, 5: 3}
    for u, n in longueur.items():
        haut = max(v for (a, v) in tour if a == u)
        for k in range(n):
            v = haut - k
            if (u, v, FACADE) in b and b[u, v, FACADE] == "verdant_froglight": continue
            b[u, v, FACADE + 1] = "slime_block" if k == n - 1 or hasard(u, k, 9) < 45 else "light_blue_stained_glass"
    for u, z, n in ((-2, 94, 1), (2, 91, 2), (-1, 90, 1), (1, 96, 1), (-3, 92, 1), (3, 95, 1)):
        haut = max(v for v in range(7) if trou(u, v))
        for k in range(n): b[u, haut - k, z] = "slime_block"
    # --- la flaque : elle sort de l'arche et s'arrête là où commence le chemin (z = 102)
    for z in range(FACADE + 1, 103):
        large = 5.2 - (z - FACADE) * .45
        for u in range(-6, 7):
            if abs(u) <= large + hasard(u, z, 3) / 60 - .8 and (u, 0, z) not in b:
                x, y = u + X0, Y0 - 1
                if lire(x, y, z) not in VIDE and lire(x, y + 1, z) in VIDE:
                    h = hasard(u, z, 1); b[u, -1, z] = "prismarine" if h < 45 else "light_blue_concrete" if h < 80 else "prismarine_bricks"
    r = {(u + X0, v + Y0, z): k for (u, v, z), k in b.items()}
    # --- le reste de la poche, derrière la façade, est rebouché avec la roche de la falaise
    for x in range(X0 - 8, X0 + 9):
        for y in range(Y0, Y0 + 12):
            for z in range(86, FACADE):
                if (x, y, z) not in r and lire(x, y, z) in VIDE: r[x, y, z] = ("tuff", "cobblestone", "andesite")[hasard(x, y, z) % 3]
    # --- lumières invisibles : dans le conduit et devant l'arche
    for u, v, z in ((0, 3, 89), (0, 3, 92), (0, 3, 95), (-3, 4, 100), (3, 4, 100), (0, 3, 102)):
        p = (u + X0, v + Y0, z)
        if r.get(p, "air") == "air" and lire(*p) in VIDE | ({lire(*p)} if p in r else set()): r[p] = "light[level=13]"
    # le long du chemin qui traverse la grotte, à trois blocs du sol
    for x, z in ((-107, 105), (-111, 107), (-115, 107), (-119, 106), (-123, 102), (-126, 99)):
        y = next(y for y in range(258, 248, -1) if lire(x, y, z) not in VIDE and lire(x, y + 1, z) in VIDE) + 3
        if lire(x, y, z) in VIDE: r[x, y, z] = "light[level=14]"
    return r
