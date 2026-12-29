"""Petite boîte à outils pour bâtir en blocs : un monde qu'on modifie, un repère par bâtiment, les raccords."""
import math, random, re
import numpy as np

FACES = {"S": ((1, 0), (0, -1)), "W": ((0, 1), (1, 0)), "E": ((0, -1), (-1, 0)), "N": ((-1, 0), (0, 1))}
DIR = {"north": (0, -1), "south": (0, 1), "east": (1, 0), "west": (-1, 0)}
NOM = {v: k for k, v in DIR.items()}
HORAIRE = ["north", "east", "south", "west"]
VIDE = {"air", "cave_air", "void_air", "light", "barrier"}
VEGETAL = re.compile(r"leaves|short_|tall_|^fern|flower|petals|bush|vine|carpet|sapling|litter|torch|dandelion|poppy|tulip|glass|froglight|allium|cornflower|daisy|bluet|lily")
MINCE = re.compile(r"_slab|_stairs|_fence|_wall$|_wall\[|pane|_bars|chain|lantern|campfire|chest|anvil|grindstone|stonecutter|carpet|_bed|_door|trapdoor|banner|ladder|torch|candle|button|lectern|bell|cauldron|flower|potted|leaves|_sign|wheat|farmland|dirt_path|short_|fern|tulip|poppy|dandelion|allium|cornflower|daisy|rod|_head|hopper|brewing|enchanting|water|air|light$|barrier|composter|scaffolding|petals|bush")


def base(b): return b.split("[")[0]
def plein(b): return b not in VIDE and not MINCE.search(b) or base(b) == "sea_lantern"
def props(b): return dict(x.split("=") for x in b[b.index("[") + 1:-1].split(",")) if "[" in b else {}
def avec(b, **k):
    p = {**props(b), **{a: str(v).lower() if isinstance(v, bool) else str(v) for a, v in k.items()}}
    return base(b) + "[" + ",".join(f"{a}={v}" for a, v in sorted(p.items())) + "]"


class Monde:
    def __init__(self, V, noms, y0=192, d=512):
        self.V, self.N, self.y0, self.d, self.W = V, noms, y0, d, {}
        self.fixe = set()                                   # ce qu'on ne touche jamais : quais et cristal

    def avant(self, x, y, z):
        i = y - self.y0
        return self.N[self.V[i, z + self.d, x + self.d]] if 0 <= i < self.V.shape[0] else "air"

    def lire(self, x, y, z): return self.W.get((x, y, z)) or self.avant(x, y, z)

    def mettre(self, x, y, z, b):
        p = (int(x), int(y), int(z))
        if p not in self.fixe: self.W[p] = b


class Repere:
    """Le repère d'un bâtiment vu de face : u vers la droite, v vers le haut (0 = sol où l'on marche), w vers le fond."""

    def __init__(self, m, x, y, z, face, graine=1):
        self.m, self.o, (self.U, self.P) = m, (x, y, z), FACES[face]
        self.r = random.Random(graine)
        self.j = {"@r": NOM[self.U], "@l": NOM[(-self.U[0], -self.U[1])], "@b": NOM[self.P], "@f": NOM[(-self.P[0], -self.P[1])],
                  "@u": "x" if self.U[0] else "z", "@w": "x" if self.P[0] else "z"}

    def xz(self, u, w): return self.o[0] + u * self.U[0] + w * self.P[0], self.o[2] + u * self.U[1] + w * self.P[1]

    def met(self, u, v, w, b):
        if callable(b): b = b()
        if isinstance(b, (tuple, list)): b = self.r.choice(b)
        if "@" in b: b = re.sub(r"@[rlbfuw]", lambda k: self.j[k[0]], b)
        x, z = self.xz(round(u), round(w)); self.m.mettre(x, self.o[1] + round(v), z, b)

    def lit(self, u, v, w):
        x, z = self.xz(round(u), round(w)); return self.m.lire(x, self.o[1] + round(v), z)

    def boite(self, u0, u1, v0, v1, w0, w1, b):
        for v in range(v0, v1 + 1):
            for w in range(w0, w1 + 1):
                for u in range(u0, u1 + 1): self.met(u, v, w, b)

    def murs(self, u0, u1, v0, v1, w0, w1, b):
        for v in range(v0, v1 + 1):
            for w in range(w0, w1 + 1):
                for u in range(u0, u1 + 1):
                    if u in (u0, u1) or w in (w0, w1): self.met(u, v, w, b)

    def disque(self, uc, wc, r, v, b, trou=-1):
        k = math.ceil(r)
        for u in range(math.floor(uc - k), math.ceil(uc + k) + 1):
            for w in range(math.floor(wc - k), math.ceil(wc + k) + 1):
                if trou < math.hypot(u - uc, w - wc) <= r: self.met(u, v, w, b)

    def sud(self, x, y, z):
        """Coordonnées du monde pour un point du repère."""
        a, c = self.o[0] + x * self.U[0] + z * self.P[0], self.o[2] + x * self.U[1] + z * self.P[1]
        return a, self.o[1] + y, c


