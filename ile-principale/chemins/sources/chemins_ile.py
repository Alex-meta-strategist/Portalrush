# Copie de chemins/chemins.py (les anciens chemins), réglée pour la hauteur du plateau du carnaval. Seuls Terrain, itineraire, profil, tracer et decorer servent ici.
"""Les chemins de campagne et le pont cassé de l'île principale, d'après le plan du créateur du 28 décembre.

Les tracés sont ses traits marron, reprojetés sur la carte ; le pont cassé est au milieu de son cercle rouge.
Coordonnées de la map : x vers l'est, z vers le sud, y = hauteur du bloc où l'on marche.
"""
import heapq, math, random
import numpy as np
from outils3d import *

R = random.Random(2812)
Y0, D = 200, 400                                                  # coin du relevé terrain_actuel.npz
# --- les tracés (x, z)
TRACES = {
    "foret": [(-129, -43), (-121, -42.5), (-111, -39), (-103, -38), (-90, -46), (-76, -55), (-62, -62), (-47, -62), (-30, -57), (-15, -54), (-2, -47), (9, -35), (14, -25)],
    "nord": [(51, -79), (49, -75), (45, -69), (37, -60), (27, -51), (19, -36), (14, -25)],
    "pont": [(14, -25), (17, -17), (17, 5), (15, 11), (17, 20), (21, 30), (24, 37)],
    "est": [(15, 12), (22, 6), (32, 0), (42, -1), (70, 0), (79, 6), (87, 21), (95, 19.5), (105, 17.5)],
    "tente": [(88, 21), (94, 28), (101, 36), (107, 37), (113, 36)],
    "ouest": [(-108, 82), (-99, 83), (-90, 85), (-70, 84), (-50, 83), (-47, 78), (-43, 75), (-39, 75)],
}
# les arrivées : (chemin, bout, demi-largeur de l'allée qu'il rejoint, matières de cette allée)
ARRIVEES = {("foret", 0): (2.6, ("cobblestone", "andesite", "stone_bricks", "mossy_cobblestone")), ("nord", 0): (3.0, ("cobblestone", "andesite", "stone", "mossy_cobblestone")),
            ("ouest", 0): (2.6, ("cobblestone", "andesite", "stone_bricks", "mossy_cobblestone")), ("est", -1): (2.6, ("coarse_dirt", "rooted_dirt", "packed_mud")), ("tente", -1): (2.2, ("coarse_dirt", "rooted_dirt", "packed_mud"))}
SURFACE = ("dirt_path",) * 11 + ("coarse_dirt",) * 4 + ("packed_mud",) * 3 + ("rooted_dirt",)
BORDURE = ("coarse_dirt", "coarse_dirt", "rooted_dirt", "dirt_path", "grass_block")
MACON = ("stone_bricks",) * 3 + ("mossy_stone_bricks",) * 3 + ("cracked_stone_bricks",) * 2 + ("cobblestone", "mossy_cobblestone")
ROCHE = ("cobblestone", "mossy_cobblestone", "mossy_cobblestone", "andesite", "stone")
PLANCHER = ("oak_planks",) * 4 + ("spruce_planks",) * 2
NATUREL = {"grass_block", "moss_block", "dirt", "coarse_dirt", "rooted_dirt", "packed_mud", "dirt_path", "green_concrete_powder", "cobblestone", "mossy_cobblestone", "stone", "andesite",
           "green_terracotta", "lime_terracotta", "clay", "tuff", "gravel"}
HERBE = re.compile(r"leaves|^short_|^tall_|^fern|flower|petals|bush|vine|carpet|poppy|dandelion|daisy|tulip|allium|bluet|lily|orchid|torch")
DUR = re.compile(r"log|wood|wart|fence|stem")
CROISEMENTS = ()                                                  # posé par chemins_carnaval.py
SANS_LANTERNE = lambda x, z: False
AXE, EST, OUEST = 75, -24, -38                                    # le pont : ligne z = 75, culées en x = -24 et x = -38
TABLIER = 300


