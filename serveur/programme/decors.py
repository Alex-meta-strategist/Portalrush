"""Autour de chaque portail, un bout de terrain en vrais blocs : l'entrée du donjon et ses monuments, en miniature.

Une scène est dessinée vue de face : u vers la droite, d vers le joueur qui arrive (le portail est en d = 0), v vers le haut
(v = 0 : le pied du portail). Elle est ensuite tournée du bon côté, et son sol rejoint le relief de la map sur les bords.
Chaque scène a son contour (ZONE, dessiné par le créateur sur ses captures), sa route jusqu'au portail et des éléments espacés.
"""
import math, random, re

VEGETAL = re.compile(r"_log|_wood|_stem|leaves|short_|tall_|fern|flower|petals|bush|vine|carpet|sapling|azalea$|litter|snow$|torch|dandelion|poppy|tulip|glass|froglight")
ARBRE = re.compile(r"_log|_wood|_stem|leaves")
VIDE = {"air", "cave_air", "void_air", "light", "barrier"}
SENS = {(0, 1): 0, (-1, 0): 1, (0, -1): 2, (1, 0): 3}              # le devant regarde : sud, ouest, nord, est
TOURNER = ["north", "east", "south", "west"]


def lisse(a, b, x):
    t = min(1, max(0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def segment(u, d, a, b, c, e):
    """Distance d'un point au segment (a, b) - (c, e)."""
    l = (c - a) ** 2 + (e - b) ** 2; t = 0 if not l else min(1, max(0, ((u - a) * (c - a) + (d - b) * (e - b)) / l))
    return math.hypot(u - a - t * (c - a), d - b - t * (e - b))


class Scene:
    def __init__(self, ile, bloc, x, y, z, devant):
        """bloc(x, y, z) : le bloc de la map d'origine à cet endroit."""
        self.o, self.bloc, self.k = (x, y, z), bloc, SENS[devant]
        self.h, self.r, self.ile = {}, random.Random(ile), ile
        self.graine = self.r.randrange(1 << 20)
        self.blocs, self.nature = {}, {}
        plein = lambda b: b.split("[")[0] not in VIDE and not VEGETAL.search(b)
        self.couvert = any(plein(self.avant(0, v, 0)) for v in range(18, 37))      # le portail est sous une autre île

    # -- repères
    def monde(self, u, d):
        for _ in range(self.k): u, d = -d, u
        return self.o[0] + u, self.o[2] + d

    def avant(self, u, v, d):
        x, z = self.monde(u, d)
        return self.bloc(x, self.o[1] + v, z)

    def tourner(self, b):
        b = re.sub(r"(facing=)(\w+)", lambda m: m.group(1) + (TOURNER[(TOURNER.index(m.group(2)) + self.k) % 4] if m.group(2) in TOURNER else m.group(2)), b)
        return re.sub(r"axis=([xz])", lambda m: "axis=" + ("xz"[("xz".index(m.group(1)) + self.k) % 2]), b)

    def bruit(self, u, d, pas=4.0, n=0):
        """Un hasard doux entre 0 et 1, toujours le même pour la même île."""
        def p(i, j):
            t = (i * 374761393 + j * 668265263 + (self.graine + n) * 69069) & 0xFFFFFFFF
            t = ((t ^ t >> 13) * 1274126177) & 0xFFFFFFFF
            return ((t ^ t >> 16) & 0xFFFF) / 65535
        a, b = u / pas, d / pas; i, j = math.floor(a), math.floor(b); s, t = lisse(0, 1, a - i), lisse(0, 1, b - j)
        return (p(i, j) * (1 - s) + p(i + 1, j) * s) * (1 - t) + (p(i, j + 1) * (1 - s) + p(i + 1, j + 1) * s) * t

    # -- le sol
    def naturel(self, u, d):
        """Hauteur du premier bloc libre au-dessus du vrai sol (None : le vide ou de l'eau)."""
        if (u, d) not in self.nature:
            r, haut = None, 36
            if self.couvert:                                             # on part de la hauteur du portail, pas du toit
                haut = next((v for v in range(5, 14) if self.avant(u, v, d).split("[")[0] in VIDE), -99)
            for v in range(haut, -22, -1):
                b = self.avant(u, v, d).split("[")[0]
                if b in VIDE or VEGETAL.search(b): continue
                r = None if b == "water" else v + 1
                break
            self.nature[u, d] = r
        return self.nature[u, d]

    def terrain(self, zone, route, relief, dessus, plateaux=(), dessous="dirt"):
        """zone : contour [(u, d)] ; route : ligne laissée libre ; relief(u, d, n) : hauteur voulue si le sol naturel est à n ;
        dessus(u, d, h) : bloc du sol (None : celui de la map) ; plateaux : [(u, d, rayon)] où le sol est mis à plat."""
        self.route, cotes = route, list(zip(zone, zone[1:] + zone[:1]))
        u0, u1, d0, d1 = min(p[0] for p in zone), max(p[0] for p in zone), min(p[1] for p in zone), max(p[1] for p in zone)
        nu, nd = range(math.floor(u0) - 2, math.ceil(u1) + 3), range(math.floor(d0) - 2, math.ceil(d1) + 3)
        troncs = {(u, d) for u in nu for d in nd if any("wood" in (b := self.avant(u, v, d)) or "_log" in b for v in range(-3, 5))}
        plats = [(u, d, r, self.naturel(u, d) or 0) for u, d, r in plateaux]
        for u in nu:
            for d in nd:
                n = self.naturel(u, d)
                if n is None: continue
                portail = u * u + d * d <= 26
                loin = min(segment(u, d, *a, *b) for a, b in cotes); dedans = False
                for (a, b), (c, e) in cotes:
                    if (b > d) != (e > d) and u < (c - a) * (d - b) / (e - b) + a: dedans = not dedans
                loin = (loin if dedans else -loin) + (self.bruit(u, d, 4, 1) - .5) * 5
                if loin <= 0 and not portail: continue
                if any((u + a, d + b) in troncs for a in (-1, 0, 1) for b in (-1, 0, 1)): continue
                t = relief(u, d, n)
                for a, b, r, h in plats:
                    q = math.hypot(u - a, d - b)
                    if q < r + 4: t += (h - t) * lisse(r + 4, r, q)
                w = 1 if portail else lisse(0, 5, loin)
                h = 0 if portail else round(n + (t - n) * w)
                if not portail and n < -3: h = min(h, n + 1)             # le long d'une falaise, on suit la falaise
                self.h[u, d] = h
                for v in range(min(h, n) - 1, max(h, n) + 1):
                    if v >= h: self.blocs[u, v, d] = "air"
                    elif v < h - 1: self.blocs[u, v, d] = dessous
                for v in range(h, h + 14):                               # les herbes et fleurs d'avant, et le diamant
                    b = self.avant(u, v, d).split("[")[0]
                    if b not in VIDE and VEGETAL.search(b) and not ARBRE.search(b): self.blocs[u, v, d] = "air"
                b = dessus(u, d, h) if w > .25 + .5 * self.bruit(u, d, 2, 6) else None
                if b: self.blocs[u, h - 1, d] = b
                elif h != n: self.blocs[u, h - 1, d] = "grass_block"

    def sol(self, u, d): return self.h.get((round(u), round(d)))

    # -- poser
    def ecart(self, u, d):
        """Distance à la route."""
        return min(segment(u, d, *a, *b) for a, b in zip(self.route, self.route[1:]))

    def libre(self, u, d):
        """La route et le portail restent dégagés."""
        return u * u + d * d > 30 and self.ecart(u, d) > 2.4

    def mettre(self, u, v, d, b, force=False):
        u, v, d = round(u), round(v), round(d)
        if not (force or self.libre(u, d) or v >= 6 and u * u + d * d > 30): return
        n = self.h.get((u, d), self.naturel(u, d))
        if (u, d) in self.h or v >= (99 if n is None else n): self.blocs[u, v, d] = b

    def colonne(self, u, d, haut, *b, force=False):
        """Une pile de blocs posée au sol, qui descend jusqu'à la terre."""
        s = self.sol(u, d)
        if s is not None:
            for v in range(s, haut): self.mettre(u, v, d, self.au(*b), force)

    def au(self, *b): return self.r.choice(b)

    def rocher(self, u, d, r, blocs, aplati=.8):
        s = self.sol(u, d)
        if s is None: return
        for a in range(-math.ceil(r), math.ceil(r) + 1):
            for c in range(-math.ceil(r), math.ceil(r) + 1):
                for v in range(-1, math.ceil(r * 2)):
                    e = ((a / r) ** 2 + (c / r) ** 2 + ((v - r * .35) / (r * aplati)) ** 2) + (self.bruit(u + a * 3, d + c * 3 + v * 5, 2, 7) - .5) * .7
                    if e <= 1: self.mettre(u + a, s + v, d + c, self.au(*blocs))

    def semer(self, blocs, chance, sur=("grass_block", "moss_block"), n=3):
        for (u, d), h in list(self.h.items()):
            if self.blocs.get((u, h, d), "air") != "air" or self.dernier(u, h - 1, d) not in sur or u * u + d * d <= 30: continue
            if self.r.random() < chance * 2 * self.bruit(u, d, 3, n):
                b = self.au(*blocs)
                if b == "rose_bush":
                    if self.blocs.get((u, h + 1, d), "air") == "air" and self.libre(u, d):
                        self.blocs[u, h, d], self.blocs[u, h + 1, d] = "rose_bush[half=lower]", "rose_bush[half=upper]"
                else: self.blocs[u, h, d] = b

    def dernier(self, u, v, d): return (self.blocs.get((u, v, d)) or self.avant(u, v, d)).split("[")[0]

    def ligne(self, pts, b, force=False):
        for (a, c), (e, f) in zip(pts, pts[1:]):
            n = max(abs(e - a), abs(f - c)) or 1
            for i in range(n + 1):
                u, d = round(a + (e - a) * i / n), round(c + (f - c) * i / n); s = self.sol(u, d)
                if s is not None: self.mettre(u, s, d, b, force)

    def barrieres(self):
        """Les barrières se touchent entre elles et touchent les blocs pleins."""
        for (u, v, d), b in list(self.blocs.items()):
            m = re.match(r"(\w+_fence)$", b)
            if not m: continue
            cotes = {}
            for nom, (a, c) in dict(north=(0, -1), east=(1, 0), south=(0, 1), west=(-1, 0)).items():
                w = self.blocs.get((u + a, v, d + c), "air").split("[")[0]
                cotes[TOURNER[(TOURNER.index(nom) + self.k) % 4]] = "true" if w.endswith(("_fence", "_planks", "_log")) else "false"
            self.blocs[u, v, d] = b + "[" + ",".join(f"{n}={x}" for n, x in sorted(cotes.items())) + "]"

    def resultat(self):
        """{(x, y, z) de la map: bloc}, seulement ce qui change."""
        self.barrieres()
        r = {}
        for (u, v, d), b in self.blocs.items():
            x, z = self.monde(u, d)
            b = self.tourner(b) if "_fence[" not in b else b
            if b != self.bloc(x, self.o[1] + v, z): r[x, self.o[1] + v, z] = b
        return r


# ------------------------------------------------------------------------------------------ Pierrâme : le camp des géants
FEU = "campfire[facing=south,lit=true,signal_fire=false,waterlogged=false]"
OS = "bone_block[axis=y]"
CLANS = {"rouge": (("brown_terracotta", "brown_terracotta", "packed_mud", "brown_wool"), "red_wool", "yellow_terracotta", "gray_wool", "red_carpet"),
         "bleu": (("light_gray_terracotta", "light_gray_terracotta", "light_gray_wool", "white_terracotta"), "blue_terracotta", "light_blue_wool", "white_wool", "blue_carpet")}


def pierrame(s):
    zone = [(-14, -9), (0, -12), (14, -8), (26, -6), (41, 1), (57, 5), (70, 8), (72, 22), (60, 29), (52, 40), (41, 47), (24, 51), (10, 53), (-3, 57),
            (-20, 62), (-38, 62), (-43, 59), (-56, 45), (-58, 39), (-63, 28), (-61, 13), (-44, 4), (-28, -1)]
    route = [(0, 0), (0, 9), (4, 20), (2, 34), (6, 46), (8, 56)]
    tipis = [(-20, 22, 9, (1, 0), "rouge"), (22, 10, 7, (-1, 0), "bleu"), (28, 36, 8, (-1, 0), "rouge"), (-46, 34, 6, (1, 0), "bleu"), (54, 17, 6, (-1, 0), "rouge"), (-43, 12, 5, (1, 0), "rouge")]
    sentiers = [((u + a * (r + 3), d + b * (r + 3)), min(route, key=lambda p: math.hypot(p[0] - u, p[1] - d))) for u, d, r, (a, b), _ in tipis]
    def dessus(u, d, h):
        e = s.ecart(u, d) + (s.bruit(u, d, 2, 4) - .5) * 1.8
        for a, b in sentiers: e = min(e, segment(u, d, *a, *b) + 1.1 + (s.bruit(u, d, 2, 4) - .5) * 1.6)
        for a, b, r, _, _ in tipis: e = min(e, max(0, math.hypot(u - a, d - b) - r) + (s.bruit(u, d, 2, 14) - .3) * 2)
        if e < 2.2: return s.au("packed_mud", "packed_mud", "rooted_dirt", "coarse_dirt", "dirt_path")
        if e < 3: return s.au("coarse_dirt", "rooted_dirt", "grass_block", "grass_block")
        b = s.bruit(u, d, 4.5, 5)
        return "moss_block" if b > .68 else "green_concrete_powder" if b > .62 else s.au("cobblestone", "mossy_cobblestone", "andesite") if b < .2 else "grass_block"
    s.terrain(zone, route, lambda u, d, n: n, dessus, [(u, d, r + 2) for u, d, r, _, _ in tipis] + [(12, 24, 3), (-8, 40, 3)])
    for t in tipis: tipi(s, *t)
    for d, u, h in ((44, 8, 12), (15, 7, 9)):                          # les portes en défenses au-dessus de la route
        c = min(route, key=lambda p: abs(p[1] - d))[0]
        for sens in (-1, 1): defense(s, c + sens * u, d, (-sens, 0), h, True)
    for u, d in ((-5, 9), (6, 9), (-2, 25), (9, 27), (-4, 36), (8, 37), (1, 52), (14, 51)): torche(s, u, d)
    foyer(s, 13, 24, 3); foyer(s, -9, 41, 3)
    for u, d, r in ((-30, 44, 2.4), (44, 34, 2.2), (-54, 24, 1.8), (10, -8, 2), (-12, -5, 1.6), (38, 24, 1.8), (62, 24, 2), (-4, 50, 1.4)):
        s.rocher(u, d, r, ("stone", "andesite", "andesite", "cobblestone", "mossy_cobblestone"))
    s.semer(["short_grass", "short_grass", "fern"], .14)


def tipi(s, u0, d0, r, porte, clan):
    """Un tipi des géants : peaux tendues entre de grands poteaux, bandes de couleur, défenses devant la porte."""
    base = s.sol(u0, d0)
    if base is None: return
    a, b = porte; peau, bande, liseré, bas, tapis = CLANS[clan]; H = round(r * 1.75); n = 12 if r > 6 else 10
    for i in range(-r - 1, r + 2):
        for j in range(-r - 1, r + 2):
            q = math.hypot(i, j); g = s.sol(u0 + i, d0 + j)
            if g is None: continue
            t = (math.atan2(j, i) / math.tau * n + .5) % 1 - .5; poteau = abs(t) * math.tau / n * q < .55; coin = round((math.atan2(j, i) / math.tau * n)) % 3 == 0
            for v in range(H + 1):
                ray = r * (1 - v / (H + 1.5)) + .3
                if q > ray: continue
                long, large = i * a + j * b, abs(i * b + j * a)
                if q > ray - 1.05:
                    if long > 0 and large <= (1.6 if r > 5 else 1.1) and v < r * .62: m = "air"
                    elif poteau and (ray > r * .45 or coin): m = "dark_oak_log[axis=y]"
                    else:
                        z = v / H
                        m = bas if v == 0 else liseré if .20 <= z < .27 or .46 <= z < .51 else bande if .27 <= z < .46 or z > .84 else s.au(*peau)
                else: m = "air"
                s.mettre(u0 + i, base + v, d0 + j, m)
            if q <= r + .3:
                for v in range(g, base): s.mettre(u0 + i, v, d0 + j, "coarse_dirt")
                s.mettre(u0 + i, base - 1, d0 + j, s.au("packed_mud", "packed_mud", "rooted_dirt"))
                if q < r - 1.5 and s.r.random() < .5: s.mettre(u0 + i, base, d0 + j, tapis)
    s.mettre(u0, base, d0, FEU if r > 5 else tapis)
    for v in range(H, H + 3): s.mettre(u0, base + v, d0, "dark_oak_log[axis=y]")
    for k in range(8):                                                 # le bouquet de poteaux
        i, j = round(math.cos(k * math.tau / 8) * 1.2), round(math.sin(k * math.tau / 8) * 1.2)
        s.mettre(u0 + i, base + H + 1, d0 + j, "dark_oak_log[axis=y]")
        if r > 5: s.mettre(u0 + i * (2 if k % 2 == 0 else 1), base + H + 2, d0 + j * (2 if k % 2 == 0 else 1), "dark_oak_log[axis=y]"); s.mettre(u0 + i * 2, base + H + 3, d0 + j * 2, "dark_oak_log[axis=y]") if k % 2 == 0 else None
    for c in (-1, 1):
        defense(s, u0 + a * (r + 1) + b * 3 * c, d0 + b * (r + 1) + a * 3 * c, (-b * c, -a * c), max(5, r - 1))
        torche(s, u0 + a * (r + 4) + b * 5 * c, d0 + b * (r + 4) + a * 5 * c)


def defense(s, u, d, vers, h, grosse=False):
    """Une défense plantée dans le sol, qui se courbe."""
    t = s.sol(u, d)
    if t is None: return
    a, b = vers
    for v in range(-1, h):
        z = v / h; e = -1.1 * math.sin(min(1, max(0, z) * 1.6) * math.pi) * (1.3 if h > 7 else .7) + max(0, z - .5) ** 1.6 * h * .95
        x, y = u + a * e, d + b * e
        s.mettre(x, t + v, y, OS, True)
        if grosse and z < .55:
            s.mettre(x - a, t + v, y - b, s.au(OS, OS, "calcite")); s.mettre(x + b, t + v, y + a, OS)
            if z < .3: s.mettre(x - a + b, t + v, y - b + a, OS)
        elif z < .3: s.mettre(x - a, t + v, y - b, OS)
    if grosse:
        for i, j in ((2, 0), (-2, 1), (0, 2), (1, -2)): s.mettre(u + i, s.sol(u + i, d + j) or t, d + j, s.au("cobblestone", "mossy_cobblestone", "red_terracotta"))


def torche(s, u, d):
    t = s.sol(u, d)
    if t is None or not s.libre(u, d): return
    for v in range(3): s.mettre(u, t + v, d, "dark_oak_log[axis=y]")
    s.mettre(u, t + 3, d, FEU)


def foyer(s, u, d, r):
    """Un cercle de pierres autour d'un feu, avec des troncs pour s'asseoir."""
    t = s.sol(u, d)
    if t is None: return
    for i in range(-r - 1, r + 2):
        for j in range(-r - 1, r + 2):
            q = math.hypot(i, j); g = s.sol(u + i, d + j)
            if g is None: continue
            if q < r + .6: s.mettre(u + i, g - 1, d + j, s.au("coarse_dirt", "gravel", "packed_mud", "cobblestone"))
            if r - .4 < q < r + .6 and (i + j) % 2: s.mettre(u + i, g, d + j, s.au("cobblestone_slab[type=bottom,waterlogged=false]", "andesite_slab[type=bottom,waterlogged=false]", "mossy_cobblestone"))
    s.mettre(u, t, d, FEU)
    for i in (-1, 0, 1):
        for c in (-1, 1): s.mettre(u + i, s.sol(u + i, d + c * (r + 2)) or t, d + c * (r + 2), "dark_oak_log[axis=x]")


# ------------------------------------------------------------------------------------------ Vallée des Golems : la vallée et ses monuments
NOIR = ("polished_deepslate", "polished_deepslate", "deepslate_bricks", "cracked_deepslate_bricks", "cobbled_deepslate")
GRIS = ("stone_bricks", "stone_bricks", "mossy_stone_bricks", "mossy_stone_bricks", "cracked_stone_bricks", "andesite")
LUEUR = "pearlescent_froglight[axis=y]"


def golems(s):
    zone = [(-12, -34), (-25, -29), (-39, -9), (-53, 9), (-60, 19), (-62, 33), (-57, 41), (-47, 48), (-42, 50), (-22, 49), (-1, 43), (4, 40), (14, 32), (24, 17), (23, 5), (17, -9), (8, -21)]
    route = [(0, 0), (0, 9), (-5, 17), (-10, 27), (-17, 38), (-22, 47)]
    lieux = dict(obelisque=(-27, 12, 8), pyramide=(-46, 28, 8), temple=(-34, -8, 7), golem=(15, 10, 5), anneau=(-12, -17, 5), petite=(-36, 43, 6), tete=(5, 26, 4))
    sentiers = [((-19, 12), (-3, 12)), ((-38, 28), (-10, 27)), ((-30, 40), (-17, 38)), ((-30, 3), (-28, 6)), ((-9, -11), (-6, -4))]
    def dessus(u, d, h):
        e = s.ecart(u, d) + (s.bruit(u, d, 2.5, 4) - .5) * 2.4
        for a, b in sentiers: e = min(e, segment(u, d, *a, *b) + 1.4 + (s.bruit(u, d, 2, 4) - .5) * 2)
        if e < 3.1: return s.au("andesite", "stone", "cobblestone", "mossy_cobblestone", "mossy_cobblestone", "polished_andesite")
        b = s.bruit(u, d, 4, 5)
        return "moss_block" if b > .55 else s.au("mossy_cobblestone", "tuff", "andesite", "cobblestone") if b < .24 else "grass_block"
    s.terrain(zone, route, lambda u, d, n: n + (1.8 * lisse(6, 13, s.ecart(u, d)) * s.bruit(u, d, 6, 2) if n > -2 else 0), dessus, list(lieux.values()))
    obelisque(s, *lieux["obelisque"][:2]); pyramide(s, *lieux["pyramide"][:2], 7, True); pyramide(s, *lieux["petite"][:2], 5, False)
    temple(s, *lieux["temple"][:2]); golem(s, 15, 10); anneau(s, -12, -17, 5); dolmen(s, -10, 27); tete(s, 5, 26)
    for u, d, h in ((-5, 8, 5), (6, 8, 3), (-12, 17, 2), (3, 19, 5), (-18, 31, 5), (-4, 33, 2), (-25, 41, 3), (-10, 41, 5)):
        t = s.sol(u, d)                                                 # les colonnes de l'allée
        if t is None or not s.libre(u, d): continue
        s.mettre(u, t - 1, d, "chiseled_stone_bricks")
        for v in range(h): s.mettre(u, t + v, d, "chiseled_stone_bricks" if v == h - 1 and h > 3 else s.au(*GRIS))
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if h > 3: s.mettre(u + a, t, d + b, "stone_brick_slab[type=bottom,waterlogged=false]")
        if h < 4: s.mettre(u + 1, t, d + 2, s.au(*GRIS)); s.mettre(u + 2, t, d + 2, s.au(*GRIS))
    for u, d, r in ((-50, 14, 2), (-20, 24, 1.6), (18, 22, 2), (-45, 40, 1.8), (-22, -20, 2), (9, -4, 1.3)): s.rocher(u, d, r, ("andesite", "stone", "tuff", "mossy_cobblestone"))
    s.semer(["short_grass", "short_grass", "fern", "moss_carpet"], .16)


def pave(s, u0, d0, demi, base, v0, v1, blocs, plein=True):
    for i in range(-demi, demi + 1):
        for j in range(-demi, demi + 1):
            if plein or max(abs(i), abs(j)) == demi:
                for v in range(v0, v1): s.mettre(u0 + i, base + v, d0 + j, s.au(*blocs))


def obelisque(s, u0, d0):
    """La Grande Pierre, avec ses glyphes de lumière et son sol gravé."""
    t = s.sol(u0, d0)
    if t is None: return
    for i in range(-8, 9):
        for j in range(-8, 9):
            q = max(abs(i), abs(j), (abs(i) + abs(j)) * .72)
            if q < 8 and s.sol(u0 + i, d0 + j) is not None:
                m = s.au("mossy_stone_bricks", "polished_tuff") if q > 7 else "chiseled_deepslate" if q > 6.2 else "purple_concrete" if q > 5.3 else LUEUR if (i * 7 + j * 3) % 5 in (0, 1) else s.au("polished_deepslate", "polished_tuff")
                for v in range(min(t, s.sol(u0 + i, d0 + j)) - 1, t): s.mettre(u0 + i, v, d0 + j, m if v == t - 1 else "cobbled_deepslate")
    etages = ((3, 0, 6), (3, 6, 7), (2, 7, 15), (2, 15, 19))
    for demi, a, b in etages: pave(s, u0, d0, demi, t, a, b, NOIR)
    glyphes = {0: ["#.#.#", "#.#.#", "#####", "..#..", "..#.."], 1: ["###", "#.#", "#.#", "###", ".#.", ".#."]}
    for f in range(4):
        for larg, g, haut, demi in ((2, glyphes[0], 5, 3), (1, glyphes[1], 14, 2)):
            for y, l in enumerate(g):
                for x, c in enumerate(l):
                    if c != "#": continue
                    a, b = x - larg, demi
                    for _ in range(f): a, b = -b, a
                    s.mettre(u0 + a, t + haut - y, d0 + b, LUEUR)
    pave(s, u0, d0, 3, t, 18, 19, ("calcite",))
    for k in range(3): pave(s, u0, d0, 2 - k, t, 19 + k, 20 + k, ("calcite", "smooth_quartz"))


def pyramide(s, u0, d0, demi, violette):
    """La Pyramide aux Serments (noire et violette), ou la petite, en pierre."""
    t = s.sol(u0, d0)
    if t is None: return
    m = NOIR + ("smooth_basalt",) if violette else ("polished_andesite", "stone_bricks", "mossy_cobblestone", "smooth_stone", "cobblestone")
    for k in range(-2, demi + 1):
        n = min(demi, demi - k)
        for i in range(-n, n + 1):
            for j in range(-n, n + 1):
                bord = max(abs(i), abs(j)) == n; c = min(abs(i), abs(j))
                b = s.au(*m)
                if violette and bord and (1 <= k <= demi - 2 and (c == max(1, n - 2) or c == max(0, n - 4) and k > 2) or k == demi - 1): b = s.au("purple_concrete", "purple_concrete", "amethyst_block")
                if not bord and k >= 0 and k < demi - 2 and n - max(abs(i), abs(j)) > 1 and violette is None: b = "air"
                s.mettre(u0 + i, t + k, d0 + j, b)
    for v in range(3):                                                  # l'entrée, face à la route
        for x in range(demi - 2, demi + 1):
            for j in (-1, 0, 1):
                if x <= demi - v + 1: s.mettre(u0 + x, t + v, d0 + j, "air" if j == 0 or v < 2 else s.au(*m))
    s.mettre(u0 + demi - 3, t, d0, LUEUR if violette else "sea_lantern")


def temple(s, u0, d0):
    """L'Atelier des Graveurs : trois étages, le milieu noir."""
    t = s.sol(u0, d0)
    if t is None: return
    pave(s, u0, d0, 6, t, -2, 4, GRIS); pave(s, u0, d0, 5, t, 4, 7, NOIR); pave(s, u0, d0, 3, t, 7, 10, GRIS); pave(s, u0, d0, 2, t, 10, 11, ("moss_block", "mossy_stone_bricks"))
    for f in range(4):
        def face(a, v, demi, b):
            i, j = a, demi
            for _ in range(f): i, j = -j, i
            s.mettre(u0 + i, t + v, d0 + j, b)
        for a in (-4, 4):
            for v in (1, 2): face(a, v, 6, "polished_deepslate")
        for a in (-3, 0, 3): face(a, 5, 5, LUEUR)
        for a in (-1, 1): face(a, 8, 3, LUEUR)
        for a in (-1, 0, 1):
            for v in (0, 1, 2): face(a, v, 6, "air" if a == 0 or v < 2 else "chiseled_stone_bricks"); face(a, v, 5, "polished_deepslate" if v else "air") if a == 0 else None
    for i, j in ((-6, -6), (6, -5), (-5, 6), (6, 6), (0, -6)): s.mettre(u0 + i, t + 4, d0 + j, "moss_carpet")


def golem(s, u0, d0):
    """Un golem de pierre debout, les yeux allumés."""
    t = s.sol(u0, d0)
    if t is None: return
    m = ("smooth_stone", "stone_bricks", "polished_andesite", "polished_andesite", "mossy_stone_bricks", "andesite")
    def bloc(u1, u2, v1, v2, d1, d2):
        for u in range(u1, u2 + 1):
            for v in range(v1, v2 + 1):
                for d in range(d1, d2 + 1): s.mettre(u0 + u, t + v, d0 + d, s.au(*m))
    bloc(-2, -1, -2, 2, -1, 0); bloc(1, 2, -2, 2, -1, 0)
    bloc(-2, 2, 3, 6, -1, 1); bloc(-3, 3, 5, 7, -1, 0)
    for c in (-1, 1):
        for v in range(1, 7): s.mettre(u0 + c * 4, t + v, d0, s.au(*m)); s.mettre(u0 + c * 4, t + v, d0 - 1, s.au(*m)) if v > 3 else s.mettre(u0 + c * 4, t + v, d0 + 1, s.au(*m))
        s.mettre(u0 + c * 4, t + 7, d0, "chiseled_stone_bricks"); s.mettre(u0 + c * 3, t + 8, d0 - 1, "moss_carpet")
    bloc(-1, 1, 8, 10, 0, 1)
    for c in (-1, 1): s.mettre(u0 + c, t + 9, d0 + 1, LUEUR)
    s.mettre(u0, t + 9, d0 + 1, "polished_andesite"); s.mettre(u0, t + 11, d0, "moss_carpet"); s.mettre(u0 + 1, t + 11, d0 + 1, "moss_carpet")
    s.mettre(u0, t + 5, d0 + 1, "chiseled_stone_bricks")


def tete(s, u0, d0):
    """Une tête de golem tombée, à moitié enterrée."""
    t = s.sol(u0, d0)
    if t is None: return
    for i in range(-2, 3):
        for v in range(-1, 4):
            for j in range(-2, 2):
                if (abs(i) == 2) + (v == 3) + (j in (-2,)) < 2: s.mettre(u0 + i, t + v + (i < 0), d0 + j, s.au("smooth_stone", "polished_andesite", "stone_bricks", "mossy_stone_bricks"))
    s.mettre(u0 - 1, t + 2, d0 + 2, LUEUR); s.mettre(u0 + 1, t + 1, d0 + 2, "polished_deepslate"); s.mettre(u0, t + 1, d0 + 2, "polished_andesite"); s.mettre(u0 - 1, t + 3, d0 + 2, "stone_bricks"); s.mettre(u0 + 1, t + 2, d0 + 2, "stone_bricks")
    for i in (-1, 0, 1): s.mettre(u0 + i, t + (i < 0), d0 + 2, "chiseled_stone_bricks" if i == 0 else "stone_bricks")
    s.mettre(u0, t + 4, d0, "moss_carpet")


def dolmen(s, u0, d0):
    """Le grand portique noir, au-dessus de la route."""
    t = s.sol(u0, d0)
    if t is None: return
    for c in (-1, 1):
        for i in range(3, 6):
            for j in range(-1, 2):
                g = s.sol(u0 + c * i, d0 + j)
                for v in range((t if g is None else min(g, t)) - 1, t + 9): s.mettre(u0 + c * i, v, d0 + j, s.au(*NOIR), v > t + 1)
        for v in (3, 4, 6): s.mettre(u0 + c * 4, t + v, d0 + 1, "purple_concrete" if v != 6 else LUEUR, True)
        s.mettre(u0 + c * 6, t, d0 + 1, "cobbled_deepslate")
    for i in range(-6, 7):
        for j in range(-1, 2):
            for v in range(9, 12): s.mettre(u0 + i, t + v, d0 + j, s.au(*NOIR), True)
    for i in (-4, -2, 0, 2, 4): s.mettre(u0 + i, t + 10, d0 + 1, "purple_concrete", True); s.mettre(u0 + i, t + 10, d0 - 1, "purple_concrete", True)
    for i in (-5, 1, 5): s.mettre(u0 + i, t + 12, d0, "moss_carpet", True)


def anneau(s, u0, d0, r):
    """L'anneau de pierre, dressé sur la butte derrière le portail."""
    t = s.sol(u0, d0)
    if t is None: return
    for i in range(-r - 1, r + 2):
        for v in range(-r - 1, r + 2):
            if r - .75 < math.hypot(i, v) < r + .8 and not (i > 1 and v > 3):
                for j in (0, 1): s.mettre(u0 + i, t + r - 1 + v, d0 + j, s.au(*GRIS))
    for i in (-2, 0, 2): s.mettre(u0 + i, t - 1, d0 + 2, "chiseled_stone_bricks")


# ------------------------------------------------------------------------------------------ Rosépine : le labyrinthe blanc et ses roses
BLANC = ("quartz_bricks", "quartz_bricks", "smooth_quartz", "calcite")
FEUILLES = "[distance=7,persistent=true,waterlogged=false]"


def rosepine(s):
    zone = [(-38, -21), (-20, -19), (0, -16), (16, -11), (25, -5), (30, 3), (32, 11), (31, 19), (28, 25), (24, 29), (13, 34), (8, 34), (-8, 31), (-19, 24), (-34, 10), (-39, 4), (-41, -1), (-41, -13)]
    route = [(0, 0), (0, 33)]
    #        rayon, hauteur, couleur, ouvertures (angle en degrés, 0 = devant, vers la droite)
    murs = [(10, 4, "blanc", (0, 110, 250)), (16, 3, "blanc", (0, 60, 160, 300)), (22, 3, "gris", (0, 85, 215, 275))]
    def dessus(u, d, h):
        q = math.hypot(u, d) + (s.bruit(u, d, 2, 4) - .5) * .8
        if q < 16.4:
            if abs(u) <= 1 and d > 5 and (u + d) % 4 == 0: return "pink_terracotta"
            return s.au("calcite", "polished_diorite", "polished_diorite", "smooth_quartz", "snow_block", "diorite")
        if q < 22.5 or s.ecart(u, d) + (s.bruit(u, d, 2, 4) - .5) * 1.4 < 2.6: return s.au("andesite", "polished_andesite", "stone_bricks", "mossy_cobblestone", "cobblestone", "calcite")
        return "moss_block" if s.bruit(u, d, 3.5, 5) > .42 else "grass_block"
    s.terrain(zone, route, lambda u, d, n: n if n < -1 else 0 if math.hypot(u, d) < 23 else n, dessus)
    for (u, d), h in list(s.h.items()):
        q, a = math.hypot(u, d), math.degrees(math.atan2(u, d)) % 360
        for r, haut, genre, portes in murs:
            if not r - .95 < q <= r + .75 or h < -1: continue
            if min(abs((a - p + 180) % 360 - 180) for p in portes) * math.pi / 180 * r < 2.6: continue
            k = int(math.radians(a) * r)
            for v in range(h, haut):
                if genre == "blanc": b = "smooth_quartz" if v == haut - 1 else "pink_terracotta" if (v == 1 and k % 6 < 4 or v == 2 and k % 6 in (0, 3)) and q > r - .1 else s.au(*BLANC)
                else: b = "moss_block" if v == haut - 1 and s.bruit(u, d, 2, 9) > .5 else s.au(*GRIS)
                s.mettre(u, v, d, b)
    for a in range(0, 360, 45):                                        # les colonnes de l'arène, posées sur le premier mur
        u, d = 10 * math.sin(math.radians(a + 22.5)), 10 * math.cos(math.radians(a + 22.5)); h = s.sol(u, d)
        if h is None or h < -1: continue
        for v in range(h, 8): s.mettre(u, v, d, "quartz_pillar[axis=y]")
        for i, j in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)): s.mettre(u + i, 8, d + j, "chiseled_quartz_block" if i == j == 0 else "smooth_quartz_slab[type=bottom,waterlogged=false]")
    for a, r1, r2 in ((35, 10, 16), (205, 10, 16), (330, 16, 22), (130, 16, 22), (240, 16, 22)):       # quelques murs en travers
        for k in range(r1 * 2 + 1, r2 * 2):
            u, d = k / 2 * math.sin(math.radians(a)), k / 2 * math.cos(math.radians(a)); h = s.sol(u, d)
            if h is not None and h >= -1:
                for v in range(h, 3): s.mettre(u, v, d, "smooth_quartz" if v == 2 else s.au(*BLANC)) if r1 < 16 else s.mettre(u, v, d, s.au(*GRIS))
    rose(s, -29, 3, 9); rose(s, 26, 12, 8); rose(s, -31, -13, 6)
    ronce(s, (13, 13), (19, 19)); ronce(s, (-19, 7), (-13, 2)); ronce(s, (-18, -12), (-24, -8)); ronce(s, (17, -3), (23, 4))
    cerisier(s, -14, 27 - 1); cerisier(s, 22, 24)
    for u, d, h in ((-7, 27, 9), (7, 28, 9), (-37, 2, 8), (-36, -7, 9), (-26, 14, 8), (-24, -17, 7), (28, 3, 7), (14, 30, 8), (28, 20, 7), (-20, 21, 7)): cypres(s, u, d, h)
    s.semer(["rose_bush"], .10, n=8)
    s.semer([f"pink_petals[facing={f},flower_amount={n}]" for f in TOURNER for n in (2, 3, 4, 4)], .34, n=9)
    s.semer(["short_grass", "fern"], .14)


