"""La ville de départ de PortalRush, dessinée d'après le plan du créateur du 28 décembre.

marron : la muraille en troncs     violet : la guilde      rose : l'hôtel des ventes
bleu clair : les coffres           bleu foncé : l'artisanat     gris : la place
jaune 1 : la montgolfière (trait rouge depuis le 28/12)          jaune 2 : le dirigeable (trait jaune)

Tout est en coordonnées de la map : x vers l'est, z vers le sud, y = hauteur.
"""
import math, random, re
import numpy as np
from outils3d import *
import murailles

R = random.Random(28)
# --- les matières
PIERRE = ("stone_bricks",) * 5 + ("andesite", "cobblestone", "mossy_stone_bricks", "cracked_stone_bricks")
PAVE = ("polished_diorite",) * 5 + ("smooth_stone",) * 3 + ("diorite",)
ROUTE = ("smooth_stone",) * 3 + ("andesite", "polished_andesite", "stone_bricks", "stone_bricks")
BORD = ("cobblestone", "stone_bricks", "mossy_cobblestone")
TERRE = ("dirt_path",) * 5 + ("packed_mud", "coarse_dirt")
PLATRE = "mushroom_stem"
POUTRE, PLANCHE = "dark_oak_log[axis=y]", "spruce_planks"
OR = ("yellow_concrete",) * 3 + ("honeycomb_block",)            # l'or du décor ne vaut rien : personne n'ira le miner
VIOLET, ROSE, CIEL, BLEU, JAUNE = ("purple_concrete", "purple_wool", "purple_wool"), ("pink_concrete", "pink_wool", "pink_wool"), ("light_blue_wool", "light_blue_wool", "light_blue_concrete"), ("blue_concrete", "blue_wool", "blue_wool"), ("yellow_wool",)
COULEUR = dict(guilde="purple", ventes="pink", coffres="light_blue", artisanat="blue", ballons="yellow")

# --- le plan (tiré des traits du créateur, reprojetés sur le terrain)
MUR = lisser([(-34, 121), (-27, 118), (-19, 109), (-10, 99), (1, 90), (10, 82.5), (16, 77), (25, 77), (34, 77), (45, 77), (56, 84), (68, 91), (79, 94.5), (88, 102), (95, 112), (102, 122), (109, 131), (117, 141)], 2)
PLACE = [(-17, 203), (-15, 199), (-9, 195.5), (-3, 194), (4, 194), (5.5, 189), (7, 183), (10, 178), (15, 175), (22, 174.5), (28, 176.5), (33, 180), (37.5, 186), (41, 194), (42.5, 203), (42.5, 212), (41, 221), (37, 226), (30, 230), (22, 230), (14, 227), (5, 222), (-3, 218), (-10, 213)]
CENTRE, CRISTAL = (15, 203), (2, 203)
AVENUE = [(24, 54), (25, 64), (25, 90), (35, 102), (35, 184)]
AXE_GUILDE = [(15, 148), (15, 180)]
TRAVERSE = [(15, 158), (35, 158)]
VERS_VENTES = [(35, 143), (45, 143)]
VERS_COFFRES = [(32, 182), (42, 182)]
VERS_BALLON = [(39, 212), (41, 214), (51, 224), (55, 226)]
VERS_QUAI = [(-8, 210), (-14, 211)]
RUELLE = [(12, 158), (0, 158), (-7, 152), (-8, 134), (-8, 118), (-6, 106), (4, 99), (14, 95), (25, 93)]
RUELLE_EST = [(35, 113), (50, 113), (62, 108), (74, 108)]
SENTIER = [(-10, 101), (-16, 92), (-18, 82), (-21, 76)]
RUELLE_SUD = [(41, 208), (52, 206), (62, 207), (72, 211)]
# un trait de couleur au sol, comme un plan de métro, de la place à chaque porte
LIGNES = {"purple": [(15, 198), (15, 147)], "pink": [(20, 201), (35, 201), (35, 143), (45, 143)], "light_blue": [(20, 203), (38, 203), (38, 182), (42, 182)],
          "blue": [(12, 199), (12, 186), (-12, 186), (-12, 182)], "yellow": [(18, 207), (18, 223)], "red": [(20, 205), (41, 205), (41, 214), (51, 224), (55, 224)]}


# ================================================================================================ le sol
class Sol:
    X0, X1, Z0, Z1 = -75, 150, 35, 272

    def __init__(self, m):
        self.m = m; V, N, d, y0 = m.V, m.N, m.d, m.y0
        nat = np.array([base(n) not in VIDE and not VEGETAL.search(n) and "oak" not in n and "chest" not in n and "water" not in n and "wall" not in n for n in N])
        S = nat[V[:, self.Z0 + d:self.Z1 + d, self.X0 + d:self.X1 + d]]; n = S.shape[0]
        self.H = np.where(S.any(0), n - 1 - np.argmax(S[::-1], 0) + y0, -999); self.H[self.H < 283] = -999
        self.vrai = self.H.copy(); self.S, self.pris = {}, {}
        for x in range(self.X0, self.X1):                         # on ne touche ni aux quais ni au cristal
            for z in range(self.Z0, self.Z1):
                for y in range(294, 320):
                    b = N[V[y - y0, z + d, x + d]]
                    if b != "air" and ("oak" in b or "glass" in b or "froglight" in b) and "leaves" not in b and z > 90: m.fixe.add((x, y, z))
        self.quais = {(x, z) for x, y, z in m.fixe if z > 210}

    def h(self, x, z):
        i, j = int(round(z)) - self.Z0, int(round(x)) - self.X0
        return int(self.H[i, j]) if 0 <= i < self.H.shape[0] and 0 <= j < self.H.shape[1] else -999

    def pose_h(self, x, z, v):
        i, j = z - self.Z0, x - self.X0
        if 0 <= i < self.H.shape[0] and 0 <= j < self.H.shape[1] and self.H[i, j] > -999: self.H[i, j] = v

    def raser(self, xc, zc, r=8):
        """Enlève un rocher : le sol reprend la hauteur du tour."""
        tour = [(x, z, self.h(x, z)) for x in range(xc - 12, xc + 13) for z in range(zc - 12, zc + 13) if r <= math.hypot(x - xc, z - zc) <= r + 3 and self.h(x, z) > 0]
        for x in range(xc - r, xc + r + 1):
            for z in range(zc - r, zc + r + 1):
                if math.hypot(x - xc, z - zc) < r and self.h(x, z) > 0:
                    p = [(1 / ((x - a) ** 2 + (z - b) ** 2), h) for a, b, h in tour]
                    self.pose_h(x, z, min(self.h(x, z), round(sum(a * b for a, b in p) / sum(a for a, _ in p)))); self.S.setdefault((x, z), "grass_block")

    def plateau(self, x0, x1, z0, z1, h, bord=7):
        for x in range(x0 - bord - 1, x1 + bord + 2):
            for z in range(z0 - bord - 1, z1 + bord + 2):
                n = self.h(x, z)
                if n < 0: continue
                q = math.hypot(max(x0 - x, 0, x - x1), max(z0 - z, 0, z - z1))
                if n < h - 3 and q > 0: continue                    # on ne rehausse pas le bord d'une falaise
                if q <= 1.5: self.pose_h(x, z, h)
                elif q < bord + 1.5:
                    t = (q - 1.5) / bord; t = t * t * (3 - 2 * t); self.pose_h(x, z, round(h + (n - h) * t))

    def surface(self, x, z, b, force=True):
        if self.h(x, z) > 0 and (force or (x, z) not in self.S): self.S[x, z] = b

    def route(self, pts, large, dedans, bord=None, nom="route"):
        xs, zs = [p[0] for p in pts], [p[1] for p in pts]
        for x in range(math.floor(min(xs) - large), math.ceil(max(xs) + large) + 1):
            for z in range(math.floor(min(zs) - large), math.ceil(max(zs) + large) + 1):
                e = ecart(x, z, pts) + (bruit(x, z, 2.5, 3) - .5) * (.5 if bord else 1.2)
                if e <= large / 2: self.surface(x, z, R.choice(dedans)); self.pris[x, z] = nom
                elif bord and e <= large / 2 + 1 and self.pris.get((x, z)) is None: self.surface(x, z, R.choice(bord)); self.pris[x, z] = "bord"

    def appliquer(self, nettoyer):
        m = self.m; roche = {"cobblestone", "mossy_cobblestone", "andesite", "stone"}
        for i in range(self.H.shape[0]):
            for j in range(self.H.shape[1]):
                x, z, n, h = j + self.X0, i + self.Z0, int(self.vrai[i, j]), int(self.H[i, j])
                if n < 0 or "water" in m.avant(x, n + 1, z): continue        # on ne touche pas à la rivière
                s = self.S.get((x, z))
                if s is None and h == n:
                    if not nettoyer(x, z, n) or base(m.avant(x, n, z)) not in roche: continue
                    s = "grass_block"
                b = s or ("moss_block" if bruit(x, z, 4.5, 5) > .7 else "grass_block")
                for y in range(h + 1, max(n, h) + 5):
                    if base(m.avant(x, y, z)) != "air" and (x, y, z) not in m.fixe: m.mettre(x, y, z, "air")
                for y in range(min(n, h - 1) if h > n else h - 1, h): m.mettre(x, y, z, "dirt" if y >= h - 2 else "stone")
                if h < n: m.mettre(x, h - 2, z, "dirt"); m.mettre(x, h - 1, z, "dirt")
                m.mettre(x, h, z, "grass_block[snowy=false]" if b == "grass_block" else b)
        for (x, z), k in self.pris.items():                       # une dalle à chaque marche : on ne saute pas sur les routes
            h = self.h(x, z)
            if h < 0 or k not in ("route", "place") or base(m.lire(x, h + 1, z)) != "air": continue
            if any(self.pris.get((x + a, z + c)) in ("route", "place") and self.h(x + a, z + c) == h + 1 for a, c in DIR.values()): m.mettre(x, h + 1, z, "stone_brick_slab[type=bottom,waterlogged=false]")


# ================================================================================================ petites pièces
def lanterne(m, x, y, z, pend=False): m.mettre(x, y, z, f"lantern[hanging={str(pend).lower()},waterlogged=false]")


