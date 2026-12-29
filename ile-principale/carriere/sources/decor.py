"""Le chantier : grues, blocs prêts à partir, wagonnets, échafaudages, cabanes, lampes."""
import math, random
from outils3d import *
from carriere import *

def place(s, nom, r, larg=1, niveau=None, essais=400, loin=()):
    """Une cellule plate, sans passage, où poser quelque chose."""
    L = [q for q in s.cellules(nom) if niveau is None or s.niveau[nom][q[0]] == niveau]; r.shuffle(L)
    for c, x, y, z in L[:essais]:
        k = range(-larg, larg + 1)
        if all(s.sol[z + b - Z0, x + a - X0] == y and not s.occupe[z + b - Z0, x + a - X0] and s.libre(x + a, y + 1, z + b) for a in k for b in k) and all(math.hypot(x - p[0], z - p[2]) > p[3] for p in loin): return x, y, z
def reserver(s, x, z, l): s.occupe[z - l - Z0:z + l + 1 - Z0, x - l - X0:x + l + 1 - X0] = True

def grue(s, x, y, z, d, h=9, bras=6):
    dx, dz = d; ax = "x" if dx else "z"
    for a, b in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        s.met(x + a, y + 1, z + b, f"spruce_stairs[facing={NOM[(-a, -b)]},half=bottom,shape=straight,waterlogged=false]")
    for q in range(1, h + 1): s.met(x, y + q, z, "stripped_spruce_log[axis=y]")
    for q in range(-3, bras + 1): s.met(x + dx * q, y + h + 1, z + dz * q, f"stripped_spruce_log[axis={ax}]")
    for q in (1, 2): s.met(x + dx * q, y + h - 2 + q, z + dz * q, "spruce_fence")
    for a in (0, 1):
        for b in (0, 1): s.met(x - dx * 3 + (a if dz else 0) - (dx * b if dx else 0), y + h - (0 if a else 0), z - dz * 3 + (a if dx else 0) - (dz * b if dz else 0), "cobblestone")
    X, Z = x + dx * bras, z + dz * bras
    for q in range(h - 3, h + 1): s.met(X, y + q, Z, "iron_chain[axis=y,waterlogged=false]")
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): s.met(X + a * (dx or 1), y + h - 4 - c, Z + b * (dz or 1), "cut_sandstone" if c else "smooth_sandstone")
    s.met(x, y + h + 2, z, "lantern[hanging=false,waterlogged=false]")

def pile(s, x, y, z, r):
    b = r.choice(["cut_sandstone", "smooth_sandstone", "calcite"])
    for a in range(-1, 2):
        for c in range(-1, 2):
            if a == 0: s.met(x + a, y + 1, z + c, "spruce_slab[type=bottom,waterlogged=false]"); continue
            for q in range(1, 3 + (c == 0)): s.met(x + a, y + q, z + c, b)
def lampe(s, x, y, z):
    s.met(x, y + 1, z, "spruce_fence"); s.met(x, y + 2, z, "spruce_fence"); s.met(x, y + 3, z, "lantern[hanging=false,waterlogged=false]")

def cabane(s, x, y, z, d):
    """Abri de 5 x 5, ouvert vers d."""
    dx, dz = d
    for a in range(-2, 3):
        for b in range(-2, 3):
            coin = abs(a) == 2 and abs(b) == 2; bord = 2 in (abs(a), abs(b)); devant = (a * dx + b * dz) == 2
            for q in (1, 2, 3):
                if coin: s.met(x + a, y + q, z + b, "stripped_oak_log[axis=y]")
                elif bord and not devant: s.met(x + a, y + q, z + b, "spruce_trapdoor[facing=north,half=bottom,open=false,powered=false,waterlogged=false]" if False else "oak_planks" if q != 2 or a and b else "spruce_fence")
    for a in range(-3, 4):
        for b in range(-3, 4):
            t = b if dx else a; s.met(x + a, y + 4 + (abs(t) < 2), z + b, "spruce_planks" if abs(t) < 2 else "spruce_slab[type=top,waterlogged=false]" if abs(t) == 2 else "spruce_slab[type=bottom,waterlogged=false]")
    for q, b in ((-1, "barrel[facing=up,open=false]"), (0, "stonecutter[facing=south]"), (1, "smithing_table")): s.met(x - dx + (q if dz else 0), y + 1, z - dz + (q if dx else 0), b)
    s.met(x, y + 4, z, "lantern[hanging=true,waterlogged=false]")

def rails(s, x, y, z, d, n):
    dx, dz = d; f = "east_west" if dx else "north_south"
    for q in range(n):
        X, Z = x + dx * q, z + dz * q
        if s.sol[Z - Z0, X - X0] != y or s.occupe[Z - Z0, X - X0] or not s.libre(X, y + 1, Z): return q
        s.met(X, y + 1, Z, f"rail[shape={f},waterlogged=false]"); s.occupe[Z - Z0, X - X0] = True
    return n

def echafaud(s, x, y, z, h):
    for a in (0, 1):
        for q in range(1, h + 1): s.met(x + a, y + q, z, "scaffolding[bottom=false,distance=0,waterlogged=false]")