def rose(s, u0, d0, h):
    """Une rose géante sur sa ronce."""
    t = s.sol(u0, d0)
    if t is None: return
    for v in range(-1, h):
        i, j = round(math.sin(v * .7) * 1.1), round(math.cos(v * .6) * .9) - 1
        for a, b in ((0, 0), (1, 0), (0, 1)) if v < h * .6 else ((0, 0),): s.mettre(u0 + i + a, t + v, d0 + j + b, "dark_oak_wood[axis=y]")
        if v > 1 and v % 2 == 0: s.mettre(u0 + i + s.au(-1, 2), t + v, d0 + j, "red_terracotta")
    for i, j in ((3, 1), (-3, 0), (1, -3), (0, 3)):                       # les racines
        for k in (1, 2, 3): x, z = u0 + round(i * k / 3), d0 + round(j * k / 3); g = s.sol(x, z); s.mettre(x, (t if g is None else g) + (k == 1), z, "dark_oak_wood[axis=y]")
    R = 3 if h > 7 else 2
    for i in range(-R - 1, R + 2):
        for j in range(-R - 1, R + 2):
            q = math.hypot(i, j)
            if q < R + .5: s.mettre(u0 + i, t + h, d0 + j, "red_wool")
            if R - .7 < q < R + 1.1 and (i + j) % 2 == 0: s.mettre(u0 + i, t + h + 1, d0 + j, "red_wool")
            if q < R - .4: s.mettre(u0 + i, t + h + 1, d0 + j, "pink_wool" if q > .8 else "red_wool")
    s.mettre(u0, t + h + 2, d0, "magenta_wool"); s.mettre(u0 + 1, t + h + 2, d0, "red_wool"); s.mettre(u0, t + h + 2, d0 - 1, "red_wool")