class Terrain:
    def __init__(self, m):
        self.m = m; V, N = m.V, m.N
        sol = np.array([base(n) not in VIDE and not HERBE.search(n) and not DUR.search(n) for n in N])
        S = sol[V]; self.H = np.where(S.any(0), Y0 + S.shape[0] - 1 - np.argmax(S[::-1], 0), -1)
        dur = np.array([bool(DUR.search(n)) and "leaves" not in n for n in N]); i, j = np.indices(self.H.shape)
        self.tronc = np.zeros(self.H.shape, bool)
        for k in (1, 2, 3): self.tronc |= dur[V[np.clip(self.H + k - Y0, 0, V.shape[0] - 1), i, j]]
        eau = np.array(["water" in n for n in N]); self.eau = eau[V].any(0)
        nat = np.array([base(n) in NATUREL for n in N]); self.nat = nat[V[np.clip(self.H - Y0, 0, None), i, j]] & (self.H > 200)

    def h(self, x, z): return int(self.H[z + D, x + D])
    def libre(self, x, z): return bool(self.nat[z + D, x + D] and not self.eau[z + D, x + D] and not self.tronc[z + D, x + D])


def itineraire(t, pts):
    """Suit le trait au plus près, mais contourne les troncs, les rochers et les marches."""
    trait = lisser(pts, 2); x0, x1 = int(min(p[0] for p in pts)) - 10, int(max(p[0] for p in pts)) + 10; z0, z1 = int(min(p[1] for p in pts)) - 10, int(max(p[1] for p in pts)) + 10
    cout = {}
    def c(x, z):
        if (x, z) not in cout:
            e = ecart(x, z, trait); gene = sum(1 for a in range(-2, 3) for b in range(-2, 3) if t.tronc[z + b + D, x + a + D] or t.eau[z + b + D, x + a + D])
            cout[x, z] = 1 + (e / 2.2) ** 2 * .35 + gene * 1.2 if e < 9 and t.h(x, z) > 200 else 1e9
        return cout[x, z]
    a, b = tuple(map(round, pts[0])), tuple(map(round, pts[-1])); f, d, o = [(0, a)], {a: 0}, {a: None}
    while f:
        k, p = heapq.heappop(f)
        if p == b: break
        if k > d[p]: continue
        for u in (-1, 0, 1):
            for v in (-1, 0, 1):
                q = (p[0] + u, p[1] + v)
                if q == p or not (x0 <= q[0] <= x1 and z0 <= q[1] <= z1): continue
                n = k + math.hypot(u, v) * c(*q) + 3 * abs(t.h(*q) - t.h(*p)) ** 1.5
                if n < d.get(q, 1e8): d[q] = n; o[q] = p; heapq.heappush(f, (n, q))
    r = []; p = b
    while p: r.append(p); p = o[p]
    r = r[::-1]
    g = [tuple(np.mean(r[max(0, i - 3):i + 4], 0)) if 3 <= i < len(r) - 3 else r[i] for i in range(len(r))]   # on arrondit les angles
    return [(x, z) for x, z, *_ in marcher(g, 1.0)] + [b]


def profil(t, axe, impose):
    """La hauteur le long du chemin : pentes douces, jamais plus d'une marche tous les deux blocs."""
    h = [float(np.median([t.h(round(x) + a, round(z) + b) for a in (-1, 0, 1) for b in (-1, 0, 1)])) for x, z in axe]; n = len(h)
    s = [np.mean(h[max(0, i - 2):i + 3]) for i in range(n)]
    for i, v in impose(axe).items(): s[i] = v
    for _ in range(40):
        for i in range(1, n):
            e = s[i] - s[i - 1]
            if abs(e) > .5: k = (abs(e) - .5) / 2 * (1 if e > 0 else -1); s[i] -= k; s[i - 1] += k
    return [math.floor(v + .5) for v in s]