def raccords(m):
    """Barrières, vitres et murets se touchent ; les escaliers tournent dans les coins."""
    lire = m.lire
    for (x, y, z), b in list(m.W.items()):
        n = base(b)
        if n.endswith("_fence") or n.endswith("_pane") or n == "iron_bars" or n.endswith("_wall") and "sign" not in n and "banner" not in n:
            c = {}
            for d, (a, e) in DIR.items():
                v = lire(x + a, y, z + e); q = base(v)
                if n.endswith("_fence"): ok = plein(v) or q.endswith("_fence") or q.endswith("_fence_gate")
                else: ok = plein(v) or q.endswith("_pane") or q == "iron_bars" or q.endswith("_wall") and "torch" not in q and "banner" not in q
                c[d] = ok
            if n.endswith("_wall"):
                droit = c["north"] and c["south"] and not c["east"] and not c["west"] or c["east"] and c["west"] and not c["north"] and not c["south"]
                haut = lire(x, y + 1, z)
                m.W[x, y, z] = avec(n, waterlogged=False, up=not droit or base(haut) not in VIDE, **{d: "low" if v else "none" for d, v in c.items()})
            else: m.W[x, y, z] = avec(n, waterlogged=False, **c)
    esc = {}
    for p, b in m.W.items():
        if base(b).endswith("_stairs"):
            q = props(b); esc[p] = (q["facing"], q.get("half", "bottom"))
    def tour(d, k): return HORAIRE[(HORAIRE.index(d) + k) % 4]
    def ailleurs(p, d): a, e = DIR[d]; return esc.get((p[0] + a, p[1], p[2] + e))
    for p, (f, h) in esc.items():
        forme = "straight"
        libre = lambda d: (lambda v: v is None or v != (f, h))(ailleurs(p, d))
        v = ailleurs(p, f)
        if v and v[1] == h and HORAIRE.index(v[0]) % 2 != HORAIRE.index(f) % 2 and libre(tour(v[0], 2)): forme = "outer_left" if v[0] == tour(f, -1) else "outer_right"
        else:
            v = ailleurs(p, tour(f, 2))
            if v and v[1] == h and HORAIRE.index(v[0]) % 2 != HORAIRE.index(f) % 2 and libre(v[0]): forme = "inner_left" if v[0] == tour(f, -1) else "inner_right"
        m.W[p] = avec(base(m.W[p]), facing=f, half=h, shape=forme, waterlogged=False)


def bruit(x, z, pas=5.0, n=0):
    def p(i, j):
        t = (i * 374761393 + j * 668265263 + n * 69069 + 7) & 0xFFFFFFFF; t = ((t ^ t >> 13) * 1274126177) & 0xFFFFFFFF
        return ((t ^ t >> 16) & 0xFFFF) / 65535
    a, b = x / pas, z / pas; i, j = math.floor(a), math.floor(b); s, t = a - i, b - j; s, t = s * s * (3 - 2 * s), t * t * (3 - 2 * t)
    return (p(i, j) * (1 - s) + p(i + 1, j) * s) * (1 - t) + (p(i, j + 1) * (1 - s) + p(i + 1, j + 1) * s) * t


def segment(x, z, a, b):
    l = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2; t = 0 if not l else min(1, max(0, ((x - a[0]) * (b[0] - a[0]) + (z - a[1]) * (b[1] - a[1])) / l))
    return math.hypot(x - a[0] - t * (b[0] - a[0]), z - a[1] - t * (b[1] - a[1]))


def ecart(x, z, pts): return min(segment(x, z, a, b) for a, b in zip(pts, pts[1:]))


def dans(x, z, poly):
    r = False
    for (a, b), (c, d) in zip(poly, poly[1:] + poly[:1]):
        if (b > z) != (d > z) and x < (c - a) * (z - b) / (d - b) + a: r = not r
    return r


def lisser(pts, n=3):
    for _ in range(n):
        q = [pts[0]]
        for a, b in zip(pts, pts[1:]): q += [(a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75)]
        pts = q + [pts[-1]]
    return pts


def marcher(pts, pas):
    """Des points espacés de `pas` le long d'une ligne : (x, z, direction x, direction z, distance parcourue)."""
    r, reste, fait = [], 0.0, 0.0
    for a, b in zip(pts, pts[1:]):
        l = math.hypot(b[0] - a[0], b[1] - a[1])
        if not l: continue
        ux, uz = (b[0] - a[0]) / l, (b[1] - a[1]) / l; t = reste
        while t < l: r.append((a[0] + ux * t, a[1] + uz * t, ux, uz, fait + t)); t += pas
        reste = t - l; fait += l
    return r