def ronce(s, a, b):
    """Une ronce qui passe par-dessus les murs, avec ses fleurs."""
    n = 12
    for k in range(n * 2 + 1):
        z = k / (2 * n); u, d = a[0] + (b[0] - a[0]) * z, a[1] + (b[1] - a[1]) * z; g = s.sol(u, d)
        if g is None: continue
        v = g + 6 * math.sin(math.pi * z)
        s.mettre(u, v, d, "dark_oak_wood[axis=y]"); s.mettre(u, v - 1, d, "dark_oak_wood[axis=y]") if z < .25 or z > .75 else None
        if k % 5 == 2: s.mettre(u, v + 1, d, s.au("red_wool", "red_terracotta", "pink_wool"))


def cypres(s, u, d, h):
    t = s.sol(u, d)
    if t is None or not s.libre(u, d) or any(ARBRE.search(s.avant(u + a, t + v, d + b)) for a in range(-2, 3) for b in range(-2, 3) for v in (1, 4)): return
    f = lambda: s.au(*["azalea_leaves"] * 5, "flowering_azalea_leaves") + FEUILLES
    s.mettre(u, t, d, "oak_wood[axis=y]")
    for v in range(1, h):
        s.mettre(u, t + v, d, f() if v > h - 3 else "oak_wood[axis=y]")
        if v < h - 1 - (h > 6):
            for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)): s.mettre(u + a, t + v, d + b, f())
        if 1 <= v <= h // 2 and h > 5:
            for a, b in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
                if s.r.random() < .65: s.mettre(u + a, t + v, d + b, f())


