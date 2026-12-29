"""Agrandissement de la carrière.  python tout.py [sortie.zip]"""
import sys, time, importlib.util
from monde2 import *
import marche, eau, ville, bateau, arbre
TEXTES = {"table-ville": ("Bourg-Pioche", "ville minière", "pirates bienvenus", "termites : non"), "large-bateau": ("La Grignoteuse", "bateau minier", "ne pas toucher", "à la foreuse"), "bout-bateau": ("La Grignoteuse", "bateau minier", "livraisons", "par ici"), "sud-arbre": ("Mine abandonnée", "trop de Piochons", "sous les racines", "demi-tour !"), "eau": ("Fosse inondée", "pompes en panne", "baignade", "à vos risques")}
def choisir(vu, A_ok, B, pente=.42):
    """Le meilleur départ de pont : case plate, atteinte à pied, la plus proche de B (liste de points)."""
    s = {(x, z): y for x, y, z in vu if y == int(y)}; best = None
    for (x, z), y in s.items():
        if not A_ok(x, z) or any(s.get((x + a, z + b)) != y for a in (-1, 0, 1) for b in (-1, 0, 1)): continue
        for p in B:
            L = math.hypot(x - p[0], z - p[2])
            if L > 6 and abs(y - 1 - p[1]) < pente * L and (best is None or L < best[0]): best = (L, (x, int(y) - 1, z), p)
    return best
def batir(quoi=("eau", "ville", "bateau", "arbre")):
    m = M2(); m.portes = []; m.panneaux = {}; y0 = next(y for y in range(256, 240, -1) if marche.hauteur(m.lire(-258, y, -18)) == 1) + 1.0
    vu = marche.parcourir(m.lire, (-258, y0, -18), (-560, -255, -200, 0)); m.vu0 = vu; m.ponts = []
    def relier(nom, zone, B):
        r = choisir(vu, zone, B)
        if not r: print("PAS DE PONT", nom); return
        m.ponts.append((nom, r[1], r[2])); pont(m, r[1], r[2])
    if "ville" in quoi:
        ville.batir(m); s = m.sol_ville; b = max(z for x, z in s if x == -450) - 1; relier("table-ville", lambda x, z: -478 < x < -440 and z < -140, [(-450, 250, b)])
    if "bateau" in quoi:
        bateau.batir(m); relier("large-bateau", lambda x, z: x < -500 and z < -120, [bateau.ouvrir(m, z, 1) for z in (-137,)])
        relier("bout-bateau", lambda x, z: x < -515 and z > -80, [bateau.ouvrir(m, -98, 1)])
    if "arbre" in quoi:
        sol, fond, top = arbre.batir(m); arbre.plateforme(m, top); arbre.entree(m, sol, fond); arbre.vieillir(m, vu)
        relier("sud-arbre", lambda x, z: -441 < x < -411 and z > -40, [(x, y, z) for (x, z), y in sol.items() if y == 252 and x > -450 and all(sol.get((x + a, z + b)) == 252 for a in range(-2, 3) for b in range(-2, 3))])
    for k, (nom, A, B) in enumerate(m.ponts):                                 # un écriteau à chaque arrivée
        if nom not in TEXTES: continue
        L = math.dist(A, B); u, w = (B[0] - A[0]) / L, (B[2] - A[2]) / L; rot = round(math.degrees(math.atan2(u, -w)) / 22.5) % 16
        for d in (3, 4, -3, -4, 5, -5):
            x, z = round(B[0] + 1.5 * u - d * w), round(B[2] + 1.5 * w + d * u); y = m.dessus(x, z, B[1] + 1, B[1] - 3)
            if 0 < y < B[1] + 1 and plein(m.lire(x, y, z)) and m.vide(x, y + 1, z) and m.vide(x, y + 2, z): m.mettre(x, y + 1, z, f"spruce_sign[rotation={rot},waterlogged=false]"); m.panneaux[x, y + 1, z] = TEXTES[nom]; break
        else: print("pas de place pour l'écriteau", nom)
    raccords(m)
    if "eau" in quoi:
        eau.batir(m); c = m.reperes["eau"][2]; s = {(int(x), int(y), int(z)) for x, y, z in vu if y in (246, 247) and plein(m.lire(x, int(y) - 1, z)) and m.vide(x, int(y), z)}
        p = min(s, key=lambda p: (math.dist(p, (c[0], 246, c[2 - 1])), p)); m.mettre(*p, "spruce_sign[rotation=0,waterlogged=false]"); m.panneaux[p] = TEXTES["eau"]
    m.W = {p: b for p, b in m.W.items() if b != m.avant(*p) and norme(m.avant(*p)) != norme(b)}
    return m
def controle(m):
    y0 = next(y for y in range(256, 240, -1) if marche.hauteur(m.lire(-258, y, -18)) == 1) + 1.0
    vu = marche.parcourir(m.lire, (-258, y0, -18), (-680, -255, -300, 60)); P = {}
    for x, y, z in vu: P.setdefault((x, z), []).append(y)
    zones = {"ville basse": (-495, -405, 251, 253, -270, -185), "ville terrasse": (-495, -405, 255, 256, -270, -230), "ville haute": (-445, -405, 259, 260, -270, -240), "fond du puits": (-440, -420, 235, 243, -262, -190), "pont du bateau": (-588, -560, 253, 253.5, -180, -85), "cale": (-586, -562, 243, 246, -175, -90), "château avant": (-586, -562, 258, 258.5, -180, -160), "château arrière": (-586, -562, 259, 259.5, -108, -84), "arbre, pied": (-490, -435, 252, 256, -35, 20), "arbre, plate-forme": (-476, -448, 279, 279.5, -23, 6), "arbre, fond": (-475, -450, 237, 237.5, -22, 6)}
    for n, (a, b, c, d, e, f) in zones.items(): print(n, sum(1 for x, y, z in vu if a <= x <= b and c <= y <= d and e <= z <= f))
    print("portes atteintes", sum(any(abs(y - q[1] - 1) <= .5 for y in P.get((q[0], q[2]), [])) for q in m.portes), "/", len(m.portes), [q for q in m.portes if not P.get((q[0], q[2]))])
    perdu = [p for p in m.vu0 if p not in vu and base(m.lire(p[0], int(p[1]) - 1, p[2])) != "water"]; noye = [p for p in perdu if base(m.lire(p[0], int(p[1]), p[2])) == 'water' or 'waterlogged=true' in m.lire(p[0], int(p[1]), p[2]) or base(m.lire(p[0], int(p[1]), p[2])) in ('seagrass', 'sea_pickle')]; sec = [p for p in perdu if p not in noye]; print('perdues : sous l\'eau', len(noye), 'au sec', len(sec), sec[::max(1, len(sec) // 12)])
    x, y, z = m.reperes["fond du puits"]; w = marche.parcourir(m.lire, (x, float(y), z), (-500, -400, -300, -180)); print("puits : du fond jusqu'en haut", sum(b == 259 for a, b, c in w), "galerie", len({(a, c) for a, b, c in w if b < 244}))
    return vu
if __name__ == "__main__":
    t = time.time(); m = batir(); print(len(m.W), "blocs", round(time.time() - t), "s", m.reperes, m.ponts, sep="\n"); controle(m)
    json.dump({f"{x} {y} {z}": b for (x, y, z), b in m.W.items()}, open("/root/w/blocs2.json", "w")); import pickle; pickle.dump(m.W, open("/root/w/m2.pkl", "wb"))
    if len(sys.argv) > 1:
        import paquet2; print(paquet2.fabriquer(m, sys.argv[1])[1:])