def tracer(m, t):
    sol, dist, niveau, axes, evase, dalle = {}, {}, {}, {}, {}, {}
    for nom, pts in TRACES.items():
        axe = itineraire(t, pts)
        def impose(a):
            r = {}
            for i, (x, z) in enumerate(a):
                for (px, pz) in CROISEMENTS:            # les croisements : tout le monde à la même hauteur
                    if math.hypot(x - px, z - pz) < 1.5: r[i] = t.h(px, pz)
            return r
        h = profil(t, axe, impose); axes[nom] = (axe, h)
        for i, ((x, z), y) in enumerate(zip(axe, h)):
            for a in range(-5, 6):
                for b in range(-5, 6):
                    p = (round(x) + a, round(z) + b); e = math.hypot(p[0] - x, p[1] - z)
                    if e < dist.get(p, 5):
                        dist[p] = e; niveau[p] = y; evase.pop(p, None)
                        for bout in (0, -1):                      # près d'une allée, le chemin s'élargit et se mêle à ses pierres
                            loin = i if bout == 0 else len(axe) - 1 - i
                            if (nom, bout) in ARRIVEES and loin < 9: evase[p] = (loin, *ARRIVEES[nom, bout])
    H = {}
    for p, e in dist.items():
        if not t.libre(*p) or dans_pont(*p): continue
        large = 1.55 + (bruit(p[0], p[1], 4, 3) - .5) * 1.1; n = t.h(*p)
        if p in evase: loin, l, _ = evase[p]; large = max(large, l + (1.6 - l) * loin / 9)
        d = max(0, e - large)
        marge = 0 if d == 0 else math.ceil(d * .8)                # à côté du chemin, le terrain rejoint le sien en pente
        v = max(niveau[p] - marge, min(niveau[p] + marge, n))
        if abs(n - niveau[p]) > 5: continue
        if d == 0: sol[p] = "chemin"
        elif d < .75 and bruit(p[0], p[1], 1.6, 9) > .42: sol[p] = "bord"
        elif v == n: continue
        else: sol[p] = "talus"
        H[p] = v
    for p, v in H.items():
        x, z = p; n = t.h(x, z)
        dessus = base(m.avant(x, n, z)); q = sol[p]
        b = R.choice(SURFACE) if q == "chemin" else R.choice(BORDURE) if q == "bord" else dessus if dessus in ("moss_block", "cobblestone", "mossy_cobblestone") else "grass_block"
        if q == "chemin" and p in evase and R.random() < .75 - evase[p][0] * .11: b = R.choice(evase[p][2])
        for y in range(v + 1, max(n, v) + (4 if q != "talus" else 2)):
            if base(m.avant(x, y, z)) not in VIDE and not DUR.search(base(m.avant(x, y, z))): m.mettre(x, y, z, "air")
        for y in range(min(n, v - 2), v): m.mettre(x, y, z, "dirt")
        m.mettre(x, v, z, "grass_block[snowy=false]" if b == "grass_block" else b)
    haut = lambda x, z: H.get((x, z), t.h(x, z))
    for (x, z), q in sol.items():                                 # une demi-marche à chaque montée : on marche sans sauter
        if q == "chemin" and any(sol.get((x + a, z + b)) == "chemin" and haut(x + a, z + b) == haut(x, z) + 1 for a, b in DIR.values()):
            m.mettre(x, haut(x, z), z, R.choice(("packed_mud", "coarse_dirt"))); m.mettre(x, haut(x, z) + 1, z, "mud_brick_slab[type=bottom,waterlogged=false]")
    return axes, sol, haut


def decorer(m, t, axes, sol, haut):
    """Des lanternes sur piquets, quelques bouts de clôture, des pierres et des fleurs : une campagne entretenue de loin."""
    pris = []
    def place(x, z, r=0): return all(t.libre(x + a, z + b) and (x + a, z + b) not in sol and not dans_pont(x + a, z + b) for a in range(-r, r + 1) for b in range(-r, r + 1)) and base(m.lire(x, haut(x, z) + 1, z)) in ("air", "short_grass", "fern")
    for nom, (axe, h) in axes.items():
        cote = 1
        for i in range(9, len(axe) - 5):
            (x, z), (a, b) = axe[i - 2], axe[i + 2]; l = math.hypot(a - x, b - z) or 1; ux, uz = (a - x) / l, (b - z) / l; x, z = axe[i]
            def a_cote(k, av=0): return round(x - uz * k * cote + ux * av), round(z + ux * k * cote + uz * av)
            if i % 23 == 9 and not SANS_LANTERNE(*axe[i]):
                p = next((a_cote(k) for k in (2.8, 3.3, 3.8, 4.3) if place(*a_cote(k)) and abs(haut(*a_cote(k)) - h[i]) <= 1), None)
                if p:
                    y = haut(*p); m.mettre(p[0], y + 1, p[1], "spruce_fence"); m.mettre(p[0], y + 2, p[1], "spruce_fence"); m.mettre(p[0], y + 3, p[1], "lantern[hanging=false,waterlogged=false]"); pris.append(p)
                cote = -cote
            elif i % 23 == 18:                                    # un bout de clôture
                ps = [a_cote(3.4, v) for v in range(-3, 4)]
                ps = [p for p in dict.fromkeys(ps) if place(*p) and haut(*p) == h[i]]
                if len(ps) >= 5:
                    for p in ps: m.mettre(p[0], h[i] + 1, p[1], "oak_fence")
            if i % 6 == 2:
                p = a_cote(R.uniform(2.8, 4.5))
                if place(*p): m.mettre(p[0], haut(*p) + 1, p[1], R.choice(("mossy_cobblestone", "cobblestone_slab[type=bottom,waterlogged=false]", "azalea", "poppy", "dandelion", "oxeye_daisy", "cornflower")) if base(m.lire(p[0], haut(*p), p[1])) in ("grass_block", "moss_block") else "cobblestone_slab[type=bottom,waterlogged=false]")
        for x, z in axe:
            for _ in range(2):
                p = (round(x + R.uniform(-5, 5)), round(z + R.uniform(-5, 5)))
                if place(*p) and base(m.lire(p[0], haut(*p), p[1])) in ("grass_block", "moss_block") and base(m.lire(p[0], haut(*p) + 1, p[1])) == "air" and R.random() < .5: m.mettre(p[0], haut(*p) + 1, p[1], R.choice(("short_grass", "short_grass", "short_grass", "fern")))
    return pris