def lampadaire(m, sol, x, z, couleur=None, sens=(1, 0), haut=4):
    """Un poteau, sa lanterne et, au besoin, un fanion de la couleur du bâtiment où mène la route."""
    h = sol.h(x, z)
    if h < 0 or base(m.lire(x, h + 1, z)) not in VIDE: return
    m.mettre(x, h + 1, z, "stone_brick_wall")
    for v in range(2, haut + 1): m.mettre(x, h + v, z, "dark_oak_fence")
    if couleur:
        for v in range(haut + 1, haut + 4): m.mettre(x, h + v, z, "dark_oak_fence")
        for a, v in ((1, haut + 3), (2, haut + 3), (3, haut + 3), (1, haut + 2), (2, haut + 2), (1, haut + 1)): m.mettre(x + sens[0] * a, h + v, z + sens[1] * a, f"{couleur}_wool")
        lanterne(m, x, h + haut + 4, z)
    else: lanterne(m, x, h + haut + 1, z)


def arbre(m, sol, x, z, t=1.0, feuille="oak_leaves", tronc="oak_log"):
    h = sol.h(x, z)
    if h < 0: return
    H = round(5 * t + R.random() * 2); r = 2.6 * t + R.random() * .6
    for v in range(1, H + 2): m.mettre(x, h + v, z, f"{tronc}[axis=y]")
    k = math.ceil(r) + 1
    for a in range(-k, k + 1):
        for c in range(-k, k + 1):
            for v in range(-k, k + 1):
                if (a / r) ** 2 + (c / r) ** 2 + (v / (r * .85)) ** 2 + (bruit(x + a * 3 + v, z + c * 3, 2, 11) - .5) * .6 <= 1 and base(m.lire(x + a, h + H + v + 1, z + c)) in VIDE:
                    m.mettre(x + a, h + H + v + 1, z + c, f"{feuille}[distance=1,persistent=true,waterlogged=false]")


def pignon(r, u0, u1, w0, w1, v, pente, bloc, rive, faite=None, dep=1):
    """Un toit à deux pans, faîte dans le sens de la profondeur. Renvoie la hauteur du faîte et le profil."""
    c, demi = (u0 + u1) / 2, (u1 - u0) / 2 + dep; f = lambda q: v + round((demi - q) * pente)
    for u in range(math.floor(c - demi), math.ceil(c + demi) + 1):
        q = abs(u - c); bas, haut = f(q + 1) if q + 1 <= demi else v - 1, f(q)
        for w in range(w0 - dep, w1 + dep + 1):
            for y in range(bas, haut + 1): r.met(u, y, w, rive if w in (w0 - dep, w1 + dep) or q > demi - 1 else bloc)
        if faite and q < 1:
            for w in range(w0 - dep, w1 + dep + 1): r.met(u, haut + 1, w, faite)
    return f(0), f


def cone(r, uc, wc, ray, v, haut, bloc, rive=None):
    for y in range(haut + 1):
        q = ray * (1 - y / haut) ** .92 + .25
        r.disque(uc, wc, q, v + y, rive if rive and y == 0 else bloc, max(-1, q - 1.8) if y < haut - 2 else -1)


def fenetre(r, u, v, w, l, h, verre="glass_pane", cadre=None):
    for a in range(l):
        for y in range(h): r.met(u + a, v + y, w, verre)


def fenetre_cote(r, u, v, w, l, h, verre="glass_pane"):
    for a in range(l):
        for y in range(h): r.met(u, v + y, w + a, verre)


def table(r, u, v, w, bois="dark_oak"):
    r.met(u, v, w, f"{bois}_fence"); r.met(u, v + 1, w, f"{bois}_pressure_plate")
    r.met(u - 1, v, w, "spruce_stairs[facing=@l,half=bottom]"); r.met(u + 1, v, w, "spruce_stairs[facing=@r,half=bottom]")


def lustre(r, u, v, w, chaine):
    for y in range(chaine): r.met(u, v + y, w, "iron_chain[axis=y,waterlogged=false]")
    for a, c in ((1, 0), (-1, 0), (0, 1), (0, -1)): r.met(u + a, v, w + c, "dark_oak_fence"); r.met(u + a, v + 1, w + c, "lantern[hanging=false,waterlogged=false]")
    r.met(u, v, w, "dark_oak_planks"); r.met(u, v - 1, w, "lantern[hanging=true,waterlogged=false]")


# ================================================================================================ la muraille
def muraille(m, sol):
    dehors = lambda x, z: not dans(x, z, MUR + [(200, 300), (-200, 300)])
    pts = marcher(MUR, .5); ligne = np.array([(a, b) for a, b, *_ in pts]); dirs = [(c, d) for _, _, c, d, _ in pts]
    haut = []
    for a, b, *_ in pts:
        q = [sol.h(a + i, b + j) for i in (-2, 0, 2) for j in (-2, 0, 2)]; q = [v for v in q if v > 0]; haut.append(sum(q) / len(q) if q else float("nan"))
    haut = np.array(haut); ok = ~np.isnan(haut); haut = np.interp(np.arange(len(haut)), np.nonzero(ok)[0], haut[ok]); haut = np.convolve(np.pad(haut, 12, "edge"), np.ones(25) / 25, "valid")
    porte = lambda x, z: 15 <= x <= 35 and 72 <= z <= 82
    poterne = (-10, 99)
    # le chemin de ronde, derrière les troncs
    for x in range(-38, 122):
        for z in range(70, 146):
            if sol.h(x, z) < 0 or porte(x, z): continue
            q = np.hypot(ligne[:, 0] - x, ligne[:, 1] - z); k = int(q.argmin()); e = q[k]
            if e > 5.6 or dehors(x, z): continue
            y = round(haut[k]) + 8; bas = sol.h(x, z)
            if 1.2 < e <= 4.2: m.mettre(x, y, z, "spruce_planks" if e <= 3.4 else "spruce_log[axis=x]" if abs(dirs[k][0]) > abs(dirs[k][1]) else "spruce_log[axis=z]")
            if 3.4 < e <= 4.2: m.mettre(x, y + 1, z, "spruce_fence")
    for i, (a, b, ux, uz, t) in enumerate(marcher(MUR, 6.5)):     # ses poteaux
        x, z = round(a - uz * 3.8 * (1 if not dehors(a - uz * 4, b + ux * 4) else -1)), round(b + ux * 3.8 * (1 if not dehors(a - uz * 4, b + ux * 4) else -1))
        s = sol.h(x, z)
        if s < 0 or porte(x, z) or math.hypot(a - poterne[0], b - poterne[1]) < 4: continue
        y = s + 1
        while y < s + 16 and base(m.lire(x, y, z)) in VIDE: m.mettre(x, y, z, "spruce_log[axis=y]"); y += 1
        if i % 2 and y < s + 16: lanterne(m, x, y - 5, z) if 0 else None
    for i, (a, b, ux, uz, t) in enumerate(marcher(MUR, 2.45)):    # les troncs taillés en pointe
        if porte(a, b) or math.hypot(a - poterne[0], b - poterne[1]) < 2.6: continue
        k = int(np.hypot(ligne[:, 0] - a, ligne[:, 1] - b).argmin()); g = haut[k]; T = round(g) + 12 + (i * 7 % 3) - (i % 2)
        bois = "spruce" if i % 5 == 2 else "oak"
        for x in range(math.floor(a) - 2, math.ceil(a) + 3):
            for z in range(math.floor(b) - 2, math.ceil(b) + 3):
                e = math.hypot(x - a, z - b)
                if e > 1.5: continue
                s = sol.h(x, z)
                if s < 0:
                    if not any(sol.h(x + p, z + q) > 0 for p in (-1, 0, 1) for q in (-1, 0, 1)): continue
                    s = round(g) - 1
                pointe = T + (3 if e < .75 else 1 if e < 1.15 else 0)
                for y in range(min(s, round(g)) - 1, pointe + 1):
                    lien = y in (round(g) + 4, round(g) + 9)
                    m.mettre(x, y, z, f"stripped_{bois}_log[axis=y]" if y > T else "stripped_dark_oak_log[axis=" + ("x" if abs(ux) > abs(uz) else "z") + "]" if lien and e > .9 else f"{bois}_log[axis=y]")
    # la petite porte du lac
    a, b = poterne; k = int(np.hypot(ligne[:, 0] - a, ligne[:, 1] - b).argmin()); ux, uz = dirs[k]; g = round(haut[k])
    for s in (-1, 1):
        for x in range(-20, 0):
            for z in range(88, 110):
                e = math.hypot(x - a - ux * 3.3 * s, z - b - uz * 3.3 * s)
                if e <= 1.5:
                    for y in range(g - 1, g + 17 + (e < .8) * 2): m.mettre(x, y, z, "dark_oak_log[axis=y]" if y < g + 16 else "stripped_dark_oak_log[axis=y]")
    for x in range(-20, 0):
        for z in range(88, 110):
            p, q = (x - a) * ux + (z - b) * uz, abs(-(x - a) * uz + (z - b) * ux)
            if abs(p) <= 2.6 and q <= 1.3:
                for y in range(sol.h(x, z) + 1, g + 6): m.mettre(x, y, z, "air")
                for y in range(g + 6, g + 13): m.mettre(x, y, z, "stripped_dark_oak_log[axis=x]" if y in (g + 6, g + 12) else "oak_log[axis=y]")
                if q < .6: m.mettre(x, g + 5, z, "dark_oak_fence")
    for x, z, n in ((-29, 118, 20), (1, 91, 20), (56, 85, 20), (88, 103, 20), (110, 133, 20)): tour_de_guet(m, sol, x, z, n)


