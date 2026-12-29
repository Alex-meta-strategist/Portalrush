#!/usr/bin/env python3
"""Les images et les modèles 3D : extracteur, cristaux, table, Facette (il faut Pillow).  python images.py  ->  textures/assets/extracteur"""
import json, math, random, shutil
from pathlib import Path
from PIL import Image
S = Path(__file__).resolve().parent / "textures/assets/extracteur"; shutil.rmtree(S, ignore_errors=True); R = random.Random(5)
def c(h, d=0): return (*[max(0, min(255, int(h[i:i + 2], 16) + d)) for i in (1, 3, 5)], 255)
def ecrire(p, o):
    p = S / p; p.parent.mkdir(parents=True, exist_ok=True)
    o.save(p) if hasattr(o, "save") else p.write_text(json.dumps(o, separators=(",", ":")))
# sombre, moyen, clair, éclat
TEINTES = {"nether": ("#7E2410", "#D8501C", "#FF8A3C", "#FFE08A"), "end": ("#4A2A80", "#8E55D8", "#C58BFF", "#F2E0FF"), "sift": ("#8A3050", "#E0607E", "#FF9DB4", "#FFE8EE"), "sculk": ("#0C4A5A", "#1899A6", "#35DCE0", "#D0FFFA"), "prisme": ("#5C48A8", "#8F78E0", "#BBA8FF", "#F0EAFF")}

# ---------------------------------------------------------------- images 2D de l'inventaire, 16 x 16
CRISTAL = """
.......kk.......
......k43k......
.....k4432k.....
.....k4332k.....
....k443322k....
....k433322k....
..k.k433322k....
.k4kk433221k.k..
.k43k433221kk3k.
.k432k33221k432k
.k432k33221k432k
.k332k32221k322k
..k32k32211k321k
..k321k2211k21k.
...kkkkk11kkkk..
.......kkk......"""
MACHINE = """
.......44.......
......4433......
......4332......
.......32.......
....g..32..g....
....ggk..kgg....
...kGGGGGGGGk...
..kcCCCCCCCCck..
wwkCkkkkkkkkCkww
wWkCk4o33ookCkWw
wokCkoo3oOokCkow
wWkCkOooOOOkCkWw
wwkckkkkkkkkckww
WWkccncecscuckWW
kkssssssssssssk.
.kSSSSSSSSSSSSk."""
def grille(t, pal):
    im = Image.new("RGBA", (16, 16))
    for y, l in enumerate(t.strip("\n").split("\n")):
        for x, q in enumerate(l):
            if q in pal: im.putpixel((x, y), c(pal[q]))
    return im