def cerisier(s, u, d):
    t = s.sol(u, d)
    if t is None or any(ARBRE.search(s.avant(u + a, t + v, d + b)) for a in (-3, 0, 3) for b in (-3, 0, 3) for v in (1, 5)): return
    for v in range(6): s.mettre(u + (v > 3), t + v, d, "cherry_log[axis=y]")
    for a in range(-4, 6):
        for b in range(-4, 5):
            for v in range(4, 9):
                e = ((a - .5) / 4.2) ** 2 + (b / 3.6) ** 2 + ((v - 6) / 2.3) ** 2 + (s.bruit(a * 2 + v, b * 2, 2, 11) - .5) * .5
                if e < 1 and s.blocs.get((u + a, t + v, d + b), "air") == "air": s.mettre(u + a, t + v, d + b, "cherry_leaves" + FEUILLES)


# ------------------------------------------------------------------------------------------ Gloutonnoir : la grande bouche et sa file d'attente
def gloutonnoir(s):
    zone = [(-22, -11), (-15, -14), (-8, -18), (-1, -20), (6, -19), (13, -17), (24, -10), (26, -7), (26, -3), (22, 4), (18, 9), (13, 14), (8, 17), (3, 20), (-4, 20), (-8, 17), (-13, 18), (-20, 16), (-22, 8), (-23, 0), (-24, -5)]
    route = [(0, 0), (0, 21)]
    rayon = lambda u, d: math.hypot(u / 13.5, (d + 2) / 12) * 13                      # la bouche : 27 blocs de large
    def relief(u, d, n):
        r = rayon(u, d)
        if r < 10.6: return 0
        if r < 13.6: return max(1, min(n, 2)) if s.ecart(u, d) > 3 else 0
        return n
    def dessus(u, d, h):
        r = rayon(u, d)
        if r < 10.8: return s.au("light_blue_concrete", "light_blue_wool", "cyan_concrete")
        if r < 13.6 and s.ecart(u, d) > 2.6: return s.au("light_blue_wool", "light_blue_wool", "light_blue_concrete", "cyan_wool")
        e = s.ecart(u, d) + (s.bruit(u, d, 2, 4) - .5) * 1.4
        if e < 2.6: return s.au("cobblestone", "stone", "andesite", "stone_bricks", "mossy_cobblestone")
        b = s.bruit(u, d, 3.5, 5)
        return "moss_block" if b > .66 else "green_concrete_powder" if b > .6 else "slime_block" if b < .06 else "grass_block"
    s.terrain(zone, route, relief, dessus)
    for (u, d), h in list(s.h.items()):                               # la salive autour du portail, avec un ponton devant
        r = rayon(u, d)
        if r < 10.8 and u * u + d * d > 26 and h == 0:
            if s.ecart(u, d) <= 2: s.blocs[u, -1, d] = s.au("oak_planks", "oak_planks", "spruce_planks"); s.blocs[u, -2, d] = "oak_log[axis=y]"; continue
            if all(s.h.get((u + a, d + b), -9) >= 0 for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                fond = 2 if r < 9.4 and u * u + d * d > 40 else 1
                for v in range(1, fond + 1): s.blocs[u, -v, d] = "water"
                s.blocs[u, -fond - 1, d] = "sea_lantern" if s.r.random() < .10 else s.au("light_blue_concrete", "cyan_concrete", "light_blue_wool")
    for (u, d), h in list(s.h.items()):                               # les gencives, jusqu'en bas
        r = rayon(u, d)
        if 9.8 < r < 13.6 and s.ecart(u, d) > 2.6:
            for v in range(-3, h):
                if s.blocs.get((u, v, d)) != "water": s.blocs[u, v, d] = s.au("light_blue_wool", "light_blue_concrete", "cyan_wool")
    for i in range(16):                                                # les dents, tout autour
        a = math.tau * (i + .5) / 16; u, d = 12.1 * 13.5 / 13 * math.sin(a), -2 + 12.1 * 12 / 13 * math.cos(a)
        if s.ecart(u, d) > 4: dent(s, round(u), round(d), 8 if d < -7 else 7 if d < 3 else 5)
    guichet(s, 8, 15); plongeoir(s, -13, 4)
    s.ligne([(-6, 13), (-6, 18), (-10, 18), (-10, 13), (-14, 13), (-14, 17), (-18, 17), (-18, 12)], "oak_fence")
    for u, d, r in ((21, -5, 1.8), (-20, -8, 1.6), (17, 7, 1.3)): s.rocher(u, d, r, ("stone", "andesite", "mossy_cobblestone"))
    s.semer(["short_grass", "short_grass", "fern"], .14)


def dent(s, u, d, h):
    t = s.sol(u, d)
    if t is None: return
    for a in range(-1, 2):
        for b in range(-1, 2):
            q = abs(a) + abs(b); haut = h if q == 0 else h - 2 if q == 1 else h // 2 - 1
            s.mettre(u + a, t, d + b, s.au("cyan_wool", "light_blue_wool"))
            for v in range(1, haut): s.mettre(u + a, t + v, d + b, s.au("calcite", "bone_block[axis=y]") if v < h * .35 else s.au("snow_block", "snow_block", "calcite"))


def guichet(s, u0, d0):
    """La cabane où l'on prend son ticket, avec son toit rayé."""
    t = s.sol(u0, d0)
    if t is None: return
    for a in range(-2, 3):
        for b in range(-2, 3):
            for v in range(min(t, s.sol(u0 + a, d0 + b) or t) - 1, t): s.mettre(u0 + a, v, d0 + b, "oak_planks")
            mur, coin = abs(a) == 2 or abs(b) == 2, abs(a) == 2 and abs(b) == 2
            for v in range(3): s.mettre(u0 + a, t + v, d0 + b, "oak_log[axis=y]" if coin else "air" if not mur or a == -2 and abs(b) < 2 and v == 1 else "oak_planks")
    for a in range(-3, 4):
        for b in range(-3, 4):
            for v in range(3, 6 - (abs(b) + 1) // 2 + 1):
                s.mettre(u0 + a, t + v, d0 + b, "white_wool" if a % 2 else "light_blue_wool")
    for b in (-1, 0, 1): s.mettre(u0 - 3, t + 1, d0 + b, "oak_slab[type=bottom,waterlogged=false]")
    s.mettre(u0, t + 2, d0, "sea_lantern")


def plongeoir(s, u0, d0):
    """Le plongeoir, au-dessus de la salive."""
    t = s.sol(u0 - 3, d0)
    if t is None: return
    for b in (-1, 1):
        for v in range(t, 8): s.mettre(u0 - 3, v, d0 + b, "oak_log[axis=y]")
    for v in range(t, 8): s.mettre(u0 - 4, v, d0, "ladder[facing=west,waterlogged=false]") if 0 else None
    for i in range(-4, 7):
        for b in (-1, 0, 1):
            if i < 1 or b == 0 or i < 3: s.mettre(u0 + i, 8, d0 + b, "oak_planks" if i < 5 else "oak_slab[type=bottom,waterlogged=false]", True)


# ------------------------------------------------------------------------------------------ Malenuit : le parvis du château
NUIT = ("deepslate_bricks", "deepslate_bricks", "deepslate_tiles", "cracked_deepslate_bricks", "polished_deepslate", "cobbled_deepslate")
TOIT = ("polished_blackstone_bricks", "polished_blackstone_bricks", "blackstone", "cracked_polished_blackstone_bricks")
VITRE = "red_stained_glass"
LAMPE = "lantern[hanging=false,waterlogged=false]"


MUR = ("stone_bricks", "stone_bricks", "stone_bricks", "cracked_stone_bricks", "andesite", "tuff_bricks")      # assez clair pour se voir dans l'ombre
ROCHE = ("stone", "stone", "andesite", "andesite", "tuff", "cobblestone")
SOMBRE = re.compile("deepslate|blackstone|basalt|tuff")


def malenuit(s):
    """Le château de l'île en plus petit, encastré dans la montagne : ravin et pont, parvis,
    rempart entre deux grosses tours avec le portail pour porte, et le donjon derrière, au fond de la grotte. Devant le ravin, le passage le long de la falaise reste libre."""
    s.couvert = True                                                   # la falaise penche au-dessus du château
    L, RAVIN, FOND = 18, (9, 14), -5
    zone = [(-20, -14), (0, -15), (20, -14), (24, 2), (25, 14), (18, 22), (6, 24), (-6, 24), (-18, 22), (-25, 14), (-24, 2)]
    route = [(0, 0), (0, 25)]
    plein = lambda b: bool(b) and b.split("[")[0] not in VIDE
    diamant = lambda b: bool(b) and bool(re.match(r"(red|white|purple)_stained_glass$|pearlescent_froglight", b))
    def voute(u, d):                                                   # la grotte où tient le château, aux bords irréguliers
        x = abs(u) / (L + (s.bruit(u, d, 5, 11) - .5) * 4)
        return 0 if x >= 1 or d < -12 else min(33 + round(s.bruit(u, d, 5, 13) * 3), round(12 + 23 * (1 - x ** 3) ** .5 + (s.bruit(u, d, 4, 12) - .5) * 4))
    roche = {(u, d) for u in range(-27, 28) for d in range(-16, 20) if s.naturel(u, d) is None or s.naturel(u, d) < -21}
    for c in roche: s.nature[c] = 0
    for u in range(-7, 8):                                             # sous le diamant, le sol est celui d'à côté
        for d in range(5, 20):
            if any(diamant(s.avant(u, v, d)) for v in range(-3, 20)): s.nature[u, d] = 0
    def dessus(u, d, h):
        e = s.ecart(u, d) + (s.bruit(u, d, 2, 4) - .5) * 1.2
        if e < 1.2 and d < 16: return s.au("red_nether_bricks", "red_nether_bricks", "nether_bricks")
        if d < RAVIN[0]: return s.au("polished_andesite", "stone_bricks", "andesite", "cracked_stone_bricks")
        if e < 2.8: return s.au("stone_bricks", "cobblestone", "andesite", "mossy_cobblestone")
        b = s.bruit(u, d, 4.5, 5)
        return "pale_moss_block" if b > .55 else s.au("podzol[snowy=false]", "podzol[snowy=false]", "coarse_dirt") if b > .33 else s.au("andesite", "coarse_dirt", "cobblestone")
    s.terrain(zone, route, lambda u, d, n: 0 if d < 16 else n, dessus, [(0, 0, 9)], "stone")
    for u, d in roche:                                                 # hors de la grotte, la roche ne bouge pas
        if not voute(u, d):
            for c in [c for c in s.blocs if c[0] == u and c[2] == d]: del s.blocs[c]
            s.h.pop((u, d), None)
    for u in range(-23, 24):
        for d in range(-12, 24):
            for v in range(0, voute(u, d) if d < 20 else 0):
                if plein(s.avant(u, v, d)): s.blocs[u, v, d] = "air"
            if d < 16 and voute(u, d):
                s.h[u, d] = 0; s.blocs[u, -1, d] = dessus(u, d, 0)
            for v in range(-1, 20):
                if diamant(s.avant(u, v, d)) and abs(u) < 8: s.blocs[u, v, d] = dessus(u, d, 0) if v < 0 else "air"
    vides = {(u, v, d) for u in range(-23, 24) for d in range(-12, 20) for v in range(0, voute(u, d))}
    for u, v, d in vides:                                              # la laine cachée dans la falaise ne doit pas se voir
        for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, -1)):
            p = (u + a, v + b, d + c)
            if p not in vides and p not in s.blocs and re.search("wool|dirt|glass|froglight", s.avant(*p) or ""): s.blocs[p] = s.au(*ROCHE)
    ravin(s, RAVIN, FOND)
    donjon(s)
    for c in (-1, 1):
        fleche(s, 7 * c, -8, 2, 23, (14,)); fleche(s, 13 * c, -1, 4, 15, (6,))
    rempart(s, -2)
    pont(s, RAVIN, FOND)
    epaule(s)
    for u, d, h in ((-11, 18, 7), (13, 19, 6), (-19, 17, 5)): arbre_mort(s, u, d, h)
    for u, d in ((8, 18), (11, 17), (-6, 19), (18, 17)): tombe(s, u, d)
    for u, d in ((-5, 20), (5, 20), (-5, 5), (5, 5)): lampadaire(s, u, d)
    s.semer(["dead_bush", "fern", "short_grass"], .10, ("podzol", "pale_moss_block", "coarse_dirt"))
    eclaircir(s)
    # Demande du créateur (2026-12-29) : pas de lumières sur la falaise à côté du château. Elles s'arrêtent à la grotte ;
    # plus loin, il reste seulement une faible lueur au ras du sol, pour voir où l'on marche.
    grotte = lambda u, v, d: abs(u) <= 20 and (v < 12 or d < 20 and v < voute(u, d) + 1) or abs(u) <= 8
    eclairer(s, grotte)
    eclairer_sol(s, 56, garde=lambda u, v, d: abs(u) <= 20)
    eclairer_sol(s, 56, assez=4, force=7, garde=lambda u, v, d: abs(u) > 20 and v < 4)


