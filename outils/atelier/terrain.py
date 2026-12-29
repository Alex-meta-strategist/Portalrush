"""Un point de départ pour le terrain d'une île : plaine vallonnée, dessous rocheux, gros rochers.

    python terrain.py ../Portalrush-brumelune --taille 350 --graine 7

Écrit <île>/monde/ (le monde vierge), <île>/images/plan.png (pour vérifier d'un coup d'œil) et terrain.npz à côté de
l'île (volume, noms, hauteurs), que les bâtiments et le placement des monstres réutilisent.
Chaque île mérite son propre relief : copie ce fichier dans un dossier de travail, change PALETTE et les
fonctions, garde ecrire_monde().
"""
import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ni

from monde import ecrire_monde

BASE, NY = 100, 176        # hauteur moyenne du sol, hauteur du volume (y de 0 à 175)
PALETTE = {                # bloc : couleur sur le plan
    "air": (120, 170, 220), "grass_block": (104, 142, 62), "moss_block": (88, 110, 44), "dirt": (134, 96, 67), "mossy_cobblestone": (110, 121, 94), "cobblestone": (127, 127, 127),
    "stone": (125, 125, 125), "andesite": (136, 136, 137), "tuff": (108, 109, 102), "deepslate": (80, 80, 82), "cobbled_deepslate": (77, 77, 80), "smooth_basalt": (72, 72, 78)}
SOL = ["cobblestone", "mossy_cobblestone", "grass_block", "moss_block"]                          # du chemin de pierres au pré
DESSOUS = ["smooth_basalt", "cobbled_deepslate", "deepslate", "tuff", "stone", "andesite"]       # du plus sombre au plus clair


def bruit(forme, echelle, graine, octaves=3):
    r, out, a, t = np.random.default_rng(graine), np.zeros(forme), 1., 0.
    for o in range(octaves):
        e = echelle / 2 ** o
        g = r.standard_normal([int(np.ceil(n / e)) + 4 for n in forme])
        out += a * ni.map_coordinates(g, np.meshgrid(*[np.arange(n) / e + 1 for n in forme], indexing="ij"), order=3, mode="nearest")
        t += a * a
        a *= .5
    return out / np.sqrt(t) / .62