# ================================================================================================ le pont cassé
def dans_pont(x, z): return -42 <= x <= -20 and AXE - 4 <= z <= AXE + 4


def falaise(m, t):
    """La rive ouest devient un à-pic : on ne remonte ni du ravin, ni de l'eau au pied du pont, ni par le rebord du vide."""
    creuse = []
    for z in range(52, 100):
        for x in range(-86, -25):
            h = t.h(x, z)
            if h < 290 or t.eau[z + D, x + D]: continue
            if z <= 70:                                           # au bord de l'eau : la berge monte droit
                if z >= 57 and x <= -33 and 296 <= h < 300 and any(t.eau[z + D, x + k + D] for k in (1, 2, 3)):
                    for y in range(h, 301): m.mettre(x, y, z, R.choice(ROCHE))
                continue
            bord = next((u for u in range(-50, -20) if t.h(u, z) < 300), -20) if z < 90 else -86
            if not (bord <= x <= bord + 8 and z < 90 or z >= 88 and -49 <= x < -36): continue
            fond = 293 if z < 88 else 295
            if fond < h < 300:
                for y in range(fond + 1, h + 6):
                    if m.avant(x, y, z) != "air": m.mettre(x, y, z, "air"); creuse.append((x, y, z))
                m.mettre(x, fond, z, R.choice(ROCHE))
            elif 291 < h <= fond: m.mettre(x, h, z, R.choice(ROCHE))
    for x in range(-54, -48):                                     # un éperon rocheux ferme la corniche au-dessus du vide
        for z in range(90, 100):
            h = t.h(x, z); e = abs(x + 51.5) + (bruit(x, z, 2, 6) - .5)
            if 285 < h < 300 and e < 2.4:
                for y in range(h, 301 + (e < 1.2)): m.mettre(x, y, z, R.choice(ROCHE))
    for x, y, z in creuse:                                        # la paroi mise à nu est en roche
        for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1), (0, -1, 0)):
            p = (x + a, y + b, z + c); n = base(m.lire(*p))
            if n in ("dirt", "red_wool", "green_concrete_powder") and y + b < 300: m.mettre(*p, R.choice(ROCHE))
    for z in range(57, 100):                                      # plus de laine rouge apparente sur la rive ouest
        for x in range(-60, -36):
            for y in range(292, 300):
                if base(m.lire(x, y, z)) == "red_wool" and any(m.lire(x + a, y + b, z + c) == "air" for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1), (0, 1, 0))): m.mettre(x, y, z, R.choice(ROCHE))