def eclaircir(s):
    """La falaise noire autour du château devient de la pierre grise, et se fond peu à peu dans la roche d'origine."""
    est = lambda p: (s.blocs.get(p) or s.avant(*p) or "").split("[")[0]
    for u in range(-66, 67):
        for d in range(-44, 30):
            loin = max(0, abs(u) - 36) / 30
            for v in range(-1, 40):
                if (u, v, d) in s.blocs or not SOMBRE.search(s.avant(u, v, d) or "") or s.bruit(u + v * .6, d - v * .6, 3, 41) < loin: continue
                if any(est((u + a, v + b, d + c)) in VIDE for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))): s.blocs[u, v, d] = s.au(*ROCHE)


def eclairer(s, garde=lambda u, v, d: True):
    """Lumières invisibles au maximum, tous les quatre blocs, partout où l'air touche un mur, un sol ou la voûte. Le joueur doit toujours bien voir."""
    libre = lambda u, v, d: (s.blocs.get((u, v, d)) or s.avant(u, v, d) or "x").split("[")[0] in VIDE
    for u in range(-68, 69, 4):
        for d in range(-46, 31, 4):
            for v in range(-3, 39, 4):
                if abs(u) <= 4 and abs(d) <= 3 and v < 10 or not garde(u, v, d) or not libre(u, v, d): continue      # pas dans le portail
                if any(not libre(u + a * k, v + b * k, d + c * k) for k in (2, 4) for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))): s.blocs[u, v, d] = "light[level=15,waterlogged=false]"


def ravin(s, bords, fond):
    """Un fossé profond de cinq blocs. À ses deux bouts, des marches pour en ressortir."""
    for u in range(-21, 22):
        for d in range(bords[0], bords[1] + 1):
            if s.sol(u, d) is None: continue
            f = min(0, fond + max(0, abs(u) - 16)) if bords[0] < d + round(s.bruit(u, d, 3, 21)) or d > bords[0] else 0
            if d == bords[1] and s.bruit(u, 0, 3, 22) > .6 and abs(u) > 3: continue      # la rive du passage est irrégulière
            for v in range(f, 0): s.blocs[u, v, d] = "air"
            s.h[u, d] = f; s.blocs[u, f - 1, d] = s.au("stone", "andesite", "cobblestone", "pale_moss_block")
            for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):            # ses parois
                for v in range(f, 0):
                    if (u + a, v, d + b) not in s.blocs and re.search("wool|dirt|grass|moss|powder", s.avant(u + a, v, d + b) or ""): s.blocs[u + a, v, d + b] = s.au(*ROCHE)
                    if (u + a, d + b) not in s.h or bords[0] <= d + b <= bords[1]: continue
                    s.blocs[u + a, v, d + b] = s.au(*MUR) if b < 0 else s.au(*ROCHE) if v < -1 else s.blocs.get((u + a, v, d + b), "stone")
    for u in (-13, -8, 8, 13): s.mettre(u, fond, bords[0] + 2, "red_candle[candles=4,lit=true,waterlogged=false]", True)


def epaule(s):
    """À droite, la falaise recule : un éperon de roche rattrape la grosse tour, qui sort ainsi de la montagne des deux côtés."""
    for u in range(14, 27):
        for d in range(-18, 3):
            t = s.sol(u, d)
            if t is None: t = s.naturel(u, d)
            if t is None or t < -3 or math.hypot(u - 13, d + 1) <= 4.5: continue
            haut = 31 * (1 - max(0, d + 7) / 9.5) * (1 - max(0, u - 18) / 8.5) + (s.bruit(u, d, 3, 31) - .5) * 9
            for v in range(t, round(haut)):
                if (s.blocs.get((u, v, d)) or s.avant(u, v, d) or "air").split("[")[0] in VIDE:
                    s.blocs[u, v, d] = s.au(*ROCHE)


def pont(s, bords, fond):
    """Le pont du château : deux arches, un tapis rouge, des parapets et leurs lanternes."""
    a, b = bords[0] - 1, bords[1] + 1
    for d in range(a, b + 1):
        for u in range(-3, 4):
            s.blocs[u, -1, d] = s.au("red_nether_bricks", "nether_bricks") if abs(u) < 2 else "stone_bricks" if abs(u) == 2 else "polished_andesite"
            for v in range(fond, -1):
                if d in bords or v == -2 and abs(d - sum(bords) / 2) > 1: s.blocs[u, v, d] = s.au(*MUR)
            if d in range(bords[0], bords[1] + 1): s.h[u, d] = 0
        for c in (-3, 3):
            s.blocs[c, 0, d] = "polished_deepslate" if d % 4 == 0 else "stone_brick_wall[east=none,north=low,south=low,up=true,waterlogged=false,west=none]"
            if d % 4 == 0: s.blocs[c, 1, d], s.blocs[c, 2, d] = "polished_deepslate", LAMPE


def rempart(s, d0):
    """Le mur d'enceinte, entre les deux grosses tours, percé de la grande porte."""
    for u in range(-10, 11):
        a = abs(u); porte = lambda v: a <= 3 and v < 8
        haut = 14 if a <= 5 else 8
        for d in (d0, d0 + 1, d0 + 2):
            if d == d0 + 2 and a not in (5, 9): continue            # les contreforts
            for v in range(haut + (1 if d < d0 + 2 else -1)):
                if porte(v): continue
                m = "polished_deepslate" if v in (0, haut) or a == 5 and v % 4 == 0 else s.au(*MUR)
                s.mettre(u, v, d, m, True)
            if d == d0 + 1:
                if u % 2 == 0: s.mettre(u, haut + 1, d, "polished_deepslate", True)
        if a in (7,):                                                  # les hautes fenêtres du rempart
            for v in range(2, 7): s.blocs[u, v, d0 + 1] = VITRE; s.blocs[u, v, d0] = "shroomlight"
    for u in range(-4, 5):                                             # derrière le portail, une salle sombre et ses vitraux
        for v in range(0, 10):
            for d in range(d0 - 4, d0): s.blocs[u, v, d] = s.au(*MUR) if abs(u) == 4 or v == 9 or d == d0 - 4 else "air"
        for v in range(2, 8):
            if abs(u) in (1, 3): s.blocs[u, v, d0 - 4], s.blocs[u, v, d0 - 5] = VITRE, "shroomlight"
    for u in range(-4, 5):                                             # le nom de l'île flotte ici : un panneau sombre et uni, rien ne brille derrière
        for v in range(10, 14): s.blocs[u, v, d0 + 1] = "polished_deepslate" if abs(u) == 4 or v in (10, 13) else "polished_blackstone"
    for c in (-1, 1): s.blocs[5 * c, 14, d0 + 2] = LAMPE


def donjon(s):
    """La grande façade, au-dessus du portail : pignon, rosace et hautes verrières allumées."""
    for u in range(-9, 10):
        a = abs(u); haut = 25 + round(max(0, 6 - a) * 1.2)
        for v in range(0, haut + 1):
            q = math.hypot(u, v - 22); m = "polished_deepslate" if v in (0, haut) or a == 9 and v % 5 == 0 else s.au(*MUR)
            if q < 4.4:
                m = "polished_deepslate" if q >= 3.5 or q < .8 else VITRE if a == 0 or v == 22 or a == abs(v - 22) or q > 2.4 and (a + v) % 2 else "polished_deepslate"
            elif a in (5, 6) and 9 <= v <= (17 if a == 5 else 16): m = VITRE
            s.mettre(u, v, -11, m, True)
            s.mettre(u, v, -12, "shroomlight" if m == VITRE else s.au(*MUR), True)
    s.mettre(0, 33, -11, "polished_deepslate", True)


def fleche(s, u0, d0, r, h, fenetres):
    """Une tour ronde aux grandes fenêtres rouges, coiffée d'une flèche très pointue."""
    pointe, large = round(r * 2.4) + 4, r > 2
    for i in range(-r - 2, r + 3):
        for j in range(-r - 2, r + 3):
            q = math.hypot(i, j); u, d = u0 + i, d0 + j
            if s.sol(u, d) is None and q <= r + .4: s.h[u, d] = 0
            if q <= r + .4:
                for v in range(min(0, s.sol(u, d)), h):
                    if q < r - 1.2 and 0 <= v < h - 1: continue
                    m = "polished_deepslate" if v in (0, h - 1, h - 9 if large else -9) else s.au(*MUR)
                    k = min(abs(i), abs(j))
                    for f in fenetres:
                        if k <= (1 if large else 0) and f - (0 if large else 3) <= v <= f + 6 - k:
                            m = VITRE if q >= r - .6 else "shroomlight" if q >= r - 1.6 else m
                    s.mettre(u, v, d, m, True)
            if q <= r + 1.4:
                s.mettre(u, h, d, "polished_deepslate", True)
                if large and q > r + .4 and (i + j) % 2 == 0: s.mettre(u, h + 1, d, "polished_deepslate", True)
            for v in range(1, pointe + 1):
                if q <= (r + .7) * (1 - v / (pointe + .5)) + .25: s.mettre(u, h + v, d, s.au(*TOIT), True)
    s.mettre(u0, h + pointe + 1, d0, "lightning_rod[facing=up,powered=false,waterlogged=false]", True)


def eclairer_sol(s, rayon, assez=11, force=15, garde=lambda u, v, d: True):
    """Le joueur doit toujours voir où il marche : sous la falaise, chaque endroit où l'on tient debout reçoit au moins `assez` de lumière.
    Ce sont des lumières invisibles : l'ambiance sombre vient des blocs et du décor, pas du manque de lumière."""
    FORCE, HAUTEUR, vus = force, range(-14, 13), {}
    TRANSPARENT = re.compile(r"air|light$|glass|_wall$|fence|lantern|candle|torch|carpet|slab|stairs|rod|chain|short_|tall_|fern|flower|bush|sapling|vine|lichen|petals|portal|bars|roots|campfire|leaves")
    def ouvert(p):                                                     # la lumière et le joueur y passent
        if p not in vus:
            u, v, d = p; b = (s.blocs.get(p) or s.avant(u, v, d)).split("[")[0]
            vus[p] = 0 if b in VIDE or b in ("short_grass", "fern", "dead_bush") else 1 if TRANSPARENT.search(b) else 2
        return vus[p]
    debout = []
    for u in range(-rayon, rayon + 1):
        for d in range(-rayon, rayon + 1):
            if u * u + d * d > rayon * rayon: continue
            toit = max((v for v in range(39, -15, -1) if ouvert((u, v, d)) == 2), default=None)
            if toit is None: continue
            debout += [(u, v, d) for v in HAUTEUR if v < toit and garde(u, v, d) and ouvert((u, v - 1, d)) == 2 and not ouvert((u, v, d)) and not ouvert((u, v + 1, d))]
    eclaire = set()
    for u, v, d in debout:
        if (u, v, d) in eclaire: continue
        for a, c in ((2, 2), (2, 0), (0, 2), (0, 0)):                  # un peu plus loin si possible : il en faut moins
            q = next(((u + a, v + h, d + c) for h in (2, 1, 0) if not any(ouvert((u + a, v + k, d + c)) for k in range(h + 1))), None)
            if q is None or abs(q[0]) <= 5 and abs(q[2]) <= 2 or s.blocs.get(q, "air").split("[")[0] not in VIDE: continue      # jamais dans le portail
            portee, bord = {q}, [q]
            for _ in range(FORCE - assez):
                bord = [n for x, y, z in bord for n in ((x + 1, y, z), (x - 1, y, z), (x, y + 1, z), (x, y - 1, z), (x, y, z + 1), (x, y, z - 1)) if n not in portee and ouvert(n) < 2 and not portee.add(n)]
            if (u, v, d) in portee: break
        else: continue
        s.blocs[q] = f"light[level={FORCE},waterlogged=false]"; eclaire |= portee