def tour_de_guet(m, sol, x, z, H):
    q = [sol.h(x + a, z + b) for a in (-3, 0, 3) for b in (-3, 0, 3)]; q = [v for v in q if v > 0]; g = round(sum(q) / len(q))
    for a in range(-3, 4):
        for b in range(-3, 4):
            coin, mur = abs(a) == 3 and abs(b) == 3, abs(a) == 3 or abs(b) == 3; s = sol.h(x + a, z + b)
            for y in range((min(s, g) if s > 0 else g - 5) - 1, g + H - 5):
                if mur: m.mettre(x + a, y, z + b, "dark_oak_log[axis=y]" if coin else "stripped_dark_oak_log[axis=" + ("x" if abs(b) == 3 else "z") + "]" if y in (g + 4, g + 9, g + H - 6) else "oak_log[axis=y]")
                else: m.mettre(x + a, y, z + b, "spruce_planks" if y <= g or y in (g + 8,) and not (a == 2 and b == 0) else "air")
    for y in range(g + 1, g + H - 3): m.mettre(x + 2, y, z, "ladder[facing=west,waterlogged=false]")
    for d, (a, b) in DIR.items():                                 # une ouverture vers la ville, une vers le chemin de ronde
        for y in (g + 1, g + 2, g + 3): 
            if d == "south": m.mettre(x, y, z + 3, "air")
    P = g + H - 5
    for a in range(-4, 5):
        for b in range(-4, 5):
            if not (a == 2 and b == 0): m.mettre(x + a, P, z + b, "spruce_planks")
            if abs(a) == 4 or abs(b) == 4: m.mettre(x + a, P + 1, z + b, "dark_oak_log[axis=y]" if abs(a) == abs(b) or (a + b) % 4 == 0 and 0 else "spruce_fence")
            if abs(a) == 4 and abs(b) == 4:
                for y in range(P + 1, P + 6): m.mettre(x + a, y, z + b, "dark_oak_log[axis=y]")
    m.mettre(x + 2, P, z, "ladder[facing=west,waterlogged=false]"); m.mettre(x + 3, P, z, "spruce_planks")
    for k in range(6):
        for a in range(-5 + k, 6 - k):
            for b in range(-5 + k, 6 - k):
                if max(abs(a), abs(b)) >= 4 - k:
                    f = "north" if b == 5 - k else "south" if b == k - 5 else "west" if a == 5 - k else "east" if a == k - 5 else None
                    m.mettre(x + a, P + 6 + k, z + b, f"dark_oak_stairs[facing={f},half=bottom]" if f else "dark_oak_planks")
    lanterne(m, x, P + 5 + 4, z, True); m.mettre(x, P + 10, z, "dark_oak_planks")
    for y in range(P + 12, P + 16): m.mettre(x, y, z, "dark_oak_fence")
    for a, y in ((1, 15), (2, 15), (3, 15), (1, 14), (2, 14), (1, 13)): m.mettre(x - a, P + y, z, "white_wool")


def grande_porte(m, sol):
    g = 301
    for xc in (18, 32):
        for a in range(-3, 4):
            for b in range(-3, 4):
                x, z = xc + a, 77 + b; coin, mur = abs(a) == 3 and abs(b) == 3, abs(a) == 3 or abs(b) == 3
                for y in range(g - 2, g + 19):
                    lien = y in (g + 5, g + 11, g + 17)
                    if mur: m.mettre(x, y, z, "dark_oak_log[axis=y]" if coin else "stripped_dark_oak_log[axis=" + ("x" if abs(b) == 3 else "z") + "]" if lien else "oak_log[axis=y]")
                    else: m.mettre(x, y, z, "spruce_planks" if y in (g, g + 8) and not (a == 0 and b == 2) else "ladder[facing=north,waterlogged=false]" if a == 0 and b == 2 and y > g else "air")
        for y in (g + 1, g + 2, g + 3): m.mettre(xc - (3 if xc < 25 else -3) * 0 + (0), y, 80, "air") if 0 else None
        s = 1 if xc < 25 else -1
        for y in (g + 1, g + 2, g + 3): m.mettre(xc + 3 * s, y, 78, "air")            # on entre par le passage
        for y in (g + 9, g + 10): m.mettre(xc - 3 * s, y, 79, "air")                  # vers le chemin de ronde
        P = g + 18
        for a in range(-4, 5):
            for b in range(-4, 5):
                m.mettre(xc + a, P, 77 + b, "spruce_planks" if not (a == 0 and b == 2) else "ladder[facing=north,waterlogged=false]")
                if max(abs(a), abs(b)) == 4:
                    m.mettre(xc + a, P + 1, 77 + b, "oak_log[axis=y]"); m.mettre(xc + a, P + 2, 77 + b, "stripped_oak_log[axis=y]" if (a + b) % 2 == 0 else "air")
                if abs(a) == abs(b) == 4:
                    for y in range(P + 1, P + 6): m.mettre(xc + a, y, 77 + b, "dark_oak_log[axis=y]")
        for k in range(6):                                                             # un toit pointu
            for a in range(-5 + k, 6 - k):
                for b in range(-5 + k, 6 - k):
                    if max(abs(a), abs(b)) >= 4 - k:
                        f = "north" if b == 5 - k else "south" if b == k - 5 else "west" if a == 5 - k else "east" if a == k - 5 else None
                        for y in (0, 1): m.mettre(xc + a, P + 6 + 2 * k + y - (k > 0) * 0, 77 + b, f"dark_oak_stairs[facing={f},half=bottom]" if f and y else "dark_oak_planks") if y or k == 0 or max(abs(a), abs(b)) >= 4 - k else None
        lanterne(m, xc, P + 5, 77, True); m.mettre(xc, P + 6, 77, "dark_oak_planks")
        for y in range(P + 17, P + 22): m.mettre(xc, y, 77, "dark_oak_fence")
        for a, y in ((1, 21), (2, 21), (3, 21), (4, 21), (1, 20), (2, 20), (3, 20), (1, 19), (2, 19)): m.mettre(xc - a, P + y, 77, "white_wool")
    for x in range(22, 29):                                                            # au-dessus du passage
        for z in range(74, 81):
            for y in range(sol.h(x, z) + 1, g + 9): m.mettre(x, y, z, "air")
            bord = z in (74, 80)
            for y in range(g + 9, g + 16): m.mettre(x, y, z, ("stripped_dark_oak_log[axis=x]" if y in (g + 9, g + 15) else "oak_log[axis=y]") if bord else "spruce_planks" if y in (g + 9, g + 15) else "air")
            if bord: m.mettre(x, g + 16, z, "oak_log[axis=y]"); m.mettre(x, g + 17, z, "stripped_oak_log[axis=y]" if x % 2 else "air")
        for y in range(g + 6, g + 9): m.mettre(x, y, 75, "iron_bars")                  # la herse, relevée
    for x in (22, 28):
        for z in (74, 80): m.mettre(x, g + 8, z, "dark_oak_stairs[facing=" + ("west" if x == 22 else "east") + ",half=top]")
    for x in (23, 27): lanterne(m, x, g + 8, 77, True); lanterne(m, x, g + 8, 80, True)


# ================================================================================================ la guilde (violet)
EPEE = "light_gray_concrete"


def guilde(m, sol):
    r = Repere(m, 2, 302, 146, "S", 3)                            # u : x de 2 à 28 ; w : z de 146 à 124
    r.boite(-2, 28, 0, 48, -3, 24, "air"); r.boite(0, 26, -4, -1, 0, 22, PIERRE); r.boite(1, 25, 0, 0, 1, 22, PIERRE)
    r.boite(3, 23, 0, 0, 3, 20, lambda: "spruce_planks"); r.boite(11, 15, 0, 0, 0, 20, "dark_oak_planks")
    for k in range(3): r.boite(8, 18, 0, 0, -1, 0, "stone_bricks")
    for u in range(8, 19): r.met(u, 0, -2, "stone_brick_stairs[facing=@b,half=bottom]")
    # murs à colombages
    for w in range(2, 22):
        for u in range(2, 25):
            if not (u in (2, 24) or w in (2, 21)): continue
            k = (w - 2) if u in (2, 24) else (u - 3); coin = u in (2, 24) and w in (2, 21); poteau = coin or (k % 5 == 4 if u in (2, 24) else k % 5 == 0)
            axe = "@w" if u in (2, 24) else "@u"
            for v in range(1, 12):
                b = PIERRE if v <= 3 and not coin else POUTRE if poteau else f"dark_oak_log[axis={axe}]" if v in (4, 11) else PLATRE
                r.met(u, v, w, b)
    for u in (2, 24):                                             # hautes fenêtres des côtés
        for w in (8, 13, 18): fenetre_cote(r, u, 6, w - 0, 2, 4, "purple_stained_glass_pane")
    # toit
    F, prof = pignon(r, 2, 24, 2, 21, 12, 1.5, VIOLET, "dark_oak_planks", "dark_oak_slab[type=bottom,waterlogged=false]")
    for w in (2, 21):                                             # pignons
        for u in range(2, 25):
            for v in range(12, prof(abs(u - 13) + 1)):
                r.met(u, v, w, POUTRE if (u - 13) % 5 == 0 else "dark_oak_log[axis=@u]" if v in (17, 23) else PLATRE)
    r.boite(3, 23, 11, 11, 3, 20, "air")
    for w in (6, 11, 16):                                         # fermes de la charpente
        for u in range(3, 24): r.met(u, 12, w, "dark_oak_log[axis=@u]")
        for v in range(13, prof(1)): r.met(13, v, w, POUTRE)
    for w in (8, 15):                                             # lucarnes
        for c, s in ((3, 1), (23, -1)):
            for a in range(4):
                for b in (-2, -1, 0, 1, 2):
                    H = 18 - abs(b) + 1
                    for v in range(14, H + 1): r.met(c + s * a, v, w + b, "dark_oak_planks" if v == H else (PLATRE if abs(b) == 1 or v != 16 else "purple_stained_glass_pane") if a == 0 and abs(b) < 2 else ("air" if abs(b) < 2 and v < H else "dark_oak_planks"))
    # les deux tours de façade
    for uc in (3, 23):
        for v in range(-1, 24):
            q = 4.6 if v < 2 or v in (22, 23) else 4.1
            for u in range(uc - 5, uc + 6):
                for w in range(-3, 9):
                    e = math.hypot(u - uc, w - 3)
                    if e <= q: r.met(u, v, w, PIERRE if e > q - 1.35 or v < 1 else "spruce_planks" if v in (12, 21) else "air")
        for v in (5, 6, 7, 15, 16, 17):
            s = -1 if uc < 13 else 1
            r.met(uc + 4 * s, v, 3, "purple_stained_glass_pane")
        for a in range(-1, 2):                                    # l'étendard violet
            for v in range(7, 20): r.met(uc + a, v, -2, "purple_wool" if v > 7 + abs(a) * 0 else "air")
            r.met(uc + a, 20, -2, "dark_oak_log[axis=@u]")
        r.met(uc, 7, -2, "purple_wool"); r.met(uc - 1, 7, -2, "air"); r.met(uc + 1, 7, -2, "air")
        for a, v in ((0, 17), (-1, 16), (1, 16), (0, 15), (-1, 13), (0, 12), (1, 13), (-1, 11), (0, 10), (1, 11)): r.met(uc + a, v, -2, "yellow_wool")
        cone(r, uc, 3, 5.6, 24, 17, VIOLET, "dark_oak_planks")
        r.met(uc, 41, 3, OR); r.met(uc, 42, 3, OR); r.met(uc, 43, 3, "dark_oak_fence")
        for v in range(1, 4): r.met(uc + (4 if uc < 13 else -4), v, 5, "air"); r.met(uc + (3 if uc < 13 else -3), v, 5, "air"); r.met(uc + (2 if uc < 13 else -2), v, 5, "air")
        r.met(uc, 11, 3, "lantern[hanging=true,waterlogged=false]"); r.met(uc, 20, 3, "lantern[hanging=true,waterlogged=false]")
        for v in range(1, 22): r.met(uc, v, 5, "ladder[facing=@f,waterlogged=false]"); r.met(uc, v, 6, PIERRE)
        for v in (13, 14, 15): 
            for q in ((-1, 1) if v < 15 else ()): r.met(uc + q, v, 5, "bookshelf")
    # le porche
    for u in range(8, 19):
        for v in range(1, 9):
            q = abs(u - 13); ouvert = q <= 2 and v <= 6 - (q == 2)
            r.met(u, v, 2, "air" if ouvert else "chiseled_stone_bricks" if q == 3 and v <= 6 or v == 7 and q <= 3 else PIERRE)
            r.met(u, v, 1, "air" if q <= 3 and v <= 7 - (q == 3) else PIERRE if v <= 8 else "air")
    for u in range(7, 20): r.met(u, 9, 1, "stone_brick_slab[type=bottom,waterlogged=false]")
    for u in (10, 16): r.met(u, 5, 0, "lantern[hanging=true,waterlogged=false]"); r.met(u, 6, 0, "dark_oak_fence"); r.met(u, 7, 0, "dark_oak_planks")
    # l'emblème : deux épées croisées sur un bouclier
    for v in range(10, 23):
        for u in range(8, 19):
            q = abs(u - 13); lim = 4.6 if v >= 15 else 4.6 - (15 - v) * .95
            if q <= lim: r.met(u, v, 0, OR if q > lim - 1 or v == 22 else VIOLET); r.met(u, v, 1, "dark_oak_planks")
    for k in range(-3, 4):
        for t in (-1, 1): r.met(13 + t * k, 18 + k, 0, "white_wool" if k > -2 else OR if k == -2 else "white_wool")
    for t in (-1, 1): r.met(13 + t * 3, 16, 0, OR); r.met(13 + t * 1, 15, 0, OR); r.met(13 + t * 3, 15, 0, OR)
    # dedans
    for w in range(1, 17): r.met(12, 1, w, "purple_carpet"); r.met(13, 1, w, "purple_carpet"); r.met(14, 1, w, "purple_carpet")
    for u in range(9, 18):
        r.met(u, 1, 17, "dark_oak_planks" if u % 4 != 1 else POUTRE); r.met(u, 2, 17, "dark_oak_slab[type=bottom,waterlogged=false]") if u not in (13,) else r.met(u, 2, 17, "lantern[hanging=false,waterlogged=false]")
    r.boite(9, 17, 2, 6, 20, 20, "spruce_planks"); r.boite(10, 16, 3, 5, 20, 20, "bookshelf"); r.boite(11, 15, 7, 10, 20, 20, VIOLET); r.met(13, 8, 20, OR); r.met(13, 9, 20, OR); r.met(12, 9, 20, OR); r.met(14, 9, 20, OR)
    for w in (9, 12, 15): table(r, 6, 1, w); table(r, 20, 1, w)
    for v in range(1, 10):                                        # la cheminée
        r.boite(22, 23, v, v, 10, 13, PIERRE)
    r.boite(22, 22, 1, 2, 11, 12, "air"); r.met(22, 1, 11, "campfire[facing=@l,lit=true,signal_fire=false,waterlogged=false]"); r.met(22, 1, 12, "campfire[facing=@l,lit=true,signal_fire=false,waterlogged=false]")
    for w in (6, 11, 16): lustre(r, 13, 8, w, 4)
    for w in (4, 19):
        for u in (4, 22): r.met(u, 1, w, "barrel[facing=up,open=false]")
    for u, w in ((6, 6), (20, 6), (6, 14), (19, 16), (13, 19)): r.met(u, 7, w, "light[level=14,waterlogged=false]")