def pont_casse(m, t):
    lire, met = m.lire, m.mettre
    for x in range(-38, -20):                                     # les repères du créateur : deux émeraudes et une ligne de rondins
        for y in range(299, 306):
            if base(lire(x, y, AXE)) == "stripped_oak_log" or base(lire(x, y, AXE)) == "emerald_block" and y > t.h(x, AXE + 1): met(x, y, AXE, "air")
    if base(lire(-38, 301, 74)) == "emerald_block": met(-38, 301, 74, "air")
    def culee(x0, x1, dehors):
        for x in range(x0, x1 + 1):
            for z in range(AXE - 3, AXE + 4):
                for y in range(TABLIER + 1, TABLIER + 6):
                    if lire(x, y, z) != "air": met(x, y, z, "air")
                bas = TABLIER
                while bas > 288 and not (plein(m.avant(x, bas, z)) and t.h(x, z) >= bas and bas < TABLIER - 1): bas -= 1
                for y in range(bas - 1, TABLIER): met(x, y, z, R.choice(MACON))
                met(x, TABLIER, z, R.choice(PLANCHER) if abs(z - AXE) <= 2 else R.choice(MACON))
        for z in (AXE - 3, AXE + 3):                              # deux piles de pierre à l'entrée, une lanterne encore allumée
            met(dehors, TABLIER + 1, z, "stone_bricks"); met(dehors, TABLIER + 2, z, "mossy_stone_brick_wall")
        met(dehors, TABLIER + 3, AXE - 3, "lantern[hanging=false,waterlogged=false]")
    culee(EST, EST + 2, EST + 2); culee(OUEST - 2, OUEST, OUEST - 2)
    # les moignons du tablier : planches de longueurs inégales, poutres rompues, garde-corps arraché
    for cote, bord, longueurs in ((-1, EST, (3, 2, 3, 1, 2)), (1, OUEST, (1, 2, 1, 2, 1))):
        for w, l in zip(range(-2, 3), longueurs):
            for k in range(1, l + 1):
                x = bord + cote * k
                met(x, TABLIER, AXE + w, R.choice(PLANCHER) if k < l or w % 2 else "oak_slab[type=top,waterlogged=false]")
        for w in (-2, 2):
            for k in range(1, longueurs[w + 2] + 1): met(bord + cote * k, TABLIER - 1, AXE + w, "oak_log[axis=x]")
            for k in range(0, longueurs[w + 2]): met(bord + cote * k, TABLIER + 1, AXE + w, "oak_fence")
        x = bord + cote * longueurs[2]                            # une planche pend au bout d'une chaîne
        for y in (TABLIER - 1, TABLIER - 2): met(x, y, AXE, "iron_chain[axis=y,waterlogged=false]")
        met(x, TABLIER - 3, AXE, "oak_slab[type=top,waterlogged=false]")
    # une barrière en travers de chaque entrée, à moitié tombée
    for x, vide in ((EST + 1, 1), (OUEST - 1, -1)):
        for w in range(-2, 3):
            if w != vide: met(x, TABLIER + 1, AXE + w, "oak_fence")
    # la pile centrale, écroulée, et les débris dans le lit de la rivière ; rien ne dépasse 292 pour ne pas servir de marche
    for x in range(-33, -28):
        for z in range(AXE - 2, AXE + 3):
            e = math.hypot(x + 31, (z - AXE) * .8)
            for y in range(290, 291 + round(max(0, 2.2 - e))):
                if y <= 292 and y > t.h(x, z): met(x, y, z, R.choice(MACON))
    for x, z, axe, l in ((-32, 79, "x", 4), (-30, 83, "z", 4), (-33, 71, "x", 3), (-29, 78, "z", 3), (-31, 88, "x", 3)):
        for k in range(l):
            a, b = (x + k, z) if axe == "x" else (x, z + k); y = t.h(a, b) + 1
            if y <= 292 and base(lire(a, y, b)) == "air": met(a, y, b, f"oak_log[axis={axe}]")
    for _ in range(26):
        a, b = R.randint(-35, -27), R.randint(71, 92); y = t.h(a, b) + 1
        if y <= 291 and base(lire(a, y, b)) == "air" and not t.eau[b + D, a + D]: met(a, y, b, R.choice(("oak_slab[type=bottom,waterlogged=false]", "spruce_slab[type=bottom,waterlogged=false]", "cobblestone_slab[type=bottom,waterlogged=false]", "mossy_cobblestone")))