def arbre_mort(s, u0, d0, h):
    """Un arbre pâle et nu, comme sur la route du château."""
    t = s.sol(u0, d0)
    if t is None: return
    for v in range(h): s.mettre(u0, t + v, d0, "pale_oak_log[axis=y]")
    for k, (a, b) in enumerate(((1, 0), (-1, 0), (0, 1), (0, -1))):
        v = t + h - 1 - k % 3
        s.mettre(u0 + a, v, d0 + b, "pale_oak_log[axis=x]" if a else "pale_oak_log[axis=z]")
        s.mettre(u0 + 2 * a, v + 1, d0 + 2 * b, "pale_oak_log[axis=y]"); s.mettre(u0 + 2 * a, v + 2, d0 + 2 * b, "pale_oak_leaves[distance=1,persistent=true,waterlogged=false]")


def tombe(s, u, d):
    t = s.sol(u, d)
    if t is None or not s.libre(u, d): return
    for v in range(3): s.mettre(u, t + v, d, "polished_deepslate" if v == 1 else s.au("stone_bricks", "mossy_stone_bricks", "cobbled_deepslate"))
    for c in (-1, 1): s.mettre(u + c, t + 1, d, "stone_bricks")
    g = s.sol(u, d + 1)
    if g is not None: s.blocs[u, g - 1, d + 1] = "soul_soil"; s.mettre(u, g, d + 1, "red_candle[candles=2,lit=true,waterlogged=false]")


def lampadaire(s, u, d):
    t = s.sol(u, d)
    if t is None or not s.libre(u, d): return
    for v in range(3): s.mettre(u, t + v, d, "polished_blackstone_bricks" if v == 0 else "dark_oak_fence")
    s.mettre(u, t + 3, d, LAMPE)


# Autour de la porte noire, des pierres claires : on doit tout voir, même de nuit (demande du créateur).
SUIE = ("stone_bricks", "stone_bricks", "tuff_bricks", "polished_andesite", "cracked_stone_bricks", "stone_bricks")
PIERRE_G = ("polished_diorite", "polished_diorite", "calcite", "diorite")
SOIE = ("bone_block[axis=y]", "white_wool", "bone_block[axis=y]", "calcite")
AME = "sea_lantern"
SEUIL = 3                                                              # profondeur des battants, devant le portail


def battant_noir(u, v):
    """Le bloc de la porte noire à cet endroit, ou None hors de la porte : 11 de large, 14 de haut, arrondie en haut, une serrure dorée au milieu."""
    a = abs(u)
    if a > 5 or v < 0 or v > 13 or v > (13, 13, 13, 12, 11, 9)[a]: return None
    if a == 0 and v in (4, 5, 6): return "obsidian"                    # le trou de la serrure
    if a + abs(v - 6) in (2, 3) and a < 3 and v > 3 or (a == 1 and v in (3, 4)) or (a == 0 and v == 3): return "raw_gold_block"
    if v == 0 or a == 5 or v == (13, 13, 13, 12, 11, 9)[a]: return "polished_blackstone"
    if v == 9 or a == 0: return "blackstone"
    return "chiseled_polished_blackstone" if a in (2, 4) and v in (2, 11) or a == 4 and v == 6 else "black_concrete"


def porte_noire(x, y, z, devant):
    """Les colonnes des battants, du milieu vers les bords : [[(x, y, z, bloc)]]. regles.py les fait coulisser."""
    s = Scene.__new__(Scene); s.o, s.k = (x, y, z), SENS[devant]
    r = []
    for a in range(6):
        r.append([])
        for u in sorted({-a, a}):
            m, n = s.monde(u, SEUIL)
            r[-1] += [(m, y + v, n, b) for v in range(14) if (b := battant_noir(u, v))]
    return r


def clignombre(s):
    """Un immense portail noir au fond d'un creux de la falaise, entre deux gardiens de pierre aux yeux bandés, l'épée plantée devant eux."""
    s.couvert = True
    L = 19
    zone = [(-20, -8), (20, -8), (24, 4), (23, 13), (15, 21), (5, 24), (-5, 24), (-15, 21), (-23, 13), (-24, 4)]
    plein = lambda b: bool(b) and b.split("[")[0] not in VIDE
    diamant = lambda b: bool(b) and bool(re.match(r"(red|white|purple)_stained_glass$|pearlescent_froglight", b))
    def voute(u, d):
        x = abs(u) / (L + (s.bruit(u, d, 5, 11) - .5) * 4)
        return 0 if x >= 1 or d < -5 else round(11 + 15 * (1 - x ** 3) ** .5 + (s.bruit(u, d, 4, 12) - .5) * 4)
    roche = {(u, d) for u in range(-27, 28) for d in range(-12, 24) if s.naturel(u, d) is None or s.naturel(u, d) < -21}
    for c in roche: s.nature[c] = 0
    for u in range(-8, 9):
        for d in range(12, 36):
            if any(diamant(s.avant(u, v, d)) for v in range(-3, 20)): s.nature[u, d] = 0
    def dessus(u, d, h):
        e = s.ecart(u, d) + (s.bruit(u, d, 2, 4) - .5) * 1.2
        if e < 2.6 and d < 23: return s.au("smooth_stone", "polished_andesite", "polished_andesite", "stone_bricks")
        if d < 7: return s.au("stone_bricks", "polished_andesite", "stone_bricks", "cracked_stone_bricks")
        if e < 4: return s.au("andesite", "gravel", "stone")
        b = s.bruit(u, d, 4.5, 5)
        return "pale_moss_block" if b > .55 else s.au("coarse_dirt", "podzol[snowy=false]") if b > .36 else s.au("andesite", "gravel", "stone")
    s.terrain(zone, [(0, 0), (0, 25)], lambda u, d, n: 0 if d < 14 else n, dessus, [(0, 0, 10)], "stone")
    for u, d in roche:
        if not voute(u, d):
            for c in [c for c in s.blocs if c[0] == u and c[2] == d]: del s.blocs[c]
            s.h.pop((u, d), None)
    vides = {(u, v, d) for u in range(-23, 24) for d in range(-5, 23) for v in range(0, voute(u, d))}
    for u, v, d in vides:
        if plein(s.avant(u, v, d)) and not (d > 12 and VEGETAL.search(s.avant(u, v, d))): s.blocs[u, v, d] = "air"
    for u in range(-23, 24):
        for d in range(-5, 13):
            if voute(u, d): s.h[u, d] = 0; s.blocs[u, -1, d] = dessus(u, d, 0)
    for u in range(-9, 10):                                            # le diamant laisse la place au chemin
        for d in range(12, 36):
            for v in range(-3, 30):
                if diamant(s.avant(u, v, d)): s.blocs[u, v, d] = "air" if v >= (s.sol(u, d) or 0) else (dessus(u, d, 0) if d < 24 else "grass_block")
    for u, v, d in vides:                                              # la laine cachée dans la falaise ne doit pas se voir
        for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, -1)):
            p = (u + a, v + b, d + c)
            if p not in vides and p not in s.blocs and re.search("wool|dirt|glass|froglight|concrete|terracotta", s.avant(*p) or ""): s.blocs[p] = s.au("andesite", "stone", "andesite", "tuff") if s.bruit(u + v, d - v, 4, 32) > .4 else "stone"
    facade_noire(s)
    galerie(s)
    for c in (-1, 1): gardien(s, 16 * c, 10)
    for d in (9, 14, 19):
        for c in (-1, 1): borne(s, 5 * c, d)
    s.semer(["dead_bush", "short_dry_grass", "pale_moss_carpet[bottom=true,east=none,north=none,south=none,west=none]"], .10, ("podzol", "pale_moss_block", "coarse_dirt"))
    for u, v, d in [(u, v, d) for u in (-14, -8, -3, 3, 8, 14) for v in (2, 7, 12, 17) for d in (8, 11, 14, 17, 20)]:      # lumières invisibles : la falaise fait de l'ombre
        c = s.blocs.get((u, v, d)) or s.avant(u, v, d)
        if c and c.split("[")[0] in VIDE: s.blocs[u, v, d] = "light[level=14,waterlogged=false]"


def facade_noire(s):
    """L'arche en trois ressauts, la salle du portail derrière, et les battants fermés."""
    dans = lambda u, v, demi, h: 0 <= v < h and abs(u) <= demi * (1 if v < h * .55 else max(0, 1 - ((v - h * .55) / (h * .45)) ** 2) ** .5) + .2
    met = lambda u, v, d, b: s.blocs.__setitem__((u, v, d), b)
    clair = lambda u, v: "sea_lantern" if v in (4, 10) and u % 2 == 0 else "chiseled_quartz_block" if (u + v) % 5 == 0 else "smooth_quartz"
    for u in range(-14, 15):
        for v in range(-1, 27):
            for d in range(-5, 7):
                if not (dans(u, v, 12, 25) or abs(u) <= 12 and v < 0):
                    if dans(u, v, 13.4, 26.4) and d in (4, 5): met(u, v, d, "polished_blackstone")      # un liseré autour
                    continue
                if v < 0: met(u, v, d, "polished_blackstone" if abs(u) < 6 else s.au(*SUIE)); continue
                salle = abs(u) <= 6 and v < 15 and -4 <= d < SEUIL
                creux = d == 6 and dans(u, v, 8.4, 18.4) or d == 5 and dans(u, v, 7.2, 16.8) or d == 4 and dans(u, v, 6, 15.4)
                bord = d == 6 and dans(u, v, 9.6, 19.8) or d == 5 and dans(u, v, 8.4, 18) or d == 4 and dans(u, v, 7.2, 16.6)
                if salle: met(u, v, d, "air")
                elif d == SEUIL and battant_noir(u, v): met(u, v, d, battant_noir(u, v))
                elif creux: met(u, v, d, "air")
                elif bord: met(u, v, d, clair(u, v) if d != 5 else "polished_blackstone")
                else: met(u, v, d, s.au(*SUIE))
    for c in (-1, 1):
        for d in (-3, 2): met(5 * c, 0, d, "polished_blackstone"); met(5 * c, 1, d, AME)      # dans la salle, des feux bleus
        for v in range(0, 21):                                         # deux contreforts
            met(11 * c, v, 7, "smooth_quartz" if v % 5 == 0 else s.au(*SUIE))
            if v < 15: met(11 * c, v, 8, "smooth_quartz" if v % 5 == 0 else s.au(*SUIE))
        met(11 * c, 15, 8, AME)
        met(8 * c, 0, 7, "polished_blackstone"); met(8 * c, 1, 7, "soul_campfire[facing=south,lit=true,signal_fire=false,waterlogged=false]")
        for v in (11, 12, 13): met(7 * c, v, 7, "iron_chain[axis=y,waterlogged=false]")
        met(7 * c, 14, 7, "polished_blackstone"); met(7 * c, 10, 7, "lantern[hanging=true,waterlogged=false]")


