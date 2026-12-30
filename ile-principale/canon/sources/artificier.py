#!/usr/bin/env python3
"""L'apparence de Boutefeu, le canonnier : une image de 64 x 64 dessinée case par case (il faut Pillow). Écrit donnees/boutefeu.png."""
import random
from pathlib import Path
from PIL import Image
R = random.Random(9); im = Image.new("RGBA", (64, 64))
PEAU, SUIE, BARBE, FEU, CUIR, TABLIER, CHEMISE, LUNETTE, VERRE, SLIME, PANTALON, GANT = "#D8A07A", "#6B5148", "#B8481E", "#E8752A", "#4A3222", "#7A5232", "#B9B2A2", "#C9973A", "#7CE0E8", "#79D24B", "#3B3F4A", "#2E2622"


def c(h, d=0): return (*[max(0, min(255, int(h[i:i + 2], 16) + d)) for i in (1, 3, 5)], 255)


def bloc(u, v, w, h, p, peint):
    """Les six faces d'un volume w x h x p, à l'endroit du modèle de joueur. peint(face, x, y) -> couleur ou None."""
    for face, x0, y0, l, k in (("dessus", u + p, v, w, p), ("dessous", u + p + w, v, w, p), ("droite", u, v + p, p, h), ("devant", u + p, v + p, w, h), ("gauche", u + p + w, v + p, p, h), ("dos", u + 2 * p + w, v + p, w, h)):
        for y in range(k):
            for x in range(l):
                q = peint(face, x, y)
                if q: im.putpixel((x0 + x, y0 + y), c(q, R.randint(-8, 8)))


def tete(f, x, y):
    if f == "dessus" or f == "dos" and y < 6: return CUIR
    if f in ("dessous", "dos"): return BARBE
    if f == "devant":
        if y < 2: return CUIR
        if y == 4: return {1: "#FFFFFF", 2: "#3A2A1C", 5: "#3A2A1C", 6: "#FFFFFF"}.get(x, PEAU)
        if y == 3 and x not in (0, 3, 4, 7): return FEU
        if y == 5: return "#C07C58" if x in (3, 4) else SUIE if x in (1, 6) else BARBE if x in (0, 7) else PEAU
        if y == 7 and x in (3, 4): return "#7C2E22"
        return BARBE if y > 5 else SUIE if (x, y) == (6, 2) else PEAU
    return CUIR if y < 3 else BARBE if y > 4 else PEAU


def lunettes(f, x, y):                                                       # relevées sur le front
    if f in ("dessus", "dessous"): return None
    if f == "devant" and y in (0, 1, 2) and x not in (3, 4): return VERRE if y == 1 and x in (1, 6) else LUNETTE
    if y == 1: return GANT
    if f == "devant" and y == 7 and x in (1, 3, 4, 6): return FEU            # la barbe roussie dépasse
    return None


def corps(f, x, y):
    if f in ("dessus", "dessous"): return CHEMISE
    if f == "devant" and 1 <= x <= 6 and y > 1:
        if (x, y) in ((2, 5), (2, 6), (3, 6), (5, 9), (5, 10)): return SLIME
        return CUIR if y == 7 else TABLIER
    if y == 7: return CUIR
    if y > 9: return PANTALON
    if f == "devant" and x in (1, 6) or f == "dos" and x in (y // 2, 7 - y // 2): return CUIR
    return CHEMISE


def bras(f, x, y):
    if f == "dessous" or y > 7 and f != "dessus": return GANT
    return CHEMISE if f == "dessus" or y < 5 else SUIE if (x + y) % 5 == 0 else PEAU


def jambe(f, x, y):
    if f == "dessous" or y > 7 and f != "dessus": return GANT
    if f == "devant" and y < 4: return SLIME if (x, y) == (1, 2) else TABLIER
    return PANTALON


bloc(0, 0, 8, 8, 8, tete); bloc(32, 0, 8, 8, 8, lunettes); bloc(16, 16, 8, 12, 4, corps)
bloc(40, 16, 4, 12, 4, bras); bloc(32, 48, 4, 12, 4, bras); bloc(0, 16, 4, 12, 4, jambe); bloc(16, 48, 4, 12, 4, jambe)
im.save(Path(__file__).resolve().parent / "donnees" / "boutefeu.png")