# ================================================================================================ l'hôtel des ventes (rose)
MARBRE = ("smooth_quartz", "smooth_quartz", "quartz_bricks")


def ventes(m, sol):
    r = Repere(m, 47, 302, 131, "W", 5)                           # u : z de 131 à 155 ; w : x de 47 à 71
    r.boite(-1, 25, 0, 40, -4, 25, "air"); r.boite(0, 24, -4, 1, 0, 24, "smooth_quartz")
    for u in range(2, 23):
        r.met(u, 0, -2, "smooth_quartz_stairs[facing=@b,half=bottom]"); r.met(u, 0, -1, "smooth_quartz"); r.met(u, 1, -1, "smooth_quartz_stairs[facing=@b,half=bottom]")
    for u in (0, 1, 23, 24):
        for w in (-1, -2): r.boite(u, u, 0, 1, w, w, "quartz_bricks")
        r.met(u, 2, -2, "quartz_bricks") if u in (1, 23) else None
    for u in (1, 23): r.met(u, 3, -2, "lantern[hanging=false,waterlogged=false]")
    for a in (0, 5, 9, 14, 18, 23):                               # les colonnes
        for w in (0, 1):
            for u in (a, a + 1):
                r.met(u, 2, w, "chiseled_quartz_block"); r.met(u, 12, w, "chiseled_quartz_block")
                for v in range(3, 12): r.met(u, v, w, "quartz_pillar[axis=y]")
    r.boite(0, 24, 13, 15, 0, 7, "smooth_quartz"); r.boite(0, 24, 14, 14, 0, 0, ROSE[0]); r.boite(0, 0, 14, 14, 0, 7, ROSE[0]); r.boite(24, 24, 14, 14, 0, 7, ROSE[0])
    r.boite(2, 22, 12, 12, 2, 5, "smooth_quartz")
    F, prof = pignon(r, 0, 24, 0, 6, 16, 1, ROSE, "smooth_quartz")          # le fronton
    for u in range(0, 25):
        for v in range(16, prof(abs(u - 12) + 1)): r.met(u, v, 0, "quartz_bricks")
    for u in range(6, 19):                                        # la pièce d'or
        for v in range(15, 27):
            e = math.hypot(u - 12, v - 20.5)
            if e <= 4.4: r.met(u, v, -1, "yellow_concrete" if e > 3.3 else "honeycomb_block")
    for v in range(18, 24): r.met(12, v, -1, "white_concrete")
    # la grande salle
    for v in range(2, 16):
        for w in range(6, 25):
            for u in range(1, 24):
                if not (u in (1, 23) or w in (6, 24)): r.met(u, v, w, "air") if v < 14 else None; continue
                k = (w - 6) if u in (1, 23) else (u - 12); pil = u in (1, 23) and w in (6, 24) or k % 6 == 0 and u in (1, 23) or w == 24 and abs(k) % 5 == 1
                r.met(u, v, w, "quartz_pillar[axis=y]" if pil and v not in (2, 13) else "chiseled_quartz_block" if pil else MARBRE)
    r.boite(1, 23, 14, 15, 7, 24, "smooth_quartz"); r.murs(0, 24, 15, 15, 7, 25, "smooth_quartz_slab[type=top,waterlogged=false]"); r.murs(1, 23, 16, 16, 7, 24, ROSE)
    for w in (8, 14, 20):
        for u in (1, 23): fenetre_cote(r, u, 5, w, 3, 6, "pink_stained_glass_pane")
    # la coupole
    C, D = 12, 16
    for v in range(14, 20): r.disque(C, D, 8.6, v, "smooth_quartz" if v != 19 else "chiseled_quartz_block", 7.4 if v > 13 else -1)
    r.disque(C, D, 7.4, 14, "air"); r.disque(C, D, 7.4, 15, "air")
    for v in (17, 18):
        for i in range(12):
            a = math.tau * i / 12; r.met(C + 8 * math.sin(a), v, D + 8 * math.cos(a), "pink_stained_glass")
    for v in range(0, 11):
        q = 9.1 * math.sqrt(max(0, 1 - (v / 10.2) ** 2)); s = 9.1 * math.sqrt(max(0, 1 - ((v + 1) / 10.2) ** 2))
        for a in range(-10, 11):
            for b in range(-10, 11):
                e = math.hypot(a, b)
                if e <= q and e > min(s, q - 1) - .6:
                    t = (math.atan2(b, a) / math.tau * 8 + .5) % 1 - .5
                    r.met(C + a, 20 + v, D + b, "smooth_quartz" if abs(t) * math.tau / 8 * e < .6 and v < 10 else ROSE)
    r.disque(C, D, 2.3, 30, "smooth_quartz")
    for v in range(31, 34):
        for a, b in ((-1, -1), (1, -1), (-1, 1), (1, 1)): r.met(C + a, v, D + b, "quartz_pillar[axis=y]")
    r.met(C, 31, D, "sea_lantern"); r.boite(C - 1, C + 1, 34, 34, D - 1, D + 1, ROSE); r.met(C, 35, D, OR); r.met(C, 36, D, OR); r.met(C, 37, D, "end_rod[facing=up]")
    # l'entrée et l'intérieur
    for v in range(2, 9):
        for u in range(10, 15):
            if v <= 7 - (abs(u - 12) == 2): r.met(u, v, 6, "air")
    for u in (9, 15): r.boite(u, u, 2, 8, 6, 6, "pink_concrete")
    r.boite(9, 15, 9, 9, 6, 6, "pink_concrete")
    r.disque(C, D, 7.4, 1, lambda: "smooth_quartz")
    for a in range(-10, 11):
        for b in range(-8, 8):
            e = math.hypot(a, b); r.met(C + a, 1, D + b, "pink_concrete" if 6 < e <= 7 else "yellow_concrete" if e < 1.5 else ("smooth_quartz" if (a + b) % 2 else "polished_diorite"))
    for w in range(6, 12): r.boite(11, 13, 2, 2, w, w, "pink_carpet")
    r.boite(8, 16, 2, 2, 19, 22, "cherry_planks"); r.boite(8, 16, 2, 2, 18, 18, "cherry_stairs[facing=@b,half=bottom]")
    r.boite(11, 13, 3, 3, 20, 20, "cherry_planks"); r.met(12, 4, 20, "lectern[facing=@f,has_book=false,powered=false]"); r.met(11, 4, 20, "bell[attachment=floor,facing=@f,powered=false]")
    r.boite(9, 15, 4, 11, 23, 23, "pink_wool"); r.boite(10, 14, 5, 10, 23, 23, "white_wool"); 
    for v in range(5, 11):
        for u in range(10, 15):
            if math.hypot(u - 12, v - 7.5) <= 2.6: r.met(u, v, 23, "yellow_wool" if u != 12 or v in (5, 10) else "white_wool")
    for u, v, w in ((5, 7, 10), (19, 7, 10), (5, 7, 18), (19, 7, 18), (12, 6, 14), (12, 11, 8), (12, 7, 20)): r.met(u, v, w, "light[level=15,waterlogged=false]")
    for w in (12, 14, 16):
        for u in (5, 6, 7, 8, 9, 15, 16, 17, 18, 19): r.met(u, 2, w, "cherry_stairs[facing=@f,half=bottom]")
    for w in (9, 13, 17, 21):                                      # les vitrines
        for u in (3, 21): r.met(u, 2, w, "chiseled_quartz_block"); r.met(u, 3, w, "glass"); r.met(u, 4, w, "smooth_quartz_slab[type=bottom,waterlogged=false]")
    for v in range(16, 30): r.met(C, v, D, "iron_chain[axis=y,waterlogged=false]")
    for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1), (2, 0), (-2, 0), (0, 2), (0, -2)): r.met(C + a, 15, D + b, "sea_lantern" if abs(a) + abs(b) == 2 else "smooth_quartz")
    r.met(C, 15, D, "sea_lantern")
    for u in (4, 20):
        for w in (8, 22): r.met(u, 13, w, "sea_lantern")