for e, (a, b, d, f) in TEINTES.items():
    if e == "prisme": continue
    n = tuple(int(a[i:i + 2], 16) // 2 for i in (1, 3, 5)); ecrire(f"textures/item/cristal_{e}.png", grille(CRISTAL, {"k": "#%02x%02x%02x" % n, "1": a, "2": b, "3": d, "4": f}))
ecrire("textures/item/extracteur.png", grille(MACHINE, {"k": "#241C22", "4": "#FFFFFF", "3": "#D8C8FF", "2": "#9A7CE0", "g": "#E8B84A", "G": "#C98A20", "c": "#8A4A2C", "C": "#D07A48", "o": "#FFB040", "O": "#E07020", "w": "#A87244", "W": "#6B4326", "n": "#FF7A33", "e": "#C58BFF", "s": "#5A5E6A", "u": "#2FD6DC", "S": "#3C3F4A"}))

# ---------------------------------------------------------------- la palette des modèles : seize matières de 16 x 16
MAT = ["pierre", "cuivre", "cuivre2", "or", "fer", "noir", "lueur", "bois", "velours", "nether", "end", "sift", "sculk", "prisme", "bois2", "verre"]
pal = Image.new("RGBA", (64, 64)); px = pal.load()
BASE = dict(pierre="#4A4D58", cuivre="#C87446", cuivre2="#8E4A2E", or_="#E2AE40", fer="#A8AEB8", noir="#26222C", bois="#7A5030", velours="#3E2A66", bois2="#4E3220")
for i, m in enumerate(MAT):
    ox, oy = i % 4 * 16, i // 4 * 16
    for x in range(16):
        for y in range(16):
            if m in TEINTES:                                    # facettes : clair en haut à gauche
                t = TEINTES[m]; k = (x * 1.3 + y) / 34 + (.18 if (x // 4 + y // 6) % 2 else 0); q = c(t[3] if k < .16 else t[2] if k < .5 else t[1] if k < .92 else t[0], R.randint(-5, 5))
            elif m == "lueur": d = math.hypot(x - 7.5, y - 9); q = c("#FFE9A0" if d < 3 else "#FFB648" if d < 6 else "#E8802A" if d < 8.5 else "#A8481C", R.randint(-8, 8))
            elif m == "verre": q = c("#BFE8F0" if x + y in (9, 10, 14) else "#5A8C9C", R.randint(-4, 4))
            else:
                h = BASE["or_" if m == "or" else m]; d = R.randint(-6, 6)
                if m in ("cuivre", "cuivre2"): d += 14 if y % 8 == 0 else -14 if y % 8 == 7 else 0
                if m == "pierre": d += -16 if (y % 8 == 7 or (x + (y // 8) * 4) % 8 == 7) else 0
                if m in ("bois", "bois2"): d += -14 if y % 4 == 3 else R.randint(-6, 6)
                if m in ("or", "fer"): d += 20 if y % 6 == 0 else -14 if y % 6 == 5 else 0
                q = c(h, d)
            px[ox + x, oy + y] = q
ecrire("textures/item/matieres.png", pal)

LUMIERE = {"lueur", "nether", "end", "sift", "sculk", "prisme"}
def cube(a, b, m, rot=None, faces=None):
    """De a à b, en seizièmes de bloc. La texture garde la même finesse que les blocs du jeu."""
    o = MAT.index(m); ox, oy = o % 4 * 4, o // 4 * 4; f = {}
    d = [b[i] - a[i] for i in range(3)]
    for n, (w, h) in dict(north=(d[0], d[1]), south=(d[0], d[1]), east=(d[2], d[1]), west=(d[2], d[1]), up=(d[0], d[2]), down=(d[0], d[2])).items():
        if faces and n not in faces: continue
        w, h = (16, 16) if m == "lueur" else (min(16, max(1, w)), min(16, max(1, h))); a_, b_ = (min(6, 16 - w), min(5, 16 - h)) if m in TEINTES and max(w, h) < 5 else (0, 0); f[n] = {"uv": [ox + a_ / 4, oy + b_ / 4, ox + (a_ + w) / 4, oy + (b_ + h) / 4], "texture": "#m"}
    e = {"from": a, "to": b, "faces": f}
    if rot: e["rotation"] = {"origin": rot[2], "axis": rot[0], "angle": rot[1]}
    if m in LUMIERE: e["light_emission"] = 10; e["shade"] = m != "lueur"
    return e
def cristal(x, y, z, r, h, m, rot=None):
    """Un prisme pointu : trois étages, le dernier plus fin."""
    L = []
    for q, y0, y1 in ((r, y, y + h * .62), (r * .68, y + h * .62, y + h * .84), (r * .34, y + h * .84, y + h)): L.append(cube([x - q, y0, z - q], [x + q, y1, z + q], m, rot))
    return L
def modele(nom, L, disp=None): ecrire(f"models/item/{nom}.json", {"textures": {"m": "extracteur:item/matieres", "particle": "extracteur:item/matieres"}, "elements": L, **({"display": disp} if disp else {})})

# ---------------------------------------------------------------- l'extracteur : le nord est l'avant ; les deux coffres sont de vrais coffres
E = [cube([0, 0, 0], [16, 3, 16], "pierre"), cube([1, 3, 1], [15, 4, 15], "or"), cube([2, 4, 2], [14, 12, 14], "cuivre")]
for x in (0, 13):
    for z in (0, 13): E.append(cube([x, 3, z], [x + 3, 13, z + 3], "cuivre2"))
E += [cube([3, 5, 1], [13, 11, 2], "fer"), cube([4, 6, .6], [12, 10, 1], "lueur"), cube([0, 13, 0], [16, 15, 16], "cuivre2"), cube([2, 15, 2], [14, 16, 14], "or"), cube([4, 16, 4], [12, 16.6, 12], "noir")]
for i, e in enumerate(("nether", "end", "sift", "sculk")): E.append(cube([2.5 + i * 3, 13.2, -.5], [4.5 + i * 3, 14.8, 0], e))
for x0, x1 in ((-1.2, 2), (14, 17.2)): E += [cube([x0, 5, 5], [x1, 11, 11], "cuivre"), cube([x0 if x0 < 0 else 16, 4, 4], [0 if x0 < 0 else x1, 12, 12], "or")]
for x, z, ax, s in ((8, 2.5, "x", 22.5), (8, 13.5, "x", -22.5), (2.5, 8, "z", -22.5), (13.5, 8, "z", 22.5)): E.append(cube([x - .8, 16, z - .8], [x + .8, 22, z + .8], "or", (ax, s, [x, 16, z])))
for x, z in ((3, 14), (13, 14)): E += [cube([x - 1, 15, z - 1], [x + 1, 21, z + 1], "cuivre"), cube([x - 1.4, 20, z - 1.4], [x + 1.4, 21.4, z + 1.4], "cuivre2")]
modele("extracteur_pose", E)
PETIT = lambda e, y=0, fp=1.1: {"thirdperson_righthand": {"rotation": [75, 45, 0], "translation": [0, 2.5, 0], "scale": [e] * 3}, "thirdperson_lefthand": {"rotation": [75, 45, 0], "translation": [0, 2.5, 0], "scale": [e] * 3},
    "firstperson_righthand": {"rotation": [0, 215, 0], "translation": [0, y, 0], "scale": [e * fp] * 3}, "firstperson_lefthand": {"rotation": [0, 215, 0], "translation": [0, y, 0], "scale": [e * fp] * 3}, "ground": {"translation": [0, 3, 0], "scale": [e] * 3}, "fixed": {"scale": [e * 1.6] * 3}, "head": {"translation": [0, 14, 0]}}
modele("extracteur_tenu", E + cristal(8, 18, 8, 2.6, 9, "prisme"), PETIT(.32, 2, .7))
modele("prisme", cristal(8, 8, 8, 2.6, 7, "prisme") + [cube([5.4 + .8, 5.5, 6.2], [9.8, 8, 9.8], "prisme"), cube([7.2, 4, 7.2], [8.8, 5.5, 8.8], "prisme")])
for e in ("nether", "end", "sift", "sculk"):
    modele(f"cristal_{e}_3d", cristal(8, 2, 8, 2.2, 12, e) + cristal(5, 2, 8.6, 1.4, 7, e, ("z", 22.5, [5, 2, 8.6])) + cristal(11, 2, 7.4, 1.4, 8, e, ("z", -22.5, [11, 2, 7.4])) + [cube([4.4, 1, 5.4], [11.6, 2.6, 10.6], e)], PETIT(.5, 2))
    ecrire(f"models/item/cristal_{e}.json", {"parent": "minecraft:item/generated", "textures": {"layer0": f"extracteur:item/cristal_{e}"}})
ecrire("models/item/extracteur.json", {"parent": "minecraft:item/generated", "textures": {"layer0": "extracteur:item/extracteur"}})

# ---------------------------------------------------------------- la table de sertissage, large d'un bloc et demi ; le nord est l'avant
T = [cube([-3, 12, 1], [19, 14, 15], "bois"), cube([-4, 14, 0], [20, 15, 16], "bois2"), cube([1, 15, 3], [15, 15.5, 13], "velours"), cube([-2, 5, 2], [18, 6, 14], "bois2")]
for x in (-3, 16):
    for z in (1, 12): T.append(cube([x, 0, z], [x + 3, 12, z + 3], "bois2"))
T += [cube([-4.2, 13.8, -.2], [-2, 15.2, 2], "or"), cube([18, 13.8, -.2], [20.2, 15.2, 2], "or"), cube([5, 15.5, 6], [11, 17, 11], "pierre"), cube([6, 17, 7], [10, 17.6, 10], "or")]
T += [cube([12.6, 15.5, 11], [13.6, 24, 12], "fer"), cube([8, 23, 11.1], [13.6, 24, 11.9], "fer"), cube([6.2, 21.6, 8.8], [9.8, 22.4, 12.4], "or"), cube([6.7, 21.5, 9.3], [9.3, 22.5, 11.9], "verre")]
for i, (e, x, z) in enumerate((("nether", -1.5, 5), ("end", -1.5, 11), ("sift", 17.5, 5), ("sculk", 17.5, 11))): T += [cube([x - 1.7, 15, z - 1.7], [x + 1.7, 15.8, z + 1.7], "or")] + cristal(x, 15.8, z, 1.2, 6, e)
T += [cube([2, 15.5, 5], [3, 16.2, 11], "bois"), cube([1.4, 15.5, 4], [3.6, 17.2, 6], "fer"), cube([0, 6, 5], [5, 9, 11], "cuivre"), cube([11, 6, 5], [16, 10, 11], "bois")]
modele("table", T)
def simple(n, m): ecrire(f"items/{n}.json", {"model": {"type": "minecraft:model", "model": f"extracteur:item/{m}"}})
def double(n, m2, m3): ecrire(f"items/{n}.json", {"model": {"type": "minecraft:select", "property": "minecraft:display_context", "cases": [{"when": "gui", "model": {"type": "minecraft:model", "model": f"extracteur:item/{m2}"}}], "fallback": {"type": "minecraft:model", "model": f"extracteur:item/{m3}"}}})
for n, m in (("machine", "extracteur_pose"), ("prisme", "prisme"), ("table", "table")): simple(n, m)
double("extracteur", "extracteur", "extracteur_tenu")
for e in ("nether", "end", "sift", "sculk"): double(f"cristal_{e}", f"cristal_{e}", f"cristal_{e}_3d")

# ---------------------------------------------------------------- Facette, la lapidaire du bateau : chignon argenté, loupe à l'œil, tablier violet, gants de cuir
im = Image.new("RGBA", (64, 64))
def bloc(u, v, w, h, p, peint):
    for face, x0, y0, l, k in (("dessus", u + p, v, w, p), ("dessous", u + p + w, v, w, p), ("droite", u, v + p, p, h), ("devant", u + p, v + p, w, h), ("gauche", u + p + w, v + p, p, h), ("dos", u + 2 * p + w, v + p, w, h)):
        for y in range(k):
            for x in range(l):
                q = peint(face, x, y)
                if q: im.putpixel((x0 + x, y0 + y), c(q, R.randint(-6, 6)))
PEAU, CHEV, CHEV2, ROBE, ROBE2, TABLIER, OR, CUIR, VERRE = "#B87A54", "#D8D4E4", "#A8A2BE", "#3A3560", "#2A2648", "#7A4FC0", "#E8B84A", "#5A3A24", "#7CF0F0"
def tete(f, x, y):
    if f == "dessus": return CHEV2 if x in (3, 4) else CHEV
    if f == "dessous": return PEAU
    if f == "devant":
        if y < 2 or y == 2 and x in (0, 1, 6, 7) or x in (0, 7) and y < 6: return CHEV if (x + y) % 3 else CHEV2
        if y == 4: return {1: "#FFFFFF", 2: "#4A3A7A", 5: OR, 6: VERRE}.get(x, PEAU)
        if y in (3, 5) and x in (5, 6): return OR
        if y == 6 and x in (3, 4): return "#8E3E48"
        return PEAU
    if f in ("droite", "gauche") and y > 4 and (x < 3 if f == "gauche" else x > 4): return OR if y == 6 and x in (2, 5) else PEAU
    return CHEV if (x * 2 + y) % 5 else CHEV2
def chignon(f, x, y):
    if f == "dessus" and 2 <= x <= 5 and y < 5: return CHEV2 if (x + y) % 2 else CHEV
    if f == "dos" and 1 <= y <= 4 and 2 <= x <= 5: return CHEV if (x + y) % 2 else CHEV2
    if f != "dessous" and f != "dessus" and y == 1: return OR if f == "devant" and x == 5 else "#4A2A80"
def corps(f, x, y):
    if f in ("dessus", "dessous"): return ROBE
    if y == 8: return OR if f == "devant" and x in (3, 4) else CUIR
    if f == "devant" and 1 <= x <= 6 and y > 2: return {(2, 5): "#FF8A3C", (3, 5): "#C58BFF", (4, 5): "#FF9DB4", (5, 5): "#35DCE0"}.get((x, y), TABLIER)
    if f == "devant" and y < 2 and x in (3, 4): return OR if y else PEAU
    if f == "dos" and x in (y // 2, 7 - y // 2) and y < 8: return TABLIER
    return ROBE if y % 4 else ROBE2
bras = lambda f, x, y: CUIR if f == "dessous" or y > 7 and f != "dessus" else OR if y == 7 and f != "dessus" else ROBE if y % 4 else ROBE2
jambe = lambda f, x, y: CUIR if f == "dessous" or y > 8 and f != "dessus" else TABLIER if f == "devant" and y < 6 else ROBE2
bloc(0, 0, 8, 8, 8, tete); bloc(32, 0, 8, 8, 8, chignon); bloc(16, 16, 8, 12, 4, corps)
bloc(40, 16, 3, 12, 4, bras); bloc(32, 48, 3, 12, 4, bras); bloc(0, 16, 4, 12, 4, jambe); bloc(16, 48, 4, 12, 4, jambe)
ecrire("textures/entity/facette.png", im)
print(sum(f.is_file() for f in S.rglob("*")), "fichiers")