def decorer(s):
    r = random.Random(12); loin = []
    for nom in ILOTS:
        if nom == "pic": continue
        grand = nom == "fosse"; dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        for niveau in ((-s.fond, 1 - s.fond, 0) if grand else (None,) if s.M[nom].sum() > 330 else ()):
            p = place(s, nom, r, 1, niveau, loin=[(q[0], 0, q[2], 18) for q in loin])
            if p: grue(s, *p, max(dirs, key=lambda d: sum(s.sol[p[2] + d[1] * k - Z0, p[0] + d[0] * k - X0] <= p[1] for k in range(1, 9)) + r.random()), 10 if grand else 9, 7 if grand else 6); reserver(s, p[0], p[2], 2); loin.append(p)
        for niveau in ((0,) if grand else (None,) if s.M[nom].sum() > 700 else ()):
            p = place(s, nom, r, 2, niveau)
            if p: cabane(s, *p, min(dirs, key=lambda d: abs(s.sol[p[2] + d[1] * 4 - Z0, p[0] + d[0] * 4 - X0] - p[1]))); reserver(s, p[0], p[2], 3); s.reperes["cabane " + nom] = p
        for _ in range(10 if grand else 2):
            p = place(s, nom, r, 1)
            if p: pile(s, *p, r); reserver(s, p[0], p[2], 1)
        if grand:
            for _ in range(5):
                p = place(s, nom, r, 0, -s.fond) or place(s, nom, r, 0, 1 - s.fond)
                if p:
                    d = r.choice(dirs); n = rails(s, *p, d, 9); s.reperes.setdefault("wagonnets", []).append((p, n))
        for _ in range(12 if grand else 2):
            p = place(s, nom, r, 0)
            if p:
                x, y, z = p[0] - 1, p[1], p[2] - 1
                if s.sol[z - Z0, x - X0] == y and not s.occupe[z - Z0, x - X0] and s.libre(x, y + 1, z): lampe(s, x, y, z); reserver(s, x, z, 0); reserver(s, p[0], p[2], 2 if not grand else 3)

def quai(s):
    """Le premier pont part du bout du chemin du plateau et arrive sur la corniche du pic."""
    _, c, x, y, z = min((math.hypot(x - QUAI[0], z - QUAI[2]) + 4 * sum(s.sol[z + b - Z0, x + a - X0] > 250 for a in range(-4, 5, 2) for b in range(-4, 5, 2)), c, x, y, z) for c, x, y, z in s.cellules("pic") if y == 250)
    return (x, y, z), tuple(map(int, c))

def sentier(s):
    """Prolonge le chemin du plateau, à plat puis en demi-marches, jusqu'au premier pont."""
    for x in range(-271, -258):
        v = {-271: 250.5, -270: 251, -269: 251.5}.get(x, 252 if x < -262 else 252 + .5 * (x == -262) + (x > -262))
        for z in range(-19, -16):
            y = math.floor(v)
            for q in range(y + 1, y + 4):
                if not s.libre(x, q, z) and "glass" not in s.avant(x, q, z) and "froglight" not in s.avant(x, q, z): s.met(x, q, z, "air")
            for q in range(y - 3, y + 1):
                if q == y or s.libre(x, q, z): s.met(x, q, z, ("coarse_dirt", "packed_mud", "dirt_path", "rooted_dirt")[int(hz(x, z, 31) * 4)] if q == y and v == y else "dirt")
            if v != y: s.met(x, y + 1, z, "mud_brick_slab[type=bottom,waterlogged=false]")

def batir(chemin):
    s = Chantier(chemin)
    for nom in ILOTS: s.tailler(nom)
    s.relever(); s.fond = -int(s.niveau["fosse"].min()); arr = {n: [] for n in ILOTS}
    for a, b in LIENS:
        if False:                                     # de la corniche ouest du pic au bord est de la fosse
            best = None
            for cb, xb, yb, zb in s.cellules("fosse"):
                for z, x in zip(*np.where((s.nom_de == "pic") & (s.sol == 250))):
                    L = math.hypot(x + X0 - xb, z + Z0 - zb)
                    if abs(yb - 250) < .4 * L and L > 7 and (best is None or L < best[0]): best = (L, (int(x) + X0, 250, int(z) + Z0), (xb, yb, zb), None, cb)
        else: best = s.choisir(a, b)
        if best is None: print("PAS DE PONT", a, b); continue
        _, A, B, ca, cb = best; s.pris |= {A, B}
        if ca is not None: arr[a].append(tuple(map(int, ca)))
        arr[b].append(tuple(map(int, cb))); s.liste = getattr(s, "liste", []) + [(a, b, A, B)]
    s.arr = arr; q, c = quai(s); arr["pic"].insert(0, c); s.liste.append(("plateau", "pic", QUAI, q))
    for nom in ILOTS:                                      # les escaliers d'abord, les ponts par-dessus
        niv, vrai = s.niveau[nom], s.cel[nom][5]; pts = list(arr[nom]); V = [tuple(map(int, q)) for q in np.argwhere(vrai)]
        pts.append(max(V, key=lambda q: niv[q])); 
        if nom == "fosse": pts += [min(V, key=lambda q: niv[q])]
        s.marches(nom, pts)
    for a, b, A, B in s.liste: s.pont(A, B)
    sentier(s); decorer(s); s.peindre()
    from outils3d import raccords
    class m: W = s.W; lire = staticmethod(s.lire)
    esc = {p: b for p, b in s.W.items() if "_stairs" in b}; raccords(m); s.W.update(esc)
    s.W = {p: b for p, b in s.W.items() if b != s.avant(*p)}
    return s