def raccord_est(m, t):
    """Quelques blocs de terre entre la culée est et le sentier qui descend de la ville."""
    for x in range(-21, -17):
        for z in range(AXE - 2, AXE + 3):
            if abs(z - AXE - .3) + (bruit(x, z, 2, 1) - .5) < 1.9 and t.h(x, z) in (299, 300, 301) and t.nat[z + D, x + D]:
                for y in range(301, 304):
                    if m.lire(x, y, z) != "air": m.mettre(x, y, z, "air")
                m.mettre(x, 300, z, R.choice(SURFACE)); m.mettre(x, 299, z, "dirt")


# ================================================================================================ l'eau
NIVEAU = 296                                                      # le dernier bloc d'eau du lac et des rivières
# chaque bras à sec : un point de départ, le seuil de roche qui retient l'eau au bord du vide, et l'échancrure par où elle tombe
BRAS = {"ouest": ((-31, 76), [(-44, 90), (-47, 94), (-48, 98), (-44, 101), (-38, 102), (-32, 101)], (-46.5, 100, 4.2)),
        "est": ((60, 12), [(80, 44), (79, 47), (79, 57), (78, 59)], (79, 49.5, 4))}


def eaux(m, t):
    """Remplit les deux lits à sec au niveau du lac ; au bout, l'eau passe un seuil de roche et tombe dans le vide."""
    total = {}
    for nom, (dep, seuil, (cx, cz, r)) in BRAS.items():
        mur = {}
        for x in range(int(min(p[0] for p in seuil)) - 2, int(max(p[0] for p in seuil)) + 3):
            for z in range(int(min(p[1] for p in seuil)) - 2, int(max(p[1] for p in seuil)) + 3):
                if ecart(x, z, seuil) <= 1.05 and t.h(x, z) > 200: mur[x, z] = NIVEAU - 1 if math.hypot(x - cx, z - cz) <= r else NIVEAU + 1 + (bruit(x, z, 2.5, 4) > .6)
        for (x, z), h in mur.items():
            fond = t.h(x, z)
            for y in range(min(fond, 292), h + 1):
                if base(m.lire(x, y, z)) in VIDE or y > fond - 2 and y <= h and base(m.lire(x, y, z)) in ("red_wool", "dirt"): m.mettre(x, y, z, R.choice(ROCHE))
        def ouvert(x, z): return base(m.lire(x, NIVEAU, z)) in VIDE or HERBE.search(base(m.lire(x, NIVEAU, z)))
        vu, f = {dep}, [dep]
        while f:
            x, z = f.pop()
            if mur.get((x, z), 999) < NIVEAU:                     # l'échancrure : un seul bloc d'eau, et on s'arrête là
                m.mettre(x, NIVEAU, z, "water[level=0]"); continue
            y = NIVEAU
            while y > 270:
                b = m.lire(x, y, z); n = base(b)
                if n in VIDE or HERBE.search(n): m.mettre(x, y, z, "water[level=0]")
                elif "waterlogged" in b: m.mettre(x, y, z, avec(b, waterlogged=True))
                elif n != "water" and y < t.h(x, z) + 1: break
                y -= 1
            for a, b in DIR.values():
                q = (x + a, z + b)
                if q not in vu and t.h(*q) > 0 and ouvert(*q): vu.add(q); f.append(q)
        total[nom] = vu
        if len(vu) > 1500: raise SystemExit(f"{nom} : l'eau s'échappe ({len(vu)} colonnes)")
    return total


def batir(V, noms):
    m = Monde(V, noms, Y0, D); t = Terrain(m)
    axes, sol, haut = tracer(m, t); pris = decorer(m, t, axes, sol, haut)
    falaise(m, t); pont_casse(m, t); raccord_est(m, t)
    for x in (-42, -41):                                          # l'arrivée du chemin de l'ouest sur la culée
        for z in range(AXE - 1, AXE + 2): m.mettre(x, 300, z, R.choice(SURFACE)); [m.mettre(x, y, z, "air") for y in (301, 302, 303) if m.lire(x, y, z) != "air"]
    for (x, y, z), b in list(m.W.items()):                        # la poudre de béton tomberait si on creuse dessous
        if b in VIDE or "slab" in b:
            c = m.lire(x, y + 1, z)
            if "concrete_powder" in c or c in ("sand", "gravel", "red_sand"): m.mettre(x, y + 1, z, "moss_block")
    raccords(m); m.eaux = eaux(m, t)
    return m, t, axes
