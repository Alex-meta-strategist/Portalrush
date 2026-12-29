"""La carrière à ciel ouvert des îlots orange (demande du créateur, 29 décembre 2026).
python carriere.py <zone.npz>   ->  Chantier (blocs changés, trajets, repères)
Les îlots gardent leur place et leur silhouette ; la laine orange devient de la pierre, les dessus sont taillés en carrés."""
import math, random, heapq, sys
import numpy as np
from scipy import ndimage as nd
from outils3d import base, avec, bruit, plein, DIR, VIDE

X0, Y0, Z0 = -560, -64, -208
ILOTS = {"est": (-304, -121), "guet": (-451, -69), "fosse": (-370, -75), "bout": (-531, -64), "sud_ouest": (-486, -95), "nord": (-357, -165),
         "milieu": (-403, -129), "table": (-459, -147), "sud": (-425, -41), "large": (-511, -136), "haute": (-359, -128), "petite": (-396, -37), "pic": (-300, -22)}
LIENS = [("pic", "fosse"), ("fosse", "est"), ("est", "nord"), ("fosse", "haute"), ("haute", "nord"), ("fosse", "milieu"), ("milieu", "table"), ("table", "large"),
         ("fosse", "guet"), ("guet", "sud_ouest"), ("sud_ouest", "bout"), ("sud_ouest", "table"), ("fosse", "petite"), ("petite", "sud"), ("sud", "guet")]
QUAI = (-272, 250, -18)                                    # bord du plateau, au bout du chemin du carnaval

def hz(*a):
    t = 7
    for v in a: t = (t * 1000003 ^ int(v) * 374761393) & 0xFFFFFFFF
    t = ((t ^ t >> 13) * 1274126177) & 0xFFFFFFFF
    return ((t ^ t >> 16) & 0xFFFF) / 65535

def bande(rel): return 0 if rel > -4 and not 9 <= rel % 17 <= 12 else 1 if rel > -8 else 2   # grès, bande blanche, pierre grise au fond