def galerie(s):
    """Derrière le portail, un vrai tunnel : il s'enfonce dans la falaise, descend, puis tourne. On n'en voit pas le bout."""
    FIN = 31
    axe = lambda t: max(0, t - 15) ** 2 / 17                           # il tourne à partir de quinze blocs
    sol = lambda t: -(max(0, t - 9) // 3)                              # et descend d'une marche tous les trois blocs
    demi, haut = lambda t: 5.6 if t < 8 else 4.7, lambda t: 13 if t < 6 else 10
    def dedans(u, v, t):
        if not 4 <= t < FIN: return False
        x, y, w, h = abs(u - axe(t)), v - sol(t), demi(t), haut(t)
        return y >= 0 and (x <= w if y <= h * .5 else (x / w) ** 2 + ((y - h * .5) / (h * .5)) ** 2 <= 1.02)
    vide = {(u, v, -t) for t in range(4, FIN) for u in range(-7, 24) for v in range(-9, 15) if dedans(u, v, t)}
    for u, v, d in sorted(vide):
        if (u, v, d) in s.blocs and s.blocs[u, v, d] == "air" or d < -4 or v < 15: s.blocs[u, v, d] = "air"
    peau = sorted({(u + a, v + b, d + c) for u, v, d in vide for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1)} - vide)
    for u, v, d in peau:
        t = -d
        if t < 5: continue
        x, y = abs(u - axe(t)), v - sol(t)
        if y < 0: s.blocs[u, v, d] = s.au("polished_andesite", "stone_bricks", "polished_andesite") if x < 2 else s.au("stone_bricks", "andesite", "gravel", "stone_bricks")
        elif t < 8: s.blocs[u, v, d] = s.au(*SUIE)
        else: s.blocs[u, v, d] = s.au("andesite", "stone", "stone", "andesite", "tuff", "cobblestone") if s.bruit(u + v, d - v, 4, 41) > .35 else s.au("tuff", "stone")
    pose = lambda u, v, t, b: s.blocs.__setitem__((u, v, -t), b) if (u, v, -t) in vide else None
    for t in (5, 10, 15, 20, 25):                                      # des arcs de pierre claire : ils rapetissent au loin et donnent la profondeur
        for u, v, d in vide:
            if d == -t and any((u + a, v + b, d) not in vide for a, b in ((1, 0), (-1, 0), (0, 1))) and v > sol(t) - 1: s.blocs[u, v, d] = "smooth_quartz" if (v - sol(t)) % 4 else "chiseled_quartz_block"
        sommet = max(v for u, v, d in vide if d == -t and u == round(axe(t)))
        s.blocs[round(axe(t)), sommet, -t] = "sea_lantern"
    for t in (8, 13, 18, 23, 28):                                      # des lanternes pendues
        c, sommet = round(axe(t)), max(v for u, v, d in vide if d == -t and u == round(axe(t)))
        pose(c, sommet, t, "iron_chain[axis=y,waterlogged=false]"); pose(c, sommet - 1, t, "lantern[hanging=true,waterlogged=false]")
    for t, c in ((8, -1), (8, 1), (13, -1), (13, 1), (18, -1)):        # de petits Guettepierre, le visage caché, le long des murs
        u, b = round(axe(t) + c * (demi(t) - 1.2)), sol(t)
        pose(u, b, t, "polished_blackstone"); pose(u, b + 1, t, "polished_diorite"); pose(u, b + 2, t, "polished_diorite"); pose(u, b + 3, t, "chiseled_quartz_block"); pose(u, b + 4, t, "calcite")
    for t in range(6, FIN - 1):                                        # les toiles viennent d'en haut, de plus en plus serrées
        for u, v, d in sorted(vide):
            if d == -t and s.blocs[u, v, d] == "air" and v - sol(t) > 5 and (u, v + 1, d) not in vide and s.r.random() < .10 + t * .012: s.blocs[u, v, d] = "cobweb"
    for u, v, d in sorted(vide):                                       # au fond, après le virage : cristaux et cocon ferment le passage
        t = -d
        if t >= 28 and s.blocs[u, v, d] == "air": s.blocs[u, v, d] = s.au("cobweb", "cobweb", "white_wool") if t > 28 or s.r.random() < .5 else "air"
        elif t in (21, 22, 23, 24, 26) and u < axe(t) and (u - 1, v, d) not in vide and s.r.random() < .3: s.blocs[u - 1, v, d] = "amethyst_block"
    for t in range(6, 28, 3):
        for dv in (3, 7):
            u, v = round(axe(t)) + (1 if t % 2 else -1) * 2, sol(t) + dv
            if s.blocs.get((u, v, -t)) == "air": s.blocs[u, v, -t] = "light[level=15,waterlogged=false]"
    for u in (-5, 5):                                                  # la salle du portail, éclairée jusqu'en haut
        for v in (4, 8, 12, 14):
            for d in (-3, 2):
                if s.blocs.get((u, v, d)) == "air": s.blocs[u, v, d] = "light[level=15,waterlogged=false]"
        s.blocs[u, 14, 0] = "sea_lantern"


def gardien(s, u0, d0):
    """Un gardien debout, en pierre claire devant un fond noir : on lit de loin la tête, les épaules, les bras et l'épée."""
    def bloc(a, b, v0, v1, e, f, *m):
        for u in range(a, b + 1):
            for v in range(v0, v1 + 1):
                for d in range(e, f + 1): s.blocs[u0 + u, v, d0 + d] = s.au(*m)
    CLAIR, NOIR, OR = ("smooth_quartz",), ("polished_blackstone_bricks",), ("gold_block",)
    for u in range(-5, 6):                                            # la niche noire derrière lui
        for v in range(0, 23 - abs(u) + (abs(u) < 3)):
            for d in (-5, -4): s.blocs[u0 + u, v, d0 + d] = "polished_blackstone_bricks" if d == -4 else "blackstone"
    for u in range(-5, 6):
        for v in range(0, 22 - abs(u)):
            for d in range(-3, 6): s.blocs[u0 + u, v, d0 + d] = "air"
    bloc(-4, 4, -1, 0, -3, 4, *NOIR); bloc(-3, 3, 1, 1, -2, 3, "smooth_quartz")      # le socle
    bloc(-3, 3, 2, 3, -1, 1, *CLAIR); bloc(-2, 2, 4, 8, -1, 1, *CLAIR)               # la robe, plus large en bas
    for k in (-2, 2):                                                 # deux plis sombres dans la robe
        for v in range(2, 8): s.blocs[u0 + k, v, d0 + 1] = "polished_andesite"
    bloc(-2, 2, 9, 9, -1, 1, "polished_blackstone")                   # la ceinture
    bloc(-2, 2, 10, 14, -1, 0, "polished_andesite"); bloc(-3, 3, 13, 14, -1, 1, "polished_andesite")      # la cuirasse, grise : les bras clairs se détachent devant
    for k in (-1, 1):
        a = lambda x, y: (min(k * x, k * y), max(k * x, k * y))
        bloc(*a(4, 5), 13, 15, -1, 1, "smooth_quartz"); bloc(*a(4, 5), 12, 12, -1, 1, *OR)      # les épaulières
        bloc(*a(4, 4), 10, 11, 0, 1, *CLAIR); bloc(*a(4, 4), 9, 9, 1, 2, *CLAIR)     # le bras, séparé du corps
        bloc(*a(2, 4), 9, 10, 3, 3, *CLAIR); bloc(*a(1, 1), 9, 10, 4, 4, "smooth_quartz")       # l'avant-bras et la main sur la garde
    bloc(0, 0, 1, 7, 4, 4, "polished_blackstone"); bloc(-2, 2, 8, 8, 4, 4, *OR)      # l'épée plantée devant lui
    bloc(0, 0, 9, 10, 4, 4, "polished_blackstone"); bloc(0, 0, 11, 11, 4, 4, *OR)
    bloc(-1, 1, 15, 15, -1, 0, "polished_blackstone")                   # le cou, plus étroit que la tête
    bloc(-2, 2, 16, 19, -1, 1, *CLAIR); bloc(-1, 1, 16, 18, 1, 1, "smooth_stone")  # la tête et sa capuche
    bloc(-1, 1, 20, 20, -1, 0, *CLAIR)
    bloc(-2, 2, 18, 18, -1, 1, "polished_blackstone")      # le bandeau sur les yeux
    for u in (-4, 4): s.blocs[u0 + u, 1, d0 + 4] = "sea_lantern"
    for u in (-3, 3):
        for v in (5, 12, 17): s.blocs[u0 + u, v, d0 + 5] = "light[level=15,waterlogged=false]"


def borne(s, u, d):
    t = s.sol(u, d)
    if t is None: return
    s.blocs[u, t, d] = "polished_blackstone"; s.blocs[u, t + 1, d] = "stone_brick_wall[east=none,north=none,south=none,up=true,waterlogged=false,west=none]"; s.blocs[u, t + 2, d] = AME