def contour(N, g):
    """Bord irrégulier, d'un seul tenant, qui mesure exactement N sur N."""
    P = int(N * 1.26)
    c = np.arange(P) - P / 2 + .5
    Z, X = np.meshgrid(c, c, indexing="ij")
    n1, n2 = bruit((P, P), N * .3, g + 1, 1), bruit((P, P), N * .125, g + 2, 2)
    ax = az = N * .49
    ox = oz = 0.
    for _ in range(60):
        m = 1 - (np.abs((X - ox) / ax) ** 2.7 + np.abs((Z - oz) / az) ** 2.7) ** (1 / 2.7) + .06 * n1 + .034 * n2 > 0
        for flou in (0, 5):                                          # un seul morceau, puis un bord adouci
            m = ni.gaussian_filter(m.astype(float), flou) > .5 if flou else m
            l, _ = ni.label(m)
            m = l == l[P // 2, P // 2]
        m = ni.binary_fill_holes(m)
        z, x = np.where(m)
        lx, lz = np.ptp(x) + 1, np.ptp(z) + 1
        mx, mz = (x.min() + x.max() + 1) / 2 - P / 2, (z.min() + z.max() + 1) / 2 - P / 2
        if abs(lx - N) <= 2 and abs(lz - N) <= 2 and abs(mx) < 1.5 and abs(mz) < 1.5:
            break
        ax, az, ox, oz = ax * (1 + (N / lx - 1) * .35), az * (1 + (N / lz - 1) * .35), ox - mx * .35, oz - mz * .35
    m = m[z.min():z.max() + 1, x.min():x.max() + 1]                  # les derniers blocs d'écart sont absorbés par l'étirement
    return m[(np.arange(N) * lz // N)[:, None], (np.arange(N) * lx // N)[None]]

def fabriquer(N, g, rochers):
    r, noms = np.random.default_rng(g), list(PALETTE)
    I = {b: i for i, b in enumerate(noms)}
    m = contour(N, g)
    d = ni.distance_transform_edt(np.pad(m, 1))[1:-1, 1:-1]          # distance au bord
    h = BASE + 3.2 * bruit((N, N), 70, g + 3) + .9 * bruit((N, N), 24, g + 4, 2) - 7.5 * np.clip((13 + 4 * bruit((N, N), 25, g + 5, 2) - d) / 13, 0, 1.12) ** 2
    haut = np.where(m, ni.median_filter(np.round(h).astype(int), 5), 0)
    ep = 4 + (17 * (1 - np.exp(-d / 5)) + 54 * (1 - np.exp(-np.clip(d - 8, 0, None) / 46))) * (1 + np.clip(.17 * bruit((N, N), 46, g + 6), -.3, .3)) + 8 * (1 - np.abs(bruit((N, N), 30, g + 7, 2))) * np.clip(d / 25, 0, 1)
    bas = np.maximum(np.round(haut - np.clip(ni.gaussian_filter(ep, 1.2), 3, None)).astype(int), 8)
    Y = np.arange(NY)[:, None, None]
    plein, V = (Y <= haut) & (Y >= bas) & m, np.zeros((NY, N, N), np.uint16)
    q = np.clip(((bruit((NY, N, N), 34, g + 8, 2) + (Y - 70) * .012 + 1.5) / 3 * len(DESSOUS) + r.uniform(-.28, .28, V.shape)).astype(int), 0, len(DESSOUS) - 1)
    V[plein] = np.array([I[b] for b in DESSOUS])[q][plein]
    V[plein & (haut - Y <= 3)] = I["dirt"]
    veines = np.minimum(np.abs(bruit((N, N), 31, g + 9, 1)), 1.35 * np.abs(bruit((N, N), 25, g + 10, 1))) + r.normal(0, .022, (N, N))
    sol = np.array([I[b] for b in SOL])[np.digitize(veines, [.075, .17, .9])]
    zi, xi = np.indices((N, N))
    V[haut, zi, xi] = np.where(m, sol, 0)
    poses = []                                                       # rochers : gros d'abord, jamais au bord ni au centre
    for R in [8.] * 3 + [6.] * 7 + [4.4] * 13 + [3.1] * 20 + [2.] * 22 if rochers else []:
        for _ in range(600):
            x, z = r.uniform(8, N - 8, 2)
            if d[int(z), int(x)] < R + 5 or np.hypot(x - N / 2, z - N / 2) < R + 13 or any(np.hypot(x - a, z - b) < (R + c) * 1.25 + (7 if R > 4 else 3) for a, b, c in poses):
                continue
            poses.append((x, z, R))
            break
    for x, z, R in poses:
        H, e, xi_, zi_ = R * r.uniform(.95, 1.35), int(R * 1.7) + 2, int(x), int(z)
        s = haut[zi_ - 2:zi_ + 3, xi_ - 2:xi_ + 3].min()
        x0, x1, z0, z1, y0, y1 = max(0, xi_ - e), min(N, xi_ + e + 1), max(0, zi_ - e), min(N, zi_ + e + 1), s - 3, int(s + H * 1.4 + 3)
        yy, zz, xx = np.meshgrid(np.arange(y0, y1), np.arange(z0, z1), np.arange(x0, x1), indexing="ij")
        py = yy - (s + H * .3)
        pen, t = r.uniform(-.45, .45, 2), r.uniform(0, np.pi)
        px, pz = xx + .5 - x - pen[0] * py, zz + .5 - z - pen[1] * py
        qx, qz = px * np.cos(t) + pz * np.sin(t), -px * np.sin(t) + pz * np.cos(t)
        dans = np.abs(qx / (R * 1.12)) ** 3.6 + np.abs(qz / (R * 1.12 * r.uniform(.78, 1))) ** 3.6 + np.abs(py / (H * .82)) ** 3.6 < 1
        for _ in range(6):                                           # facettes
            n = r.normal(size=3)
            n[1] = abs(n[1]) * .55
            n /= np.linalg.norm(n)
            dans &= qx / R * n[0] + qz / R * n[2] + py / (H * .75) * n[1] < r.uniform(.72, 1)
        bloc = V[y0:y1, z0:z1, x0:x1]
        neuf = dans & ((bloc == 0) | (yy >= haut[z0:z1, x0:x1][None] - 1))
        bloc[neuf] = np.where((yy - haut[z0:z1, x0:x1][None] <= 1) & (r.random(dans.shape) < .4), I["mossy_cobblestone"], I["stone"])[neuf]
    enterre = (V[1:] > 0) & (V[:-1] == I["grass_block"])
    V[:-1][enterre] = I["dirt"]
    l, n = ni.label(V > 0)
    if n > 1:                                                        # miettes de rocher en l'air
        V[l != np.argmax(np.bincount(l.ravel())[1:]) + 1] = 0
    return V, noms, m, haut


def plan(V, noms, chemin):
    """Vue de dessus ombrée, et coupe au milieu."""
    N, C = V.shape[1], np.array([PALETTE[n] for n in noms], float)
    dessus = V.shape[0] - 1 - np.argmax((V > 0)[::-1], 0)
    vide = ~(V > 0).any(0)
    im = C[np.take_along_axis(V, dessus[None], 0)[0]]
    im *= np.clip(1 + .09 * (np.roll(dessus, 1, 0) * -1. + dessus), .6, 1.35)[..., None]
    im[vide] = PALETTE["air"]
    coupe = C[V[::-1, N // 2]]
    Image.fromarray(np.clip(np.concatenate([im, coupe]), 0, 255).astype(np.uint8)).resize((N * 2, (N + V.shape[0]) * 2), Image.NEAREST).save(chemin)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("ile")
    p.add_argument("--taille", type=int, default=350)
    p.add_argument("--graine", type=int, default=1)
    p.add_argument("--sans-rochers", action="store_true")
    p.add_argument("--modele", default="", help="monde dont on reprend les règles (défaut : ../Portalrush-pierrame/monde)")
    a = p.parse_args()
    ile = Path(a.ile)
    fiche = json.loads((ile / "ile.json").read_text("utf8"))
    V, noms, m, haut = fabriquer(a.taille, a.graine, not a.sans_rochers)
    (ile / "images").mkdir(exist_ok=True)
    plan(V, noms, ile / "images/plan.png")
    c = a.taille // 2
    D = fiche["depart"]
    if D.get("y") is None:                                           # départ au centre tant que rien n'est choisi
        D.update(x=0, y=int(haut[c, c]) + 1, z=0)
        (ile / "ile.json").write_text(json.dumps(fiche, ensure_ascii=False, indent=2) + "\n", "utf8")
    ecrire_monde(V, noms, a.modele or ile.parent / "Portalrush-pierrame/monde", ile / "monde", fiche["nom"], (D["x"], D["y"], D["z"], D.get("yaw", 0)), (-c, 0, -c))
    np.savez_compressed(ile.parent / f"terrain-{fiche['id']}.npz", volume=V, noms=np.array(noms), terre=m, haut=haut, coin=np.array([-c, 0, -c]))
    print(f"Île de {np.ptp(np.where(m)[1]) + 1} sur {np.ptp(np.where(m)[0]) + 1} blocs, {int((V > 0).sum())} blocs posés. Départ : {D['x']} {D['y']} {D['z']}. Plan : {ile / 'images/plan.png'}")
