#!/usr/bin/env python3
"""L'apparence de Ristourne, le marchand : une image de 64 x 64 dessinée case par case. Écrit donnees/marchand.png."""
import random
from PIL import Image
R = random.Random(4); im = Image.new("RGBA", (64, 64))
PEAU, BARBE, ROSE, PRUNE, CREME, OR, PANTALON, CUIR = "#D9A072", "#3A2230", "#D85888", "#5A2F4B", "#F2E2C4", "#F0B943", "#7A3358", "#4A2E22"


def c(h, d=0):
    v = [max(0, min(255, int(h[i:i + 2], 16) + d)) for i in (1, 3, 5)]; return (*v, 255)


def bloc(u, v, w, h, p, peint):
    """Les six faces d'un volume w x h x p, à l'endroit du modèle de joueur. peint(face, x, y) -> couleur ou None."""
    for face, x0, y0, l, k in (("dessus", u + p, v, w, p), ("dessous", u + p + w, v, w, p), ("droite", u, v + p, p, h), ("devant", u + p, v + p, w, h), ("gauche", u + p + w, v + p, p, h), ("dos", u + 2 * p + w, v + p, w, h)):
        for y in range(k):
            for x in range(l):
                q = peint(face, x, y, l, k)
                if q: im.putpixel((x0 + x, y0 + y), c(q, R.randint(-7, 7)))


def tete(f, x, y, l, k):
    if f in ("dessus", "dos") or y < 2: return BARBE
    if f == "dessous": return BARBE
    if f == "devant":
        if y == 4 and x in (1, 6): return "#FFFFFF"
        if y == 4 and x in (2, 5): return "#3B6E5A"
        if y == 3 and x in (1, 2, 5, 6): return BARBE
        if y == 5 and x in (3, 4): return "#C4865A"
        if y == 6 and x not in (0, 7): return BARBE                 # la moustache
        if y == 7: return BARBE if x in (0, 1, 2, 5, 6, 7) else "#B05848"
        return PEAU
    return BARBE if y > 5 or y > 3 and (x < 3 if f == "gauche" else x > 4) and y > 4 else PEAU


def turban(f, x, y, l, k):
    if f == "dessous": return None
    if f == "dessus": return ROSE if (x + y) % 3 else "#F08CB0"
    if y > 2: return None
    if f == "devant" and x in (3, 4) and y in (1, 2): return OR if y == 1 else "#7CE0C8"
    return "#F08CB0" if (x + y) % 3 == 0 else ROSE


def corps(f, x, y, l, k):
    if f in ("dessus", "dessous"): return PRUNE
    if y in (8, 9): return OR if f == "devant" and x in (3, 4) else CUIR
    if y > 9: return PANTALON
    if f == "devant": return CREME if x in (3, 4) or y == 0 and x in (2, 5) else OR if x in (2, 5) else PRUNE
    return PRUNE


def gilet(f, x, y, l, k):
    if f in ("dessus", "dessous") or y > 10: return None
    if f == "devant": return (OR if x in (2, 5) else PRUNE) if x not in (3, 4) and y < 8 else None
    return OR if y == 10 else PRUNE


def bras(f, x, y, l, k):
    if f == "dessous": return PEAU
    if f == "dessus": return CREME
    return CREME if y < 7 else OR if y == 7 else PEAU


def jambe(f, x, y, l, k):
    if f == "dessous": return CUIR
    return PANTALON if f == "dessus" or y < 7 else OR if y == 7 else CUIR


bloc(0, 0, 8, 8, 8, tete); bloc(32, 0, 8, 8, 8, turban); bloc(16, 16, 8, 12, 4, corps); bloc(16, 32, 8, 12, 4, gilet)
bloc(40, 16, 4, 12, 4, bras); bloc(32, 48, 4, 12, 4, bras); bloc(0, 16, 4, 12, 4, jambe); bloc(16, 48, 4, 12, 4, jambe)
manche = lambda f, x, y, l, k: CREME if f not in ("dessus", "dessous") and y < 6 else None
bloc(40, 32, 4, 12, 4, manche); bloc(48, 48, 4, 12, 4, manche)
im.save("donnees/marchand.png")