class Chantier:
    def __init__(s, chemin):
        d = np.load(chemin); s.V = d["V"]; s.N = [str(b) for b in d["noms"]]; s.W = {}
        O = s.V == s.N.index("orange_wool"); L, _ = nd.label(O, np.ones((3, 3, 3))); s.miettes = O & (np.bincount(L.ravel())[L] < 200)   # petits morceaux isolés : même pierre
        s.miettes[:200] = False; s.miettes[:, :, 290:] = False
        s.M, s.haut, s.bas, s.origine = {}, {}, {}, {}
        ys = np.arange(O.shape[0])[:, None, None]
        for nom, (x, z) in ILOTS.items():
            col = L[:, z - Z0 - 3:z - Z0 + 4, x - X0 - 3:x - X0 + 4]; ids = col[col > 0]; i = np.bincount(ids).argmax()
            B = L == i; s.origine[nom] = B; s.M[nom] = B.any(0)
            s.haut[nom] = np.where(B.any(0), (B * ys).max(0) + Y0, -999); s.bas[nom] = np.where(B.any(0), np.where(B, ys, 999).min(0) + Y0, 999)
        s.S = np.zeros((384, 256, 336), np.uint8)          # 0 vide, 1 roche brute, 2 pierre taillée
        s.sol = np.full((256, 336), -999)                  # dessus de la roche
        s.niveau, s.cel, s.pris, s.trajets = {}, {}, set(), []
        s.occupe = np.zeros((256, 336), bool)              # ponts, escaliers : pas de décor ici
        s.reperes = {}

    def avant(s, x, y, z):
        i, j, k = y - Y0, z - Z0, x - X0
        return s.N[s.V[i, j, k]] if 0 <= i < 384 and 0 <= j < 256 and 0 <= k < 336 else "air"
    def lire(s, x, y, z): return s.W.get((x, y, z)) or s.avant(x, y, z)
    def met(s, x, y, z, b): s.W[int(x), int(y), int(z)] = b
    def libre(s, x, y, z): return base(s.lire(x, y, z)) in VIDE

    # ---------------------------------------------------------------- la forme
    def tailler(s, nom):
        M, H, B = s.M[nom], s.haut[nom], s.bas[nom]; fosse, pic = nom == "fosse", nom == "pic"
        c, pas = (6, 4) if fosse else (4, 4) if pic else (5, 3)
        G = nd.binary_dilation(M, iterations=6) & (nd.distance_transform_edt(~M) <= 5.5) if pic else M
        zs, xs = np.where(G); z0, x0 = zs.min(), xs.min(); nz, nx = (zs.max() - z0) // c + 1, (xs.max() - x0) // c + 1
        R = 249 if fosse else int(np.median(H[M])) if not pic else 250
        plein_ = np.zeros((nz, nx)); fond = np.full((nz, nx), 999)
        for i in range(nz):
            for j in range(nx):
                q = (slice(z0 + i * c, z0 + i * c + c), slice(x0 + j * c, x0 + j * c + c)); plein_[i, j] = G[q].mean() if G[q].size else 0
                if M[q].any(): fond[i, j] = np.sort(B[q][M[q]])[int(M[q].sum() * .55)]
        niv = np.zeros((nz, nx), int); vrai = plein_ >= (.8 if pic else .55)
        bord = nd.distance_transform_cdt(np.pad(vrai, 1), "chessboard")[1:-1, 1:-1]
        mil = np.array(ILOTS["fosse"]) if not fosse else None
        for i in range(nz):
            for j in range(nx):
                if not vrai[i, j]: continue
                x, z = X0 + x0 + j * c + c / 2, Z0 + z0 + i * c + c / 2; a = hz(i, j, len(nom), 3)
                if pic:
                    q = H[z0 + i * c:z0 + i * c + c, x0 + j * c:x0 + j * c + c]; niv[i, j] = max(1, round((np.percentile(q[q > 0], 75) + .5 - R) / pas)) if (q > 0).mean() >= .4 else 0
                elif fosse:
                    p = max(0, bord[i, j] - 1); lim = int((R - fond[i, j] - 4) // pas); niv[i, j] = -min(p, max(lim, 0), 4)
                    if p >= 2 and a > .93: niv[i, j] += 2                                                       # un bloc laissé debout au milieu
                    elif p == 0 and bruit(x, z, 13, 4) > .62: niv[i, j] = 1 + (bruit(x, z, 9, 8) > .6)          # affleurements du bord
                else:
                    u = np.array([x - np.mean(xs) - X0, z - np.mean(zs) - Z0]); v = np.array(ILOTS[nom]) - mil; v = v / np.hypot(*v)
                    t = float(u @ v) / math.sqrt(M.sum() / math.pi)                                             # monte en s'éloignant de la fosse
                    niv[i, j] = max(-1, round(1.1 + 1.9 * t + (a - .5) * 1.9))
                    if niv[i, j] < 0 and R - fond[i, j] < 9: niv[i, j] = 0
        s.niveau[nom], s.cel[nom] = niv, (c, pas, R, z0, x0, vrai)
        if pic: s.socle(nom, R)
        for z, x in zip(*np.where(M)):
            for y in range(B[z, x], H[z, x] + 1): s.S[y - Y0, z, x] = 1 if s.origine[nom][y - Y0, z, x] else s.S[y - Y0, z, x]
        for i in range(nz):
            for j in range(nx):
                if not vrai[i, j]:
                    s.S[R + 1 - Y0:R + 60 - Y0, z0 + i * c:z0 + i * c + c, x0 + j * c:x0 + j * c + c] = 0
                    continue
                h = R + niv[i, j] * pas
                for z in range(z0 + i * c, z0 + i * c + c):
                    for x in range(x0 + j * c, x0 + j * c + c):
                        s.S[h + 1 - Y0:h + 70 - Y0, z, x] = 0
                        b = B[z, x] if M[z, x] and not pic else R - 3 if pic else R - 2 - int(3 * hz(x, z, 5))
                        s.S[min(b, h) - Y0 if not pic else R - 3 - Y0:h + 1 - Y0, z, x] = np.where(s.S[min(b, h) - Y0 if not pic else R - 3 - Y0:h + 1 - Y0, z, x] >= 0, 1, 1)
                        bas_taille = min(R + (niv[a, b_] * pas if 0 <= a < nz and 0 <= b_ < nx and vrai[a, b_] else 0) for a, b_ in ((i, j), (i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)))
                        s.S[min(bas_taille, h) - Y0:h + 1 - Y0, z, x] = 2

    def socle(s, nom, R):
        """Le pic flottait sur une base plate : on lui donne une corniche où marcher et une racine de roche."""
        M = s.M[nom]; D = nd.distance_transform_edt(~M); I = nd.distance_transform_edt(M)
        for z in range(256):
            for x in range(336):
                if D[z, x] > 9: continue
                n = bruit(x, z, 5, 2) * 3 + bruit(x, z, 2.5, 9)
                if D[z, x] > 5.2 + n * .6: continue
                r = I[z, x] - D[z, x]; prof = 3 + max(0, (r + 6)) ** 1.35 * 1.15 + 3 * bruit(x, z, 2.2, 6)
                s.S[int(R - prof) - Y0:R + 1 - Y0, z, x] = 1
                if M[z, x]: s.S[R - Y0:258 - Y0, z, x] = 1

    def relever(s):
        ys = np.arange(384)[:, None, None]; P = s.S > 0; s.sol = np.where(P.any(0), (P * ys).max(0) + Y0, -999)
        s.nom_de = np.full((256, 336), "", object)
        for nom in ILOTS:
            c, pas, R, z0, x0, vrai = s.cel[nom]; m = nd.binary_dilation(s.M[nom], iterations=9 if nom == "pic" else 5) & (s.sol > -900); s.nom_de[m & (s.nom_de == "")] = nom

    # ---------------------------------------------------------------- ponts et marches
    def cellules(s, nom):
        c, pas, R, z0, x0, vrai = s.cel[nom]
        for i, j in zip(*np.where(vrai)):
            yield (i, j), X0 + x0 + j * c + c // 2, R + s.niveau[nom][i, j] * pas, Z0 + z0 + i * c + c // 2

    def choisir(s, a, b):
        best = None
        for ca, xa, ya, za in s.cellules(a):
            for cb, xb, yb, zb in s.cellules(b):
                L = math.hypot(xa - xb, za - zb)
                if L < 7 or L > 75 or abs(ya - yb) > .43 * L - .5: continue
                n = int(L); obst = 0
                for k in range(1, n):
                    t = k / n; X, Z = round(xa + (xb - xa) * t) - X0, round(za + (zb - za) * t) - Z0
                    obst += max(0, s.sol[Z, X] - (ya + (yb - ya) * t)) > .6
                cout = L + obst * 6 + 9 * (not s.plat(a, ca)) + 9 * (not s.plat(b, cb)) + 8 * sum(math.hypot(xa - p[0], za - p[2]) < 9 or math.hypot(xb - p[0], zb - p[2]) < 9 for p in s.pris)
                if best is None or cout < best[0]: best = (cout, (xa, ya, za), (xb, yb, zb), ca, cb)
        return best

    def plat(s, nom, c):
        """La cellule a une voisine au même niveau : on peut quitter le pont sans tomber sur un escalier."""
        n, v = s.niveau[nom], s.cel[nom][5]
        return any(0 <= c[0] + a < n.shape[0] and 0 <= c[1] + b < n.shape[1] and v[c[0] + a, c[1] + b] and n[c[0] + a, c[1] + b] == n[c] for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0)))

    def pont(s, A, B):
        """Tablier de 3 de large en demi-marches, rives et garde-corps en bois, portiques aux deux bouts."""
        (xa, ya, za), (xb, yb, zb) = A, B; L = math.hypot(xb - xa, zb - za); ux, uz = (xb - xa) / L, (zb - za) / L
        sag = min(1.5, L / 28) if abs(yb - ya) < .25 * L else 0; tab, rive = {}, {}
        def h(t): t = min(1, max(0, t)); return round(2 * (ya + (yb - ya) * t - sag * 4 * t * (1 - t))) / 2
        for x in range(int(min(xa, xb)) - 4, int(max(xa, xb)) + 5):
            for z in range(int(min(za, zb)) - 4, int(max(za, zb)) + 5):
                t = (x - xa) * ux + (z - za) * uz; e = abs((x - xa) * uz - (z - za) * ux)
                if t < -.5 or t > L + .5: continue
                if e <= 1.55: tab[x, z] = h(t / L)
                elif e <= 2.6: rive[x, z] = h(t / L)
        sol = lambda x, z: s.sol[z - Z0, x - X0]
        for (x, z), v in {**rive, **tab}.items():                                                   # on dégage le passage
            for y in range(math.floor(v) + 1, math.floor(v) + 5):
                if s.S[y - Y0, z - Z0, x - X0]: s.S[y - Y0, z - Z0, x - X0] = 0
            if s.sol[z - Z0, x - X0] > v: s.sol[z - Z0, x - X0] = math.floor(v); s.S[math.floor(v) - Y0, z - Z0, x - X0] = 2
            s.occupe[z - Z0, x - X0] = True
        for (x, z), v in tab.items():
            y = math.floor(v)
            if sol(x, z) >= v: continue
            g = sol(x, z)
            if g > -900 and 0 < v - g <= .5: s.met(x, y + 1, z, "spruce_slab[type=bottom,waterlogged=false]"); continue
            if v == y: s.met(x, y, z, "spruce_slab[type=top,waterlogged=false]" if hz(x, z, 1) > .25 else "oak_slab[type=top,waterlogged=false]")
            else: s.met(x, y + 1, z, "spruce_slab[type=bottom,waterlogged=false]" if hz(x, z, 1) > .25 else "oak_slab[type=bottom,waterlogged=false]")
        for (x, z), v in rive.items():
            y = math.ceil(v)
            if sol(x, z) >= y: continue
            if (x, z) in tab: continue
            s.met(x, y, z, "stripped_spruce_log[axis=%s]" % ("x" if abs(ux) > abs(uz) else "z")); s.met(x, y + 1, z, "spruce_fence")
        n = max(1, round(L / 9))
        for k in range(n + 1):                                                                      # poteaux, lanternes, pieds sur la roche
            t = k / n * L
            for cote in (-1, 1):
                best = min(((abs((x - xa) * ux + (z - za) * uz - t), x, z) for x, z in rive if (((x - xa) * uz - (z - za) * ux) * cote) > 0), default=None)
                if not best or best[0] > 1.5: continue
                _, x, z = best; v = math.ceil(rive[x, z]); g = sol(x, z); bout = k in (0, n)
                for y in range(max(g + 1, v - (0 if g < -900 or v - g > 24 else 99)), v + (4 if bout else 3)): s.met(x, y, z, "stripped_spruce_log[axis=y]")
                s.met(x, v + (4 if bout else 3), z, "lantern[hanging=false,waterlogged=false]")
        s.trajets.append([(xa, ya, za), (xb, yb, zb)])

    def marches(s, nom, points):
        """Relie les arrivées des ponts, le fond et le point haut par des escaliers taillés entre cellules voisines."""
        c, pas, R, z0, x0, vrai = s.cel[nom]; niv = s.niveau[nom]; faits = s.__dict__.setdefault("faits", {}).setdefault(nom, set())
        def chemin(a, b):
            D, P, f = {a: 0}, {}, [(0, a)]
            while f:
                d, u = heapq.heappop(f)
                if u == b: break
                if d > D[u]: continue
                for dz, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                    v = (u[0] + dz, u[1] + dx)
                    if not (0 <= v[0] < niv.shape[0] and 0 <= v[1] < niv.shape[1]) or not vrai[v]: continue
                    e = abs(niv[v] - niv[u]); bas = u if niv[u] < niv[v] else v; gene = 25 if e == 1 and bas in points else 0; w = 1 if e == 0 else gene + 1.4 if (min(u, v), max(u, v)) in faits else gene + 2.5 if e == 1 else 60 * e
                    if d + w < D.get(v, 1e9): D[v] = d + w; P[v] = u; heapq.heappush(f, (d + w, v))
            r = [b]
            while r[-1] != a:
                if r[-1] not in P: return []
                r.append(P[r[-1]])
            return r[::-1]
        for a, b in zip(points, points[1:]):
            r = chemin(a, b)
            for u, v in zip(r, r[1:]):
                e = abs(int(niv[u] - niv[v])); k = (min(u, v), max(u, v))
                if e == 0 or k in faits: continue
                faits.add(k); bas, ht = (u, v) if niv[u] < niv[v] else (v, u); dz, dx = ht[0] - bas[0], ht[1] - bas[1]; yb = R + niv[bas] * pas
                cz, cx = Z0 + z0 + bas[0] * c + c // 2, X0 + x0 + bas[1] * c + c // 2; bordure = c // 2 if (dz + dx) < 0 else (c - 1) // 2
                f = next(q for q, w in DIR.items() if w == (dx, dz)); larg = (-1, 0) if c % 2 == 0 else (-1, 0, 1)
                if e > 1 or nom == "pic":                                                                              # trop haut pour un escalier : une échelle
                    x, z = cx + dx * bordure, cz + dz * bordure
                    for y in range(yb + 1, yb + e * pas + 1): s.met(x, y, z, f"ladder[facing={next(q for q, w in DIR.items() if w == (-dx, -dz))},waterlogged=false]")
                    s.occupe[z - Z0, x - X0] = True; continue
                for m in range(pas):
                    for l in larg:
                        x, z = cx + dx * (bordure - m) + (l if dz else 0), cz + dz * (bordure - m) + (l if dx else 0); y = yb + pas - m
                        for q in range(yb + 1, y): s.S[q - Y0, z - Z0, x - X0] = 2
                        for q in range(y, yb + pas + 4): s.S[q - Y0, z - Z0, x - X0] = 0
                        s.met(x, y, z, f"{('smooth_sandstone', 'polished_diorite', 'polished_andesite')[bande(y - R)]}_stairs[facing={f},half=bottom,shape=straight,waterlogged=false]"); s.occupe[z - Z0, x - X0] = True

    # ---------------------------------------------------------------- la matière
    def peindre(s):
        S = s.S; S[s.miettes & (S == 0)] = 1; P = S > 0; vue = P & ~(nd.binary_erosion(P, np.ones((3, 3, 3)), border_value=1))
        dessus = P & ~np.roll(P, -1, 0)
        for nom in ILOTS:
            for i, j, k in np.argwhere(s.origine[nom]): 
                if not S[i, j, k]: s.W.setdefault((int(k) + X0, int(i) + Y0, int(j) + Z0), "air")
        cote = np.zeros((256, 336), int); cx = np.zeros((256, 336), int); ref = np.full((256, 336), 249)
        for nom in ILOTS: ref[s.nom_de == nom] = s.cel[nom][2]
        for nom in ILOTS:
            c, pas, R, z0, x0, vrai = s.cel[nom]
            for i, j in zip(*np.where(vrai)):
                for a in range(c):
                    for b in range(c): cote[z0 + i * c + a, x0 + j * c + b] = 1 if a in (0,) or b in (0,) else 2; cx[z0 + i * c + a, x0 + j * c + b] = int(hz(i, j, len(nom)) * 1000) + 1
        for i, j, k in np.argwhere(P):
            x, y, z = int(k) + X0, int(i) + Y0, int(j) + Z0; p = (x, y, z)
            if p in s.W and s.W[p] != "air": continue
            if not vue[i, j, k]: s.W[p] = "sandstone" if y - ref[j, k] > -8 else "stone"; continue
            a = hz(x, y, z)
            rel = y - ref[j, k]; g = cx[j, k]
            if S[i, j, k] == 2:
                m = bande(rel)
                if m == 0 and g % 9 == 0: m = 1
                if dessus[i, j, k]: b = (("smooth_sandstone", "cut_sandstone"), ("calcite", "polished_diorite"), ("stone" if a > .25 else "andesite", "polished_andesite"))[m][int(cote[j, k] == 1)]
                else: b = (("smooth_sandstone", "cut_sandstone"), ("calcite", "polished_diorite"), ("stone" if a > .2 else "andesite", "polished_andesite"))[m][int((y - ref[j, k]) % 4 == 0)]
            else:
                v = rel + 5 * bruit(x, z, 21, 1) + 2 * bruit(x, z, 6, 3); w = bruit(x + y, z - y, 4, 5)
                b = "sandstone" if v > -3 else "smooth_sandstone" if v > -5 else "dripstone_block" if v > -10 else "granite" if v > -12 else "stone" if v > -19 else "andesite" if v > -21 else "stone"
                if a > .86: b = {"sandstone": "packed_mud", "smooth_sandstone": "sandstone", "dripstone_block": "packed_mud", "granite": "dripstone_block", "stone": "andesite", "andesite": "tuff"}[b]
                elif dessus[i, j, k] and w > .7: b = "coarse_dirt" if a > .5 else "gravel" if s.S[i - 1, j, k] else b
            s.W[p] = b