# ================================================================================================ les coffres (bleu clair)
def coffres(m, sol):
    r = Repere(m, 42, 301, 171, "W", 7)                           # u : z de 171 à 193 ; w : x de 42 à 58
    L, P, B = 22, 16, 10
    r.boite(-1, L + 1, 0, 34, -2, P + 2, "air"); r.boite(0, L, -4, -1, 0, P, PIERRE)
    planche = lambda v: "light_blue_concrete" if v % 3 == 0 else "light_blue_wool"
    fer = lambda u: u in (0, 1, L - 1, L)
    for v in range(0, B + 1):                                     # la caisse
        for w in range(P + 1):
            for u in range(L + 1):
                if u in (0, L) or w in (0, P):
                    cadre = v in (0, B) or (u in (0, L) and w in (0, P)); b = planche(v)
                    if fer(u) and w in (0, P) or u in (0, L) and w in (0, 1, P - 1, P): b = "yellow_concrete" if v <= 2 or v >= B - 1 else "dark_oak_planks"
                    elif cadre: b = "dark_oak_planks"
                    r.met(u, v, w, b)
                elif v == B: r.met(u, v, w, "dark_oak_planks")
    for u in (6, 16):                                             # les sangles
        for v in range(0, B + 1): r.met(u, v, 0, "dark_oak_planks"); r.met(u, v, P, "dark_oak_planks")
    th = math.radians(33); co, si = math.cos(th), math.sin(th); hw, hv = P + .5, B + .5       # le couvercle, entrouvert
    for w in range(-6, P + 14):
        for v in range(B + 1, B + 32):
            a, b = w - hw, v - hv; wl, vl = hw + a * co - b * si, a * si + b * co            # retour au couvercle fermé
            q = (wl - P / 2) / (P / 2 + .5); 
            if abs(q) > 1 or vl < -.2: continue
            H = 7.6 * math.sqrt(1 - q * q) + 1.4
            if vl > H: continue
            for u in range(L + 1):
                paroi = vl > H - 1.7 or wl < 1.2 or wl > P - 1.2 or u in (0, L)
                if not paroi: continue
                bord = vl < 1.2
                r.met(u, v, w, "yellow_concrete" if fer(u) and (bord or vl > H - 1.7 and abs(q) < .25) else "dark_oak_planks" if fer(u) or bord or u in (6, 16) else CIEL)
    for u in range(1, L):                                         # le trésor
        for w in range(1, P):
            d = 1 - max(abs(u - 11) / 11.5, abs(w - 7) / 9) ** 2; t = B + round(4.2 * max(0, d) + bruit(u, w, 2.5, 4) * 1.8)
            for v in range(B, t + 1): 
                if r.lit(u, v, w) in ("air", "dark_oak_planks"): r.met(u, v, w, ("yellow_concrete", "yellow_concrete", "yellow_concrete", "honeycomb_block", "ochre_froglight[axis=y]", "shroomlight", "yellow_wool") if r.r.random() > .10 else ("light_blue_stained_glass", "purple_stained_glass", "lime_stained_glass", "pink_stained_glass"))
    for u in range(8, 15):                                        # la serrure
        for v in range(5, 13):
            q = abs(u - 11)
            if q <= 2 or v in range(6, 12): r.met(u, v, -1, "yellow_concrete" if q < 3 else "honeycomb_block")
    for u, v in ((10, 10), (11, 10), (12, 10), (10, 9), (11, 9), (12, 9), (11, 8), (11, 7), (11, 6)): r.met(u, v, -1, "black_concrete")
    for v in range(0, 4): r.boite(10, 12, v, v, -1, 0, "air")
    for v in range(0, 5): r.met(9, v, -1, "dark_oak_planks"); r.met(13, v, -1, "dark_oak_planks")
    for u in range(9, 14): r.met(u, 4, -1, "dark_oak_planks")
    for u in (9, 13): r.met(u, 3, -2, "lantern[hanging=true,waterlogged=false]"); r.met(u, 4, -2, "dark_oak_slab[type=bottom,waterlogged=false]")
    # la salle des coffres
    r.boite(1, L - 1, -1, -1, 1, P - 1, lambda: "polished_andesite"); r.boite(1, L - 1, 0, B - 1, 1, P - 1, "air")
    for u in range(1, L):
        for w in range(1, P):
            if (u + w) % 4 == 0: r.met(u, -1, w, "smooth_quartz")
    r.boite(10, 12, 0, 0, 0, 9, "light_blue_carpet")
    for (u, w, sens), c in zip(((2, 5, "@r"), (4, 13, "@f"), (11, 13, "@f"), (18, 13, "@f"), (20, 5, "@l")), ("white", "lime", "light_blue", "purple", "orange")):
        r.boite(u - 1, u + 1, 0, 0, w - 1, w + 1, "polished_deepslate"); r.met(u, 1, w, f"{c}_concrete"); r.met(u, 2, w, f"chest[facing={sens},type=single,waterlogged=false]")
        a, b = {"@r": (-1, 0), "@l": (1, 0), "@f": (0, 1)}[sens]
        for k in (-1, 0, 1):
            for v in range(1, 7): r.met(u + a + (k if a == 0 else 0), v, w + b + (k if b == 0 else 0), f"{c}_wool" if k == 0 or v < 6 else "polished_deepslate")
        for q in ((-1, -1), (1, -1), (-1, 1), (1, 1)): 
            if r.lit(u + q[0], 1, w + q[1]) == "air": r.met(u + q[0], 1, w + q[1], "lantern[hanging=false,waterlogged=false]")
    for u in (5, 11, 17):
        for w in (4, 10): r.met(u, B - 1, w, "sea_lantern")


# ================================================================================================ l'artisanat (bleu foncé)
def artisanat(m, sol):
    r = Repere(m, -23, 300, 181, "S", 9)                          # u : x de -23 à -3 ; w : z de 181 à 168
    L, P = 20, 13
    r.boite(-1, L + 1, 0, 34, -1, P + 1, "air"); r.boite(0, L, -4, -1, 0, P, PIERRE); r.boite(1, L - 1, -1, -1, 0, P - 1, ("stone_bricks", "andesite", "polished_andesite"))
    for w in range(P + 1):
        for u in range(L + 1):
            if not (u in (0, L) or w in (0, P)): continue
            pot = u in (0, L) and w in (0, P) or w in (0, P) and u % 5 == 0 or u in (0, L) and w in (6, 7) and 0
            for v in range(0, 8):
                if w == 0: b = POUTRE if pot else "dark_oak_log[axis=@u]" if v == 7 else "air"      # la façade est ouverte sur la cour
                else: b = POUTRE if pot else PIERRE if v < 4 else "dark_oak_log[axis=" + ("@w" if u in (0, L) else "@u") + "]" if v in (4, 7) else PLATRE
                if b != "air": r.met(u, v, w, b)
    for u in (5, 10, 15):
        for s in (-1, 1): r.met(u + s, 6, 0, f"dark_oak_stairs[facing={'@l' if s > 0 else '@r'},half=top]")
    for w in (4, 9):
        for u in (0, L): fenetre_cote(r, u, 5, w - 1, 3, 2)
    q = Repere(m, -23, 300, 181, "S", 9)
    q.o = (r.xz(L, 0)[0], 300, r.xz(L, 0)[1]); q.U, q.P = r.P, (-r.U[0], -r.U[1])                     # le toit : faîte parallèle à la façade
    q.j = {"@r": NOM[q.U], "@l": NOM[(-q.U[0], -q.U[1])], "@b": NOM[q.P], "@f": NOM[(-q.P[0], -q.P[1])], "@u": "x" if q.U[0] else "z", "@w": "x" if q.P[0] else "z"}
    F, prof = pignon(q, 0, P, 0, L, 8, 1.2, BLEU, "dark_oak_planks", "dark_oak_slab[type=bottom,waterlogged=false]")
    for u in (0, L):
        for w in range(P + 1):
            for v in range(8, prof(abs(w - P / 2) + 1)): r.met(u, v, w, POUTRE if w in (6, 7) else PLATRE)
    # la grande cheminée
    for v in range(-1, 31):
        e = 3 if v < 9 else 2; cu, cw = 5, 9
        for a in range(-e, e + 1):
            for b in range(-e, e + 1):
                bordure = max(abs(a), abs(b)) == e
                r.met(cu + a, v, cw + b, (BLEU if v in (25, 26) else "polished_andesite" if v in (24, 27, 30) else PIERRE) if bordure else "air" if v > 1 else "stone_bricks")
    for a in range(-3, 4):
        for b in range(-3, 4):
            if max(abs(a), abs(b)) == 3: r.met(5 + a, 28, 9 + b, "polished_andesite"); r.met(5 + a, 9, 9 + b, "polished_andesite")
    r.boite(4, 6, 28, 28, 8, 10, "hay_block[axis=y]"); r.boite(4, 6, 29, 29, 8, 10, "campfire[facing=north,lit=true,signal_fire=true,waterlogged=false]")
    r.boite(4, 6, 1, 3, 6, 7, "air"); r.boite(4, 6, 0, 0, 6, 6, "polished_andesite"); r.boite(4, 6, 1, 1, 7, 7, "campfire[facing=@f,lit=true,signal_fire=false,waterlogged=false]"); r.boite(4, 6, 1, 3, 8, 8, "shroomlight")
    # les postes de travail
    r.met(9, 0, 11, "blast_furnace[facing=@f,lit=true]"); r.met(10, 0, 11, "blast_furnace[facing=@f,lit=true]"); r.met(11, 0, 11, "furnace[facing=@f,lit=true]"); r.met(12, 0, 11, "smoker[facing=@f,lit=true]")
    for u in (9, 10, 11, 12): r.met(u, 0, 12, PIERRE); r.met(u, 1, 12, PIERRE); r.met(u, 1, 11, "stone_brick_slab[type=bottom,waterlogged=false]")
    r.met(5, 0, 3, "anvil[facing=@l]"); r.met(8, 0, 4, "smithing_table"); r.met(2, 0, 4, "grindstone[face=floor,facing=@f]"); r.met(8, 0, 7, "water_cauldron[level=3]")
    for u, b in ((14, "crafting_table"), (15, "crafting_table"), (16, "fletching_table"), (17, "cartography_table"), (18, "loom[facing=@f]")): r.met(u, 0, 12, b)
    for v in (1, 2): r.met(19, v - 1, 9, "barrel[facing=up,open=false]"); r.met(19, v - 1, 10, "barrel[facing=up,open=false]")
    r.met(19, 0, 8, "barrel[facing=up,open=false]"); r.met(13, 0, 5, "stonecutter[facing=@f]"); r.met(16, 0, 5, "crafting_table"); r.met(17, 0, 5, "crafting_table")
    for u, w in ((3, 3), (11, 9), (17, 9)): r.met(u, 4, w, "light[level=14,waterlogged=false]")
    for u in (3, 10, 17):
        r.met(u, 6, 5, "lantern[hanging=true,waterlogged=false]"); [r.met(u, v, 5, "iron_chain[axis=y,waterlogged=false]") for v in range(7, prof(1.5) - 0)]
    # l'enclume géante, au bord de la place
    x0, z0, y0 = 4, 175, 300; FER = ("gray_concrete", "gray_concrete", "polished_deepslate")       # sa longueur fait face à la place
    for a in range(-6, 7):
        for b in range(-4, 5):
            if max(abs(a) - 2, abs(b)) <= 4 and sol.h(x0 + a, z0 + b) > 0: m.mettre(x0 + a, y0, z0 + b, "polished_andesite" if max(abs(a) - 2, abs(b)) < 4 else "stone_brick_slab[type=bottom,waterlogged=false]") if x0 + a > -2 else None
    for y, lx, lz in ((0, 4, 2), (1, 4, 2), (2, 3, 1), (3, 2, 1), (4, 2, 1), (5, 5, 2), (6, 5, 2), (7, 5, 2)):
        for a in range(-lx, lx + 1):
            for b in range(-lz, lz + 1):
                if y >= 5 and a < -3 and (abs(b) > (1 if a == -4 else 0) or y == 5): continue
                m.mettre(x0 + a, y0 + y + 1, z0 + b, R.choice(FER) if y != 7 else "light_gray_concrete")
    # deux auvents dans la cour
    for x, z, quoi in ((-22, 189, "bois"), (-9, 189, "tissu")): auvent(m, x, 300, z, 7, 5, "blue_wool", "white_wool", quoi)