# ------------------------------------------------------------------------------------------ Termitaille : la mine et la termitière
def termitaille(s):
    """L'îlot de la carrière : une termitière géante sort de la roche, le portail est la brèche ouverte par les pirates. Une grue d'un côté, la boule de Pangolosse de l'autre."""
    zone = [(-17, -16), (-6, -20), (8, -20), (15, -14), (16, 0), (15, 10), (6, 15), (-6, 16), (-15, 12), (-18, 0)]
    def place(u, d): return d >= -3 and -14 < u < 12 and math.hypot(u, d - 1) < 14.5
    def dessus(u, d, h):
        if not place(u, d): return None
        e = s.ecart(u, d) + (s.bruit(u, d, 2, 4) - .5)
        if e < 2.7: return s.au("smooth_sandstone", "cut_sandstone", "smooth_sandstone")
        return "cut_sandstone" if (u % 5 == 0 or d % 5 == 0) else s.au("sandstone", "smooth_sandstone", "sandstone", "packed_mud")
    s.terrain(zone, [(0, 0), (0, 6), (-6, 11), (-9, 15)], lambda u, d, n: 0 if place(u, d) else n, dessus, (), "sandstone")
    for p, b in list(s.blocs.items()):
        if b == "grass_block": s.blocs[p] = "sandstone"                            # pas d'herbe dans la carrière
    plein = lambda u, v, d: (s.blocs.get((u, v, d)) or s.avant(u, v, d)).split("[")[0] not in VIDE
    boue = lambda u, v, d: ("terracotta", "packed_mud", "white_terracotta", "packed_mud", "mud_bricks")[int(s.bruit(u + v * .4, d + v * .8, 3.2, 21) * 4.99)]
    # la termitière : des cheminées bosselées derrière la crête ; le pont du haut et sa crête restent libres, ils la traversent
    for cu, cd, r, haut in ((0, -17, 9.5, 36), (-9, -14, 5.6, 24), (9, -15, 5.8, 28), (-10, -2, 3.3, 12), (9, -3, 2.7, 9)):
        for u in range(math.floor(cu - r - 1), math.ceil(cu + r + 2)):
            for d in range(math.floor(cd - r - 1), math.ceil(cd + r + 2)):
                n = s.h.get((u, d), s.naturel(u, d))
                if n is None or not -30 <= n: continue
                q, t = math.hypot(u - cu, d - cd), math.atan2(d - cd, u - cu)
                q /= r * (1 + .12 * math.sin(4 * t + cu) + .06 * math.sin(9 * t + cd))
                if q >= 1 or abs(u) <= 6 and d >= -3: continue
                for v in range(-2, min(38, round(haut * (1 - q) ** .7)) + 1):
                    if n >= 8 and n - 1 <= v <= n + 4: continue                     # on marche là
                    s.blocs[u, v, d] = boue(u, v, d)
    # la face de la crête : de la terre de termites, noircie en étoile là où les pirates ont fait sauter la roche
    for u in range(-9, 10):
        for v in range(0, 11):
            d = next((d for d in range(-3, -9, -1) if plein(u, v, d)), None)
            if d is None or v >= (s.h.get((u, d), s.naturel(u, d)) or 0) - 1: continue
            t = math.atan2(v - 4, u); e = math.hypot(u, v - 4)
            s.blocs[u, v, d] = s.au("gray_terracotta", "brown_terracotta", "brown_terracotta") if e < 6.4 + 1.6 * math.sin(7 * t) else boue(u, v, d)
    peau = [p for p, b in s.blocs.items() if b in ("terracotta", "packed_mud", "white_terracotta", "mud_bricks") and p[1] > 2 and p[2] < -3 and not plein(p[0], p[1], p[2] + 1)]
    for k, (u, v, d) in enumerate(sorted(peau, key=lambda p: s.bruit(p[0] * 7, p[2] * 5 + p[1] * 11, 1, 33))[:40]):
        if abs(u) < 8 and 8 < v < 19: continue                                     # rien de lumineux derrière le nom
        s.blocs[u, v, d] = "ochre_froglight" if k % 3 == 0 else "brown_terracotta"
    # des poutres pour tenir la brèche
    for c in (-1, 1):
        for v in range(0, 10): s.mettre(6 * c, v, 1, "stripped_spruce_log", True)
        s.mettre(6 * c, 10, 1, "lantern[hanging=false,waterlogged=false]", True)
        for k in range(4): s.mettre((7 + k) * c, 8 - 2 * k, 1, "stripped_spruce_log", True); s.mettre((7 + k) * c, 7 - 2 * k, 1, "stripped_spruce_log", True)
    # l'escalier vers la crête et la cabane du nord
    for k in range(-1, 11):
        for u in (12, 13):
            d, v = -3 + k, 9 - k
            n = s.h.get((u, d), s.naturel(u, d)) or 0
            for w in range(-1, 14):
                if w > v: s.blocs[u, w, d] = "air"
                elif w >= 0 and (w < v or k < 0): s.blocs[u, w, d] = "sandstone"
                elif w == v: s.blocs[u, w, d] = "smooth_sandstone_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]"
    # la grue des pirates et son bloc taillé
    gu, gd = -13, 1; g = s.sol(gu, gd) or 0
    for a in (0, 1):
        for b in (0, 1):
            for v in range(g, 15): s.mettre(gu + a, v, gd + b, "stripped_spruce_log", True)
    for d in range(gd - 3, gd + 11):
        for a in (0, 1): s.blocs[gu + a, 15, d] = "spruce_planks"
    for k in range(1, 4): s.blocs[gu, 11 + k, gd + 1 + k] = "spruce_planks"
    for a in (0, 1): s.blocs[gu + a, 14, gd - 3] = s.blocs[gu + a, 14, gd - 2] = "polished_andesite"
    for v in range(9, 15): s.blocs[gu, v, gd + 9] = "iron_chain[axis=y,waterlogged=false]"
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            for v in (7, 8): s.blocs[gu + a, v, gd + 9 + b] = "smooth_sandstone"
    # la boule de Pangolosse, arrêtée net contre un wagonnet
    bu, bd, R = 7, 9, 3.7; h = s.sol(bu, bd) or 0
    for a in range(-4, 5):
        for c in range(-4, 5):
            for v in range(0, 9):
                e = math.sqrt(a * a + c * c + (v - 3.6) ** 2)
                if e > R + .25: continue
                rang = (math.atan2(v - 3.6, c) / math.pi * 6 + (a % 2) * .5) % 1
                s.mettre(bu + a, h + v, bd + c, "smooth_sandstone" if abs(a) >= 3 else "yellow_terracotta" if rang < .4 else "orange_terracotta" if rang < .75 else "brown_terracotta", True)
    # caisses de poudre, tonneaux, blocs prêts à partir, drapeau
    for u, d, n in ((-7, 4, 2), (-8, 4, 1), (-7, 5, 1), (5, 4, 1), (-11, 6, 2), (-10, 6, 1), (1, 13, 2), (2, 13, 1)):
        h = s.sol(u, d)
        if h is not None:
            for v in range(n): s.mettre(u, h + v, d, s.au("red_concrete", "red_concrete", "barrel[facing=up,open=false]"))
    mu, md = 11, -8; h = s.naturel(mu, md) or 0
    for v in range(h, h + 17): s.blocs[mu, v, md] = "stripped_spruce_log"
    for j, l in enumerate(("#########", "##ooooo##", "##o#o#o##", "##ooooo##", "###ooo###", "#o#####o#", "##o###o##")):
        for i, k in enumerate(l): s.blocs[mu + 1 + i, h + 16 - j, md] = "white_wool" if k == "o" else "black_wool"
    for u, d in ((-4, 4), (4, 4), (4, 12), (-11, 10), (10, 3)):
        h = s.sol(u, d)
        if h is not None and s.libre(u, d):
            for v in (0, 1): s.mettre(u, h + v, d, "spruce_fence")
            s.mettre(u, h + 2, d, "lantern[hanging=false,waterlogged=false]")
    # des lumières invisibles partout sur la place : la roche creusée garde sinon des taches d'ombre
    for (u, d), h in s.h.items():
        if place(u, d) or u in (11, 12, 13):
            for v in range(h, h + 12, 4):
                if (u + 2 * (v // 4)) % 4 == 0 and d % 4 == 0 and not plein(u, v + 2, d) and not (abs(u) <= 5 and abs(d) <= 2) and (s.blocs.get((u, v + 2, d)) or "air") in VIDE: s.blocs[u, v + 2, d] = "light[level=15,waterlogged=false]"
    eclairer_sol(s, 24)


# ------------------------------------------------------------------------------------------ Couveciel : les deux palmiers et leurs œufs
def couveciel(s):
    """À la place du diamant : deux palmiers préhistoriques partent de chaque côté du portail et se penchent au-dessus du vide (traits bleus du créateur)."""
    PALME = "jungle_leaves[distance=7,persistent=true,waterlogged=false]"
    zone = [(-17, -12), (-6, -14), (6, -14), (16, -12), (18, 2), (17, 14), (8, 21), (-8, 21), (-16, 14), (-18, 2)]
    # le diamant et la lueur de son pied
    for u in range(-7, 8):
        for d in range(-7, 8):
            for v in range(-3, 20):
                b = s.avant(u, v, d).split("[")[0]
                if b.endswith("stained_glass") or b.endswith("froglight"): s.blocs[u, v, d] = "air" if v >= 0 else "dirt"
    def dessus(u, d, h):
        e = s.ecart(u, d) + (s.bruit(u, d, 2, 4) - .5)
        if e < 2.6: return s.au("packed_mud", "packed_mud", "coarse_dirt")
        if e < 3.6: return s.au("podzol", "coarse_dirt", "moss_block")
        return "moss_block" if s.bruit(u, d, 5, 3) > .45 else "grass_block"
    s.terrain(zone, [(0, 0), (0, 8), (-1, 14), (-2, 21)], lambda u, d, n: 0 if math.hypot(u, d - 2) < 13 else n, dessus)
    plein = lambda u, v, d: (s.blocs.get((u, v, d)) or s.avant(u, v, d)).split("[")[0] not in VIDE
    def poser(u, v, d, b, dur=True):
        """Rien ne tombe sur le portail, sa maquette ni son nom."""
        p = round(u), round(v), round(d)
        if abs(p[0]) <= 7 and p[1] < 19 and -4 <= p[2] <= 12: return
        if dur or not plein(*p): s.blocs[p] = b
    def oeuf(u0, v0, d0, r, h, graine):
        """Un gros œuf crème, taché de rouille et de bleu-vert."""
        for a in range(-math.ceil(r), math.ceil(r) + 1):
            for c in range(-math.ceil(r), math.ceil(r) + 1):
                for v in range(math.ceil(h)):
                    t = (v + .5) / h; w = r * (math.sin(math.pi * min(1, .16 + .84 * t) ** 1.15) ** .55 if t < .98 else .3)
                    if math.hypot(a, c) > w + .15: continue
                    k = s.bruit(u0 + a * 2.1 + graine, d0 + c * 2.1 + v * 1.7, 2, 40 + graine)
                    poser(u0 + a, v0 + v, d0 + c, "orange_terracotta" if k > .80 else "warped_planks" if k < .14 else ("bone_block[axis=y]", "smooth_quartz", "bone_block[axis=y]")[(a + c + v) % 3])
    def nid(u0, v0, d0, r):
        """Un nid de paille et de branches."""
        for a in range(-r - 1, r + 2):
            for c in range(-r - 1, r + 2):
                q = math.hypot(a, c) + (s.bruit(u0 + a, d0 + c, 2, 9) - .5)
                if q > r + .6: continue
                poser(u0 + a, v0, d0 + c, s.au("hay_block[axis=y]", "hay_block[axis=x]", "stripped_oak_wood[axis=x]"))
                if q < r - .6: poser(u0 + a, v0 - 1, d0 + c, "stripped_spruce_wood[axis=x]")
                if q > r - 1: poser(u0 + a, v0 + 1, d0 + c, s.au("stripped_oak_wood[axis=x]", "hay_block[axis=x]", "stripped_spruce_wood[axis=z]", "mangrove_roots[waterlogged=false]"))
    def palmier(pts, r0, r1, palmes, L, tour):
        """pts : la ligne du tronc (u, v, d). Une écorce en anneaux, une couronne de palmes qui retombent."""
        ligne = []
        for (a, b, c), (e, f, g) in zip(pts, pts[1:]):
            n = max(2, round(math.dist((a, b, c), (e, f, g)) * 2))
            ligne += [(a + (e - a) * i / n, b + (f - b) * i / n, c + (g - c) * i / n) for i in range(n)]
        for i, (u, v, d) in enumerate(ligne):
            t = i / len(ligne); anneau = round(v) % 4 == 0; r = r0 + (r1 - r0) * t ** .7 + (.55 if anneau else 0) + 1.6 * max(0, 1 - t * 7)
            for a in range(-6, 7):
                for c in range(-6, 7):
                    if math.hypot(a, c) <= r: poser(u + a, v, d + c, "jungle_wood[axis=y]" if anneau else s.au("stripped_jungle_wood[axis=y]", "stripped_jungle_wood[axis=y]", "stripped_spruce_wood[axis=y]"))
        # le pied descend jusqu'à la terre, même au bord
        u, v, d = pts[0]
        for a in range(-6, 7):
            for c in range(-6, 7):
                if math.hypot(a, c) <= r0 + 1.3:
                    for w in range(0, -9, -1):
                        if plein(round(u) + a, w, round(d) + c) and w < 0: break
                        poser(u + a, w, d + c, "jungle_wood[axis=y]")
        u, v, d = pts[-1]
        for i in range(palmes):
            t = 2 * math.pi * i / palmes + tour; l = L * (1, .86, .94)[i % 3]
            for j in range(round(l * 2) + 1):
                q = j / (l * 2); e = 1.2 + q * l; h = v + 1 + L * .30 * math.sin(math.pi * .8 * q) - L * .62 * q ** 2.5
                w = 2.6 * math.sin(math.pi * min(1, .22 + .80 * q)) + .3
                for k in range(-6, 7):
                    m = k / 2
                    if abs(m) > w: continue
                    x, z = u + math.cos(t) * e - math.sin(t) * m, d + math.sin(t) * e + math.cos(t) * m
                    if round(h - abs(m) * .55) > 38: continue
                    if abs(m) < .6: poser(x, h, z, "lime_wool" if j % 7 else "bamboo_block[axis=y]", False)
                    elif not (abs(m) > w - .7 and j % 3 == 0): poser(x, h - abs(m) * .55, z, PALME, False)
        return ligne
    palmier([(-11, 0, -3), (-13, 8, -5), (-17, 17, -9), (-24, 27, -14)], 2.8, 1.9, 10, 20, .2)
    palmier([(11, 0, -4), (12, 8, -7), (15, 16, -12), (21, 24, -18)], 2.6, 1.8, 9, 15, .5)
    # une couvée dans chaque couronne, et un nid accroché à chaque tronc
    nid(-24, 29, -14, 5); oeuf(-26, 30, -13, 1.7, 5, 1); oeuf(-22, 30, -15, 1.5, 4, 2); oeuf(-23, 30, -11, 1.3, 4, 3)
    nid(21, 26, -18, 4); oeuf(20, 27, -17, 1.6, 5, 4); oeuf(23, 27, -19, 1.3, 4, 5)
    for a, v, d, c in ((-17, 11, -3, -1), (17, 10, -6, 1)):
        nid(a, v, d, 3); oeuf(a, v + 1, d, 1.4, 4, 6 + c)
        for k in range(1, 5):
            for w in (-1, 0, 1): poser(a - c * (k - 1) * .9, v - 1 - k * .7, d + w * (1 - k * .2) - k * .5, "stripped_spruce_wood[axis=y]")
    # au sol : le nid des visiteurs d'un côté, la grande cage de côtes de l'autre
    g = s.sol(12, 9) or 0
    nid(12, g, 9, 4); oeuf(11, g + 1, 9, 1.8, 5, 11); oeuf(14, g + 1, 8, 1.3, 4, 12); oeuf(13, g + 1, 11, 1.1, 3, 13)
    for k in range(6):                                                         # un squelette de géant endormi
        d = 3 + 2 * k; g = s.sol(-12, d) or 0; w = (2, 3, 3.6, 3.4, 2.6, 1.8)[k]; h = (3, 4, 5, 5, 4, 3)[k]
        for c in (-1, 1):
            for q in range(9):
                t = math.pi / 2 * q / 8; poser(-12 + c * w * math.cos(t), g + h * math.sin(t), d, OS)
        for e in (0, 1): poser(-12, g + h, d + e, OS)
    g = s.sol(-12, 16) or 0
    for a in range(-1, 2):
        for d in range(15, 20):
            for v in range(0, 3 if d < 18 else 2):
                if not (abs(a) == 1 and v == 1 and d == 16): poser(-12 + a, g + v, d, "smooth_quartz" if v == 0 else OS)
    # la jungle autour : petites fougères arborescentes, rochers moussus, herbes
    for u, d, h in ((-13, 21, 5), (14, 17, 6), (16, 4, 5), (6, -9, 4), (-6, -9, 4), (-17, 5, 5)):
        g = s.sol(u, d)
        if g is None or not s.libre(u, d): continue
        for v in range(g, g + h): s.mettre(u, v, d, "jungle_log[axis=y]", True)
        for a in range(-3, 4):
            for c in range(-3, 4):
                q = math.hypot(a, c)
                if q <= 3.2 and (a * c == 0 or abs(a) == abs(c) or q < 1.5): poser(u + a, g + h - (q > 1.6) - (q > 2.9), d + c, PALME, False)
    for u, d, r in ((8, 13, 1.6), (-7, 6, 1.3), (17, 12, 1.8)): s.rocher(u, d, r, ("mossy_cobblestone", "moss_block", "stone"))
    for u, d in ((-4, 6), (4, 6), (-5, 13), (4, 13), (-6, 19), (3, 19)):
        g = s.sol(u, d)
        if g is None: continue
        s.mettre(u, g, d, OS, True); s.mettre(u, g + 1, d, OS, True); s.mettre(u, g + 2, d, "lantern[hanging=false,waterlogged=false]", True)
    s.semer(("fern", "fern", "short_grass", "fern"), .30)
    # on voit bien partout, de jour comme de nuit : sur la place et jusque dans les couronnes
    for (u, d), h in s.h.items():
        for v in range(h + 2, h + 14, 5):
            if u % 5 == 0 and d % 5 == 0 and not plein(u, v, d) and not (abs(u) <= 5 and abs(d) <= 3): s.blocs[u, v, d] = "light[level=15,waterlogged=false]"
    for cu, cv, cd, l in ((-24, 27, -14, 20), (21, 24, -18, 15)):
        for a in range(-l, l + 1, 6):
            for c in range(-l, l + 1, 6):
                for v in (cv - 6, cv + 4, cv + 9):
                    p = (cu + a, v, cd + c)
                    if math.hypot(a, c) <= l and v < 39 and not plein(*p): s.blocs[p] = "light[level=15,waterlogged=false]"
    eclairer_sol(s, 24)


SCENES = {"pierrame": pierrame, "golems": golems, "rosepine": rosepine, "gloutonnoir": gloutonnoir, "malenuit": malenuit, "clignombre": clignombre,
          "termitaille": termitaille,
          "couveciel": couveciel}


def decor(ile, bloc, x, y, z, devant):
    """{(x, y, z): bloc} à changer autour du portail posé en (x, y, z), qui regarde vers `devant` (dx, dz)."""
    if ile not in SCENES: return {}
    s = Scene(ile, bloc, x, y, z, devant)
    SCENES[ile](s)
    return s.resultat()