def auvent(m, x, y, z, l, p, c1, c2, quoi):
    """Un étal : quatre poteaux, une toile rayée, des marchandises. (x, z) est son coin nord-ouest."""
    for a in (0, l - 1):
        for b in (0, p - 1):
            for v in range(0, 4 if b else 5): m.mettre(x + a, y + v, z + b, "dark_oak_fence")
    for a in range(-1, l + 1):
        for b in range(-1, p + 1):
            v = 5 - (1 if b >= 2 else 0) - (1 if b >= p - 0 else 0); m.mettre(x + a, y + v - (1 if v == 3 else 0) + (1 if v == 3 else 0), z + b, c1 if a % 2 else c2)
    for a in range(1, l - 1):
        b = {"bois": "crafting_table" if a in (2, 4) else "stripped_spruce_log[axis=x]", "tissu": "loom[facing=north]" if a in (2, 4) else "barrel[facing=up,open=false]", "fruits": "barrel[facing=up,open=false]", "fleurs": "spruce_planks", "pain": "hay_block[axis=y]"}[quoi]
        m.mettre(x + a, y, z + p - 2, b)
        d = {"fruits": ("melon", "pumpkin", "melon"), "fleurs": ("potted_poppy", "potted_dandelion", "potted_cornflower", "potted_allium")}.get(quoi)
        if d: m.mettre(x + a, y + 1, z + p - 2, d[a % len(d)])
    lanterne(m, x + l // 2, y + 3 + (0), z + 1, True); m.mettre(x + l // 2, y + 4, z + 1, "dark_oak_fence")


# ================================================================================================ les maisons (sans couleur : elles laissent parler les quatre grands)
def maison(m, sol, x, z, face, l=9, p=8, h=5, g=0):
    """(x, z) : le coin avant gauche."""
    a = Repere(m, x, 0, z, face, g); xs, zs = zip(a.xz(0, 0), a.xz(l - 1, p - 1)); x0, x1, z0, z1 = min(xs), max(xs), min(zs), max(zs)
    hs = sorted(sol.h(i, j) for i in range(x0, x1 + 1) for j in range(z0, z1 + 1) if sol.h(i, j) > 0); y = hs[len(hs) // 2]
    def monter():
        r = Repere(m, x, y + 1, z, face, g); r.boite(-1, l, 0, 16, -1, p, "air"); r.boite(0, l - 1, -4, -1, 0, p - 1, PIERRE); r.boite(1, l - 2, -1, -1, 1, p - 2, "spruce_planks")
        for w in range(p):
            for u in range(l):
                if not (u in (0, l - 1) or w in (0, p - 1)): continue
                coin = u in (0, l - 1) and w in (0, p - 1); axe = "@w" if u in (0, l - 1) else "@u"
                for v in range(h): r.met(u, v, w, "spruce_log[axis=y]" if coin else PIERRE if v == 0 else f"spruce_log[axis={axe}]" if v == h - 1 else PLATRE)
        for u in (2, l - 3): r.met(u, 2, 0, "glass_pane"); r.met(u, 2, p - 1, "glass_pane"); r.met(u, 1, -1, "spruce_trapdoor[facing=@f,half=top,open=false,powered=false,waterlogged=false]"); r.met(u, 2, -1, ("potted_poppy", "potted_dandelion", "potted_cornflower"))
        for u in (0, l - 1): fenetre_cote(r, u, 2, p // 2 - 1, 2, 1)
        c = l // 2
        r.met(c, 0, 0, "spruce_door[facing=@b,half=lower,hinge=left,open=false,powered=false]"); r.met(c, 1, 0, "spruce_door[facing=@b,half=upper,hinge=left,open=false,powered=false]")
        r.met(c + 1, h - 2, -1, "lantern[hanging=true,waterlogged=false]")
        q = Repere(m, 0, 0, 0, "S", g); q.o = (r.xz(l - 1, 0)[0], y + 1, r.xz(l - 1, 0)[1]); q.U, q.P = r.P, (-r.U[0], -r.U[1])
        demi = p // 2 + 1                                         # toit de vraies marches, faîte parallèle à la façade
        for k in range(demi):
            for u in range(-1, l + 1):
                r.met(u, h - 1 + k + (0), -1 + k, "dark_oak_stairs[facing=@b,half=bottom]"); r.met(u, h - 1 + k, p - k, "dark_oak_stairs[facing=@f,half=bottom]")
                if k and 0 <= u < l and u not in (0, l - 1): r.met(u, h - 2 + k, -1 + k, "dark_oak_planks"); r.met(u, h - 2 + k, p - k, "dark_oak_planks")
            for u in (0, l - 1):
                for w in range(k, p - k): r.met(u, h - 1 + k, w, "spruce_log[axis=@w]" if k == 0 else PLATRE)
        if p % 2:
            for u in range(-1, l + 1): r.met(u, h - 1 + demi, p // 2, "dark_oak_slab[type=bottom,waterlogged=false]"); r.met(u, h - 2 + demi, p // 2, "dark_oak_planks")
        for v in range(0, h + demi + 1): r.met(l - 2, v, p - 2, PIERRE)
        r.met(l - 2, h + demi + 1, p - 2, "campfire[facing=north,lit=true,signal_fire=false,waterlogged=false]")
        r.met(1, 0, p - 2, "crafting_table"); r.met(2, 0, p - 2, "barrel[facing=up,open=false]"); r.met(l - 2, 0, p - 3, "furnace[facing=@l,lit=false]")
        r.met(1, 0, 2, "white_bed[facing=@b,part=head,occupied=false]"); r.met(1, 0, 1, "white_bed[facing=@b,part=foot,occupied=false]"); r.met(c, h - 2, p // 2, "lantern[hanging=true,waterlogged=false]")
        for v in range(h - 1, h + demi - 2 + p % 2): r.met(c, v, p // 2, "iron_chain[axis=y,waterlogged=false]")
        r.met(c, -1, -1, "stone_bricks"); r.met(c, 0, -1, "air"); r.met(c, 1, -1, "air")
    return (x0, x1, z0, z1, y), monter


# ================================================================================================ le dirigeable (turquoise et or) et la montgolfière (rouge et blanc)
def enveloppe(a, v, c, r):
    """La toile du dirigeable : turquoise, cerclée d'or, une bande blanche sur les flancs, le nez et la queue dorés."""
    if a in (10, 11) or a == 21 or a > 25: return "yellow_wool"
    if v < -r + 1.6 and c <= 1: return "brown_wool"
    return "white_wool" if abs(v) <= 1 else "cyan_wool"


def dirigeable(m):
    X, Z, Y = 24, 243, 301                                        # le pont est à la hauteur des deux quais
    for x in range(6, 43):
        s = (x - X) / 18; k = 1 - abs(s) ** (2.2 if s < 0 else 3.5)
        if k <= 0: continue
        for y in range(Y - 6, Y + 1):
            d = (Y - y) / 6.5; l = 4.6 * k ** .7 * math.sqrt(max(0, 1 - d * d)); fond = -6 * k ** .5
            if y - Y < fond: continue
            for z in range(Z - 5, Z + 6):
                e = abs(z - Z)
                if e <= l: m.mettre(x, y, z, "spruce_planks" if y == Y and e < l - .9 else "dark_oak_planks" if y in (Y, Y - 3) else "spruce_planks" if y > Y - 3 else "dark_oak_planks" if y == Y - 6 else "stripped_spruce_log[axis=x]")
    pont = {(x, z) for x in range(6, 43) for z in range(Z - 5, Z + 6) if base(m.lire(x, Y, z)) != "air"}
    quai = lambda x: 17 <= x <= 19 or 29 <= x <= 31
    for x, z in pont:
        if any((x + a, z + b) not in pont for a, b in DIR.values()) and not (quai(x) and z < Z): m.mettre(x, Y + 1, z, "dark_oak_fence")
    for x in list(range(17, 20)) + list(range(29, 32)):           # les passerelles
        for z in range(237, 241):
            if (x, z) not in pont: m.mettre(x, Y, z, "spruce_planks")
    for x in (16, 20, 28, 32):
        for z in (237, 238):
            if (x, z) not in pont: m.mettre(x, Y, z, "dark_oak_planks"); m.mettre(x, Y + 1, z, "dark_oak_fence")
    for x in range(33, 40):                                       # la cabine
        for z in range(Z - 3, Z + 4):
            if (x, z) not in pont: continue
            mur = x in (33, 39) or abs(z - Z) == 3 or (x, z + 1) not in pont or (x, z - 1) not in pont
            for y in range(Y + 1, Y + 5): m.mettre(x, y, z, "air" if not mur or x == 33 and z == Z and y < Y + 3 else "glass_pane" if y == Y + 2 and (x + z) % 2 else "spruce_planks")
            m.mettre(x, Y + 5, z, "dark_oak_slab[type=bottom,waterlogged=false]")
    m.mettre(36, Y + 4, Z, "lantern[hanging=true,waterlogged=false]")
    for y in range(Y + 1, Y + 3): m.mettre(12, y, Z, "dark_oak_fence")
    m.mettre(12, Y + 3, Z, "dark_oak_trapdoor[facing=east,half=bottom,open=true,powered=false,waterlogged=false]")
    for x, z in ((15, Z + 3), (22, Z + 3), (23, Z + 3), (26, Z + 3)): m.mettre(x, Y + 1, z, "barrel[facing=up,open=false]")
    for x in (10, 24): m.mettre(x, Y + 1, Z, "stripped_dark_oak_log[axis=y]"); lanterne(m, x, Y + 2, Z)
    C, A, B = Y + 19, 29, 9.3                                     # l'enveloppe
    f = lambda x: B * max(0, 1 - abs((x - X) / A) ** 2.4) ** .5
    for x in range(X - A - 1, X + A + 2):
        r, v1, v2 = f(x), f(x - 1), f(x + 1)
        if r <= 0: continue
        ri = min(r, v1, v2) - 1.05
        for y in range(C - 11, C + 12):
            for z in range(Z - 11, Z + 12):
                e = math.hypot(y - C, z - Z)
                if e > r + .3 or e < ri: continue
                t = math.atan2(z - Z, y - C) / math.tau * 12
                m.mettre(x, y, z, enveloppe(abs(x - X), y - C, abs(z - Z), r))
    for k in range(0, 9):                                         # les ailerons, à l'arrière
        for x in range(X + 17 + k // 2, X + 31 - (k > 6)):
            q = f(x) + k
            if k < 1: continue
            for a, b in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                m.mettre(x, round(C + a * q), round(Z + b * q), "yellow_wool" if k in (7, 8) or x == X + 30 else "cyan_wool") if q <= 11.5 + (x - X - 17) * .15 else None
    for x in (11, 17, 24, 31, 37):                                # les cordages
        for z in (Z - 4, Z + 4):
            zz = z
            while (x, zz) not in pont and zz != Z: zz += 1 if zz < Z else -1
            if quai(x) and z < Z: continue
            for y in range(Y + 2, C):
                if base(m.lire(x, y, zz)) != "air": break
                m.mettre(x, y, zz, "iron_chain[axis=y,waterlogged=false]")
    for s in (-1, 1):                                             # les hélices
        for a, b in ((0, 0), (1, 0), (2, 0), (-1, 0), (-2, 0), (0, 1), (0, 2), (0, -1), (0, -2)):
            if (a, b) == (0, 0): m.mettre(43, Y - 1, Z, "dark_oak_log[axis=x]"); m.mettre(44, Y - 1, Z, "stripped_dark_oak_log[axis=x]")
            else: m.mettre(44, Y - 1 + a, Z + b, "spruce_slab[type=double,waterlogged=false]" if abs(a) + abs(b) == 1 else "spruce_planks")


def portique(m, x0, x1, y, z):
    for x in (x0, x1):
        for v in range(0, 6): m.mettre(x, y + v, z, "dark_oak_log[axis=y]")
        lanterne(m, x, y + 6, z)
    for x in range(x0 + 1, x1): m.mettre(x, y + 5, z, "stripped_dark_oak_log[axis=x]"); m.mettre(x, y + 6, z, "dark_oak_slab[type=bottom,waterlogged=false]")


def montgolfiere(m):
    X, Z, Y = 71, 254, 306
    for a in range(-2, 3):
        for b in range(-2, 3):
            m.mettre(X + a, Y, Z + b, "spruce_planks"); m.mettre(X + a, Y - 1, Z + b, "stripped_spruce_log[axis=x]") if max(abs(a), abs(b)) < 2 else None
            if max(abs(a), abs(b)) == 2 and not (b == -2 and abs(a) < 2): m.mettre(X + a, Y + 1, Z + b, "stripped_oak_log[axis=" + ("x" if abs(b) == 2 else "z") + "]")
    for x in (X - 1, X, X + 1):
        for z in range(249, 252): m.mettre(x, Y, z, "spruce_planks")
    for x in (X - 2, X + 2):
        for z in (249, 250): m.mettre(x, Y, z, "dark_oak_planks"); m.mettre(x, Y + 1, z, "dark_oak_fence")
    for a in (-2, 2):
        for b in (-2, 2):
            for v in range(1, 9): m.mettre(X + a, Y + v, Z + b, "dark_oak_fence" if v < 3 else "iron_chain[axis=y,waterlogged=false]")
    m.mettre(X, Y + 7, Z, "campfire[facing=north,lit=true,signal_fire=false,waterlogged=false]"); m.mettre(X, Y + 6, Z, "iron_bars")
    for a, b in DIR.values(): m.mettre(X + a, Y + 6, Z + b, "iron_bars"); m.mettre(X + 2 * a, Y + 6, Z + 2 * b, "iron_bars")
    C, Q = Y + 21, 10.6
    def ray(y):
        d = y - C
        if d >= -4: return Q * math.sqrt(max(0, 1 - (d / Q) ** 2)) if d > 0 else Q * math.sqrt(1 - (d / (Q * 1.6)) ** 2)
        t = (d + 4) / -9; s = Q * math.sqrt(1 - (4 / (Q * 1.6)) ** 2); return s + (2.6 - s) * t
    for y in range(C - 13, C + 12):
        q, s = ray(y), min(ray(y - 1) if y > C - 13 else 99, ray(y + 1) if y < C + 11 else 0)
        for a in range(-12, 13):
            for b in range(-12, 13):
                e = math.hypot(a, b)
                if e > q + .3 or e < min(q, s) - .9 and y < C + 10: continue
                k = int((math.atan2(b, a) / math.tau * 12 + .5) % 12); m.mettre(X + a, y, Z + b, "brown_wool" if y <= C - 13 else "yellow_wool" if y in (C, C + 1) else "white_wool" if k % 2 == 0 else "red_wool")


# ================================================================================================ la place
def place(m, sol):
    x0, z0 = CENTRE
    for x in range(-24, 54):                                      # la place est plate, ses bords rejoignent le terrain
        for z in range(168, 236):
            n = sol.h(x, z)
            if n < 0: continue
            q = 0 if dans(x, z, PLACE) else ecart(x, z, PLACE + PLACE[:1])
            if q < 6 and n >= 297: t = min(1, max(0, q - 1) / 5); sol.pose_h(x, z, round(299 + (n - 299) * t * t * (3 - 2 * t)))
    for x in range(-20, 46):
        for z in range(172, 234):
            if not dans(x, z, PLACE) or sol.h(x, z) < 0: continue
            e, c = math.hypot(x - x0, z - z0), math.hypot(x - CRISTAL[0], z - CRISTAL[1])
            bord = not all(dans(x + a, z + b, PLACE) for a in (-1.6, 0, 1.6) for b in (-1.6, 0, 1.6))
            b = R.choice(PAVE)
            if bord: b = "stone_bricks"
            elif 5 < e <= 6.2 or 11.2 < e <= 12.2 or 18.4 < e <= 19.4 or 25.4 < e <= 26.4: b = "polished_andesite"
            elif e <= 5: b = "smooth_quartz" if e > 1.5 else "chiseled_quartz_block"
            sol.surface(x, z, b); sol.pris[x, z] = "place"
            if e < 7: sol.pose_h(x, z, 299)
            if c <= 8.2:
                sol.pose_h(x, z, 299); sol.surface(x, z, "polished_andesite" if c > 7.2 else "smooth_quartz")
    for x in range(-6, 11):
        for z in range(195, 212):
            c = math.hypot(x - CRISTAL[0], z - CRISTAL[1]); sol.pris.pop((x, z), None) if c <= 6.4 else None


def lignes(sol):
    """Un trait de couleur au sol mène de la place à chaque porte."""
    for c, pts in LIGNES.items():
        c = c.split("_2")[0]
        for x in range(-15, 60):
            for z in range(140, 230):
                if ecart(x, z, pts) <= .72 and sol.h(x, z) > 0 and sol.pris.get((x, z)) and math.hypot(x - CENTRE[0], z - CENTRE[1]) > 5: sol.surface(x, z, f"{c}_concrete")


def bassin(m, sol):
    X, Z = CRISTAL
    for x in range(X - 8, X + 9):
        for z in range(Z - 8, Z + 9):
            c = math.hypot(x - X, z - Z)
            if c <= 5.3 and c > 2.3: m.mettre(x, 299, z, "water[level=0]"); m.mettre(x, 298, z, "sea_lantern" if (x + z) % 4 == 0 else "prismarine"); m.mettre(x, 297, z, "stone")
            elif c <= 2.3: m.mettre(x, 299, z, "smooth_quartz")
            elif c <= 6.4: m.mettre(x, 300, z, "smooth_quartz_slab[type=bottom,waterlogged=false]")


def details(m, sol):
    # lampadaires et fanions le long des routes
    for pts, c, pas in ((AVENUE[2:], None, 14), (AXE_GUILDE, "purple", 10), (VERS_BALLON, "red", 12), (AVENUE[:2], None, 13), (RUELLE, None, 17), (RUELLE_EST, None, 17), (RUELLE_SUD, None, 14)):
        large = 4.6 if pts is not RUELLE and pts is not RUELLE_EST and pts is not RUELLE_SUD else 2.9
        for i, (a, b, ux, uz, t) in enumerate(marcher(pts, pas)):
            for s in (-1, 1) if c else ((-1, 1)[i % 2],): lampadaire(m, sol, round(a - uz * large * s), round(b + ux * large * s), c, (round(-uz * s), round(ux * s)) if abs(uz) != abs(ux) else (s, 0))
    for x, z, c, s in ((42, 138, "pink", (0, -1)), (42, 148, "pink", (0, 1)), (40, 176, "light_blue", (0, -1)), (40, 188, "light_blue", (0, 1)), (5, 183, "blue", (1, 0)), (5, 189, "blue", (1, 0)), (11, 222, "yellow", (-1, 0)), (25, 227, "yellow", (1, 0))): lampadaire(m, sol, x, z, c, s)
    for x, z in ((8, 214), (27, 212), (27, 194), (-12, 205), (40, 196), (19, 181), (8, 191)): lampadaire(m, sol, x, z)
    # étals, bancs, bacs à fleurs
    for x, z, q in ((21, 219, "fruits"), (4, 214, "fleurs"), (33, 218, "pain")): auvent(m, x, sol.h(x + 3, z + 2) + 1, z, 6, 5, "white_wool", "light_gray_wool", q)
    for x0, x1, z0, z1 in ((21, 27, 186, 188), (26, 28, 208, 209), (-10, -8, 199, 202), (30, 32, 189, 195)):      # massifs de fleurs, bas : on voit par-dessus
        for x in range(x0, x1 + 1):
            for z in range(z0, z1 + 1): m.mettre(x, 300, z, "grass_block[snowy=false]"); m.mettre(x, 301, z, R.choice(("poppy", "dandelion", "cornflower", "oxeye_daisy", "azure_bluet", "short_grass")))
        for x in range(x0 - 1, x1 + 2):
            for z, f in ((z0 - 1, "south"), (z1 + 1, "north")): m.mettre(x, 300, z, f"spruce_stairs[facing={f},half=bottom]") if x0 <= x <= x1 else m.mettre(x, 300, z, "stone_bricks")
        for z in range(z0, z1 + 1):
            for x, f in ((x0 - 1, "east"), (x1 + 1, "west")): m.mettre(x, 300, z, f"spruce_stairs[facing={f},half=bottom]")
    # garde-corps au bord du vide
    for (x, z), k in list(sol.pris.items()):
        if k not in ("place", "route", "bord") or z < 195 or (x, z) in sol.quais: continue
        if any((x + a, z + b) in sol.quais for a in (-1, 0, 1) for b in (-3, -2, -1, 0, 1, 2, 3)): continue
        h = sol.h(x, z)
        if any(sol.h(x + a, z + b) < h - 2 for a in (-1, 0, 1) for b in (-1, 0, 1)) and base(m.lire(x, h + 1, z)) in VIDE: m.mettre(x, h + 1, z, "oak_fence")
    # un champ de blé et un potager, près des maisons
    for x0, x1, z0, z1, c in ((0, 10, 104, 113, "wheat[age=7]"), (56, 66, 116, 123, "carrots[age=7]")):
        hs = [sol.h(x, z) for x in range(x0, x1 + 1) for z in range(z0, z1 + 1)]; y = max(set(hs), key=hs.count)
        for x in range(x0, x1 + 1):
            for z in range(z0, z1 + 1):
                h = sol.h(x, z)
                for v in range(min(h, y), max(h, y) + 4): m.mettre(x, v, z, "dirt" if v < y else "air")
                bord = x in (x0, x1) or z in (z0, z1); eau = (x - x0) == (x1 - x0) // 2 and not bord
                m.mettre(x, y, z, "spruce_log[axis=" + ("x" if z in (z0, z1) else "z") + "]" if bord else "water[level=0]" if eau else "farmland[moisture=7]")
                m.mettre(x, y - 1, z, "dirt")
                if not bord and not eau: m.mettre(x, y + 1, z, c)
                sol.pris[x, z] = "champ"


MAISONS = [(-13, 164, "E", 9, 8, 5), (-13, 149, "E", 9, 7, 5), (-13, 134, "E", 9, 8, 6), (45, 108, "S", 10, 8, 5), (60, 104, "S", 9, 7, 5), (76, 116, "W", 9, 8, 5), (12, 90, "S", 9, 7, 5), (72, 203, "W", 9, 8, 5)]
ARBRES = [(-24, 170, 1.1), (-3, 164, 1), (-3, 146, 1), (-3, 122, 1), (-22, 122, 1), (13, 118, 1.2), (20, 110, 1), (43, 120, 1.1), (52, 125, 1), (70, 126, 1.2), (80, 126, 1), (83, 140, 1.2), (43, 90, 1), (52, 96, 1), (70, 98, 1), (4, 153, 1), (26, 151, 1), (25, 171, 1.1), (44, 164, 1), (56, 163, 1.2), (63, 196, 1), (70, 199, 1.1), (50, 212, 1), (62, 217, 1.2), (80, 219, 1.1), (82, 205, 1), (78, 180, 1.2), (74, 165, 1), (82, 170, 1), (-31, 190, 1.1), (-28, 200, 1), (-33, 184, 1), (66, 232, 1), (84, 230, 1)]

TEXTES = [  # texte, couleur, (x, y, z), orientation, taille
    ("GUILDE", "#E3BFFF", (15.5, 310.9, 147.7), 0, 7), ("HÔTEL DES VENTES", "#FFB3D9", (44.9, 316.1, 143.5), 90, 6), ("COFFRES", "#A8E6FF", (39.9, 305.8, 182.5), 90, 6),
    ("ARTISANAT", "#B3C2FF", (-12.5, 308.0, 183.4), 0, 7), ("DIRIGEABLE", "#FFE066", (18.5, 304.9, 223.8), 180, 4), ("MONTGOLFIÈRE", "#FF9A8F", (71.5, 312.6, 250.5), 180, 5), ("PORTALRUSH", "#FFFFFF", (25.5, 311.6, 71.7), 180, 7)]


def batir(V, noms, y0=192, d=512, mur="pierre"):
    m = Monde(V, noms, y0, d); sol = Sol(m)
    for x, z in ((3, 128), (51, 191), (56, 165)): sol.raser(x, z)
    sol.plateau(0, 30, 122, 150, 301); sol.plateau(43, 73, 130, 157, 301, 8); sol.plateau(39, 60, 170, 194, 300, 7); sol.plateau(-22, 10, 167, 195, 299, 5)
    maisons = [maison(m, sol, *a, g=i) for i, a in enumerate(MAISONS)]
    for (x0, x1, z0, z1, y), _ in maisons: sol.plateau(x0, x1, z0, z1, y, 4)
    place(m, sol)
    for p in (RUELLE, RUELLE_EST, SENTIER, RUELLE_SUD): sol.route(p, 3, TERRE, None, "ruelle")
    for x in range(-24, 5):                                       # la cour des artisans
        for z in range(181, 197):
            if (sol.pris.get((x, z)) != "place") and sol.h(x, z) > 0: sol.surface(x, z, R.choice(("cobblestone", "andesite", "andesite", "stone_bricks", "polished_andesite", "packed_mud"))); sol.pris[x, z] = "cour"
    sol.route(AVENUE, 6, ROUTE, BORD); sol.route(AXE_GUILDE, 7, ROUTE, BORD); sol.route(TRAVERSE, 4, ROUTE, BORD); sol.route(VERS_COFFRES, 7, ROUTE, BORD); sol.route([(38, 184), (38, 200)], 3, ROUTE); sol.route(VERS_VENTES, 6, ROUTE, BORD); sol.route(VERS_BALLON, 4, ROUTE, BORD); sol.route(VERS_QUAI, 4, ROUTE, BORD); sol.route([(12, 187), (-1, 187)], 6, ROUTE)
    for x in range(4, 27):                                        # le parvis de la guilde
        for z in range(147, 153): sol.surface(x, z, R.choice(ROUTE)) if sol.h(x, z) > 0 and math.hypot((x - 15) / 11, (z - 147) / 6) < 1 else None
    lignes(sol)
    ville = MUR + [(125, 150), (105, 260), (-60, 260), (-60, 121)]
    sol.appliquer(lambda x, z, n: dans(x, z, ville) and ecart(x, z, MUR) > 2 and all(abs(sol.h(x + a, z + b) - n) <= 1 for a in (-2, 0, 2) for b in (-2, 0, 2)))
    if mur == "pierre": murailles.pierre(m, sol, MUR)
    elif mur == "racines": murailles.racines(m, sol, MUR)
    else: muraille(m, sol); grande_porte(m, sol)
    for f in (guilde, ventes, coffres, artisanat): f(m, sol)
    for (x0, x1, z0, z1, y), monter in maisons: monter()
    bassin(m, sol); details(m, sol)
    pris = {(x, z) for (x, y, z), b in m.W.items() if base(b) not in ("air", "grass_block", "dirt", "moss_block")} | set(sol.pris)
    for x, z, t in ARBRES:
        if not any((x + a, z + b) in pris for a in range(-2, 3) for b in range(-2, 3)) and sol.h(x, z) > 0: arbre(m, sol, x, z, t)
    dirigeable(m); montgolfiere(m); portique(m, 14, 22, 300, 224)
    for (x, z) in [(x, z) for x in range(-40, 118) for z in range(80, 245)]:       # herbes et fleurs, loin des routes
        h = sol.h(x, z)
        if h > 0 and dans(x, z, ville) and (x, z) not in pris and base(m.lire(x, h, z)) in ("grass_block", "moss_block") and base(m.lire(x, h + 1, z)) == "air" and R.random() < .22 * bruit(x, z, 5, 8):
            m.mettre(x, h + 1, z, R.choice(["short_grass"] * 7 + ["fern", "poppy", "dandelion", "oxeye_daisy"]))
    for p, b in list(m.W.items()):                                # la poudre de béton de la map tomberait si on creusait dessous
        x, y, z = p
        if b in VIDE or "slab" in b:
            c = m.lire(x, y + 1, z)
            if "concrete_powder" in c or c in ("sand", "gravel", "red_sand"): m.mettre(x, y + 1, z, "moss_block")
    raccords(m)
    return m, sol
