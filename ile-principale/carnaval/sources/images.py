#!/usr/bin/env python3
"""Dessine les peaux, la Marotte et le bonnet du carnaval (il faut Pillow).  python images.py"""
import json, random
from pathlib import Path
from PIL import Image
A = Path(__file__).resolve().parent / "textures/assets/carnaval"; R = random.Random(4)
def c(h, d=0): return (*[max(0, min(255, int(h[i:i + 2], 16) + d)) for i in (1, 3, 5)], 255)
def ecrire(p, o):
    p = A / p; p.parent.mkdir(parents=True, exist_ok=True)
    o.save(p) if hasattr(o, "save") else p.write_text(json.dumps(o, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
def bloc(im, u, v, w, h, p, peint, bruit=6):
    for face, x0, y0, l, k in (("dessus", u + p, v, w, p), ("dessous", u + p + w, v, w, p), ("droite", u, v + p, p, h), ("devant", u + p, v + p, w, h), ("gauche", u + p + w, v + p, p, h), ("dos", u + 2 * p + w, v + p, w, h)):
        for y in range(k):
            for x in range(l):
                q = peint(face, x, y)
                if q: im.putpixel((x0 + x, y0 + y), c(q, R.randint(-bruit, bruit)))
def peau(nom, tete, chapeau, corps, brasd, brasg, jambed, jambeg, veste=None):
    im = Image.new("RGBA", (64, 64))
    bloc(im, 0, 0, 8, 8, 8, tete); bloc(im, 32, 0, 8, 8, 8, chapeau); bloc(im, 16, 16, 8, 12, 4, corps)
    bloc(im, 40, 16, 4, 12, 4, brasd); bloc(im, 32, 48, 4, 12, 4, brasg); bloc(im, 0, 16, 4, 12, 4, jambed); bloc(im, 16, 48, 4, 12, 4, jambeg)
    if veste: bloc(im, 16, 32, 8, 12, 4, veste)
    ecrire(f"textures/entity/{nom}.png", im)

# ---- Grelotin : teint de craie, cheveux roux, costume mi-noir mi-rouge à losanges et boutons d'or
NOIR, ROUGE, OR, CRAIE, ROUX, GANT = "#2B2630", "#A32A34", "#E0B040", "#E9DCCB", "#B5481F", "#F0E8D8"
def g_tete(f, x, y):
    if f == "dessus": return ROUX
    if f == "dessous": return CRAIE
    if f == "dos": return ROUX if y < 7 else CRAIE
    if f in ("droite", "gauche"): return ROUX if y < 3 or (y < 6 and (x < 3 if f == "gauche" and False else x < 3 if f == "droite" else x > 4)) else CRAIE
    if y == 0 or (y == 1 and x in (0, 2, 5, 7)): return ROUX
    if y == 2 and x in (1, 2): return "#8A3A1C"                              # un sourcil levé, l'autre froncé
    if y == 3 and x in (5, 6): return "#8A3A1C"
    if y == 3 and x in (1, 2): return "#FFFFFF" if x == 1 else "#D8A018"
    if y == 4: return {1: "#4A3440", 2: "#4A3440", 5: "#D8A018", 6: "#FFFFFF"}.get(x, "#D9C4B2" if x in (3, 4) else CRAIE)
    if y == 5: return "#8E1F2B" if x in (0, 7) else "#C98F80" if x in (1, 6) else "#4A3440" if x in (5,) and False else CRAIE
    if y == 6: return "#8E1F2B" if x in (1, 6) else "#FFF6E0" if 2 <= x <= 5 else CRAIE                                     # un très grand sourire
    if y == 7: return "#8E1F2B" if 2 <= x <= 5 else CRAIE
    return CRAIE
def losange(a, b):
    def p(f, x, y, d=0):
        return b if (abs((x % 4) - 1.5) + abs(((y + d) % 6) - 2.5)) < 1.6 else a
    return p
def g_corps(f, x, y):
    g = x < 4 if f in ("devant", "dessus", "dessous") else x > 3 if f == "dos" else f == "droite"
    if y == 0 and f not in ("dessus", "dessous"): return GANT if x % 2 else OR                                            # la collerette
    if y == 1 and f not in ("dessus", "dessous"): return GANT if (x + 1) % 2 else ("#CFC2AE")
    if f == "devant" and x in (3, 4) and y in (3, 5, 7): return OR
    if y == 9: return OR if f == "devant" and x in (3, 4) else "#3A2418"
    return losange(NOIR, "#443C4C")(f, x, y) if g else losange(ROUGE, "#C94A4E")(f, x, y)
def g_bras(a, b):
    def p(f, x, y):
        if f == "dessous" or (y > 9 and f != "dessus"): return GANT
        if y == 9: return OR
        return a if (y // 2) % 2 == 0 or f == "dessus" else b
    return p
def g_jambe(a, b):
    def p(f, x, y):
        if f == "dessous" or (y > 9 and f != "dessus"): return "#3A2418"
        if y == 9: return OR
        return losange(a, b)(f, x, y, 2)
    return p
def g_chap(f, x, y): return None
peau("grelotin", g_tete, g_chap, g_corps, g_bras(NOIR, "#443C4C"), g_bras(ROUGE, "#C94A4E"), g_jambe(ROUGE, "#C94A4E"), g_jambe(NOIR, "#443C4C"))

# ---- les forains : un masque blanc, une capuche ou un chapeau, une lame qui dépasse
def forain(nom, cape, clair, motif, capuche=True, arme="ceinture"):
    B, V = "#F2EDE2", "#241F2A"
    def tete(f, x, y): return B if f == "devant" else cape if f != "dessous" else V
    def masque(f, x, y):
        if f == "devant":
            if y == 0 and capuche: return cape
            if y in (3, 4) and x in (1, 2, 5, 6): return motif.get("oeil", {}).get((x, y), V if y == 3 else B)
            return motif["trait"].get((x, y))
        if capuche: return cape if (x + y) % 5 else clair
        return cape if y < 3 else None
    def corps(f, x, y):
        if f == "devant" and x in (3, 4) and 1 < y < 9: return clair
        if y == 9: return "#4A3222" if not (f == "devant" and x == 6) else "#C8CDD6"
        if arme == "ceinture" and f == "devant" and x == 6 and y in (7, 8): return "#6B4A2E" if y == 8 else OR
        if arme == "dos" and f == "dos" and abs(x - y) < 1: return "#C8CDD6" if y < 6 else "#6B4A2E"
        return cape if (x * 3 + y) % 7 else clair
    def bras(f, x, y): return V if f == "dessous" or (y > 9 and f != "dessus") else clair if y in (0, 8) else cape
    def jambe(f, x, y): return "#33271F" if f == "dessous" or (y > 7 and f != "dessus") else V if (x + y) % 6 else "#3B3444"
    peau(nom, tete, masque, corps, bras, bras, jambe, jambe)
RG, N = "#B8323C", "#241F2A"
forain("soupir", "#7A2E52", "#C9718E", {"trait": {(1, 5): "#5AA0C8", (1, 6): "#5AA0C8", (3, 6): RG, (4, 6): RG, (6, 5): "#E8A0A8"}})                                   # une larme
forain("fil", "#355048", "#7FB08C", {"trait": {(3, y): N for y in (1, 2)} | {(2, 6): N, (3, 6): N, (4, 6): N, (5, 6): N, (2, 7): RG}}, arme="dos")          # une bouche cousue
forain("reverence", "#8A2430", "#E0B040", {"trait": {(1, 5): RG, (6, 5): RG, (2, 6): N, (3, 7): N, (4, 7): N, (5, 6): N, (2, 2): N, (5, 2): N}}, capuche=False)    # un large sourire peint
forain("murmure", "#3F3A6A", "#A89AD8", {"trait": {(3, 1): OR, (4, 1): OR, (3, 2): "#5AC8D8", (4, 2): "#5AC8D8", (3, 6): N, (4, 6): N}})                       # un troisième oeil

# ---- la palette des modèles : 16 couleurs de 4 x 4, avec un léger grain
PAL = dict(noir="#2B2630", noir2="#443C4C", rouge="#B02E38", rouge2="#D0484E", or_="#E0B040", or2="#FFE08A", craie="#EFE4D2", craie2="#D9C8B4", roux="#B5481F", bois="#6B4326", bois2="#8A5A34", oeil="#1A1418", jaune="#E8B820", dent="#FFF8E8", acier="#C8CDD6", lie="#7A1E2A")
pal = Image.new("RGBA", (16, 16)); UV = {}
for i, (k, h) in enumerate(PAL.items()):
    X, Y = i % 4 * 4, i // 4 * 4; UV[k] = (X, Y)
    for x in range(4):
        for y in range(4): pal.putpixel((X + x, Y + y), c(h, R.randint(-7, 7)))
ecrire("textures/item/palette.png", pal)
E_ = []
def cube(a, b, coul, rot=None, lum=0, **faces):
    F = {}
    for f in ("north", "south", "east", "west", "up", "down"):
        X, Y = UV[faces.get(f, coul)]; F[f] = {"uv": [X + .1, Y + .1, X + 3.9, Y + 3.9], "texture": "#0"}
    e = {"from": [round(v, 2) for v in a], "to": [round(v, 2) for v in b], "faces": F}
    if rot: e["rotation"] = {"origin": rot[0], "axis": rot[1], "angle": rot[2]}
    if lum: e["light_emission"] = lum
    E_.append(e)
def corne(o, axe, coul, bout, k=1.0, sens=1):
    """Une corne de bonnet, en trois tronçons qui retombent, avec un grelot."""
    x, y, z = o; s = sens
    if axe == "x":
        cube((min(x, x + s * 3.4 * k), y, z - 1.7 * k), (max(x, x + s * 3.4 * k), y + 3.2 * k, z + 1.7 * k), coul, ([x, y, z], "z", s * 22.5))
        x2, y2 = x + s * 3.1 * k, y + 1.3 * k
        cube((min(x2, x2 + s * 3.2 * k), y2, z - 1.3 * k), (max(x2, x2 + s * 3.2 * k), y2 + 2.5 * k, z + 1.3 * k), bout)
        x3 = x2 + s * 3 * k
        cube((min(x3, x3 + s * 2 * k), y2 - 2.8 * k, z - 1 * k), (max(x3, x3 + s * 2 * k), y2 + 1.9 * k, z + 1 * k), coul)
        gx, gy = x3 + s * k, y2 - 2.8 * k; cube((gx - 1.2 * k, gy - 2.2 * k, z - 1.2 * k), (gx + 1.2 * k, gy, z + 1.2 * k), "or_", lum=6, down="or2")
    else:
        cube((x - 1.6 * k, y - .4 * k, z), (x + 1.6 * k, y + 2.6 * k, z + 3.4 * k), coul); cube((x - 1.2 * k, y - 3 * k, z + 2.6 * k), (x + 1.2 * k, y + 1.4 * k, z + 4.8 * k), bout)
        cube((x - 1.2 * k, y - 5.2 * k, z + 2.6 * k), (x + 1.2 * k, y - 3 * k, z + 5 * k), "or_", lum=6)
# le bonnet, sur la tête : elle occupe à peu près de 1,6 à 14,4
cube((1.1, 10.2, 1.1), (8, 15.4, 14.9), "noir", east="noir2"); cube((8, 10.2, 1.1), (14.9, 15.4, 14.9), "rouge", west="rouge2")
cube((.7, 9.2, .7), (15.3, 10.9, 15.3), "or_"); cube((3, 15, 3), (8, 17.4, 13), "noir2"); cube((8, 15, 3), (13, 17.4, 13), "rouge2")
corne((12.4, 14, 8), "x", "rouge", "rouge2", 1.35, 1); corne((3.6, 14, 8), "x", "noir", "noir2", 1.35, -1); corne((8, 14.5, 12), "z", "lie", "rouge", 1.2)
tex = {"0": "carnaval:item/palette", "particle": "carnaval:item/palette"}
ecrire("models/item/bonnet.json", {"textures": tex, "elements": E_, "display": {"head": {"rotation": [0, 180, 0], "translation": [0, 0, 0], "scale": [1, 1, 1]}}})
ecrire("items/bonnet.json", {"model": {"type": "minecraft:model", "model": "carnaval:item/bonnet"}})
# la Marotte : un petit sceptre à tête de bouffon
E_ = []
cube((7.2, -7, 7.2), (8.8, 8, 8.8), "bois", up="bois2"); cube((6.7, -8.6, 6.7), (9.3, -6.6, 9.3), "or_"); cube((6.9, -1, 6.9), (9.1, 0, 9.1), "or_"); cube((6.9, 5, 6.9), (9.1, 6, 9.1), "or_")
for y in (-5, -3, 2): cube((7.05, y, 7.05), (8.95, y + .9, 8.95), "rouge")
cube((4.6, 7.4, 4.6), (11.4, 8.4, 11.4), "or_"); cube((5.4, 6.9, 5.4), (10.6, 7.6, 10.6), "rouge")                     # la collerette
cube((5, 8.2, 5), (11, 14, 11), "craie", south="craie2")
def visage(k):
    """0 : calme ; 1 : surprise, le temps d'un clin d'oeil ; 2 : grand sourire et yeux ronds (pendant une chute)."""
    if k == 0:
        cube((5.9, 11.2, 4.85), (7.1, 12.4, 5.1), "oeil"); cube((8.9, 11.2, 4.85), (10.1, 12.4, 5.1), "oeil"); cube((6.3, 11.5, 4.8), (6.8, 12, 5), "jaune", lum=12); cube((9.3, 11.5, 4.8), (9.8, 12, 5), "jaune", lum=12)
        cube((6, 9, 4.8), (10, 9.9, 5.1), "dent"); cube((5.4, 9.5, 4.82), (6.1, 10.5, 5.1), "lie"); cube((9.9, 9.5, 4.82), (10.6, 10.5, 5.1), "lie"); cube((7.6, 10.1, 4.2), (8.4, 11.1, 5.1), "craie2")
        return
    e, g = ((1.7, 1.0), (2.15, 1.55))[k - 1]                                      # l'orbite, l'iris jaune
    for cx in (6.45, 9.55):
        cy = 11.9
        cube((cx - e / 2, cy - e / 2, 4.85), (cx + e / 2, cy + e / 2, 5.1), "oeil"); cube((cx - g / 2, cy - g / 2, 4.76), (cx + g / 2, cy + g / 2, 5), "jaune", lum=15)
        cube((cx - .22, cy - .3, 4.68), (cx + .22, cy + .3, 5), "oeil")
    cube((7.65, 10.0, 4.2), (8.35, 10.8, 5.1), "craie2")
    if k == 1:
        cube((5.7, 8.8, 4.85), (10.3, 9.9, 5.1), "oeil"); cube((5.4, 9.5, 4.85), (5.95, 10.4, 5.1), "oeil"); cube((10.05, 9.5, 4.85), (10.6, 10.4, 5.1), "oeil")
        cube((6, 9.05, 4.75), (10, 9.65, 5), "dent"); return
    cube((5.3, 8.45, 4.85), (10.7, 9.85, 5.1), "oeil"); cube((5.1, 9.3, 4.85), (5.75, 10.75, 5.1), "oeil"); cube((10.25, 9.3, 4.85), (10.9, 10.75, 5.1), "oeil")
    for n in range(6):                                                             # les dents, une par une, qui remontent aux coins
        x, h = 5.42 + n * .87, .28 if n in (0, 5) else 0
        cube((x, 9.2 + h, 4.75), (x + .76, 9.75 + h, 5), "dent"); cube((x + .05, 8.6 + h, 4.75), (x + .71, 9.08 + h, 5), "dent")
AVANT = E_; E_ = []
cube((4.7, 13, 4.7), (8, 15.4, 11.3), "noir"); cube((8, 13, 4.7), (11.3, 15.4, 11.3), "rouge")
corne((10, 13.8, 8), "x", "rouge", "rouge2", .75, 1); corne((6, 13.8, 8), "x", "noir", "noir2", .75, -1); corne((8, 14, 10.4), "z", "lie", "rouge", .7)
s3, s1 = .56, .30
D = {"thirdperson_righthand": {"rotation": [0, 0, 0], "translation": [0, 3.6, .6], "scale": [s3] * 3}, "thirdperson_lefthand": {"rotation": [0, 0, 0], "translation": [0, 3.6, .6], "scale": [s3] * 3},
     "firstperson_righthand": {"rotation": [0, 165, -8], "translation": [-.4, 2.4, -2.4], "scale": [s1] * 3}, "firstperson_lefthand": {"rotation": [0, 195, 8], "translation": [-.4, 2.4, -2.4], "scale": [s1] * 3},
     "ground": {"rotation": [0, 0, 0], "translation": [0, 4, 0], "scale": [.35] * 3}, "fixed": {"rotation": [0, 180, -45], "translation": [0, -1.5, 0], "scale": [.5] * 3}}
CORPS = AVANT + E_
for k in range(3):
    E_ = []; visage(k); ecrire("models/item/marotte_3d" + ("", "_1", "_2")[k] + ".json", {"textures": tex, "elements": CORPS + E_, "display": D})
P = {".": None, "n": PAL["noir"], "N": PAL["noir2"], "r": PAL["rouge"], "R": PAL["rouge2"], "o": PAL["or_"], "O": PAL["or2"], "c": PAL["craie"], "C": PAL["craie2"], "k": PAL["oeil"], "j": PAL["jaune"], "d": PAL["dent"], "l": PAL["lie"], "b": PAL["bois"], "B": PAL["bois2"], "x": "#17121A"}
G = """
...xxx....xxx...
..xNnnx..xRrrx..
.xNnxnnxxrrxrRx.
xoOxxnnnrrrxxoOx
xoox.xnnrrx.xoox
.xx.xoOOOoox.xx.
....xcccccCx....
....xkkcckkx....
....xkjccjkx....
....xlccccCx....
....xclddlCx....
...xoOoOoOoox...
....xxxbBxxx....
......xrRx......
......xbBx......
......xoOx......
""".split()
RIRE = {6: "....xkkcckkx....", 7: "....xjjccjjx....", 8: "....xjkcckjx....", 9: "....xkcccckx....", 10: "....xkddddkx...."}
def icone(nom, G):
    ic = Image.new("RGBA", (16, 16))
    for y, l in enumerate(G):
        for x, k in enumerate(l):
            if P[k]: ic.putpixel((x, y), c(P[k]))
    ecrire(f"textures/item/{nom}.png", ic)
    ecrire(f"models/item/{nom}.json", {"parent": "minecraft:item/generated", "textures": {"layer0": f"carnaval:item/{nom}"}})
icone("marotte", G); icone("marotte_rire", [RIRE.get(y, l) for y, l in enumerate(G)])
mod = lambda n: {"type": "minecraft:model", "model": "carnaval:item/" + n}
selon = lambda a, b, c_: {"type": "minecraft:range_dispatch", "property": "minecraft:custom_model_data", "index": 0, "entries": [{"threshold": 1, "model": mod(b)}, {"threshold": 2, "model": mod(c_)}], "fallback": mod(a)}
# sans l'animation de changement d'objet, sinon la Marotte plongerait hors de l'écran à chaque grimace
ecrire("items/marotte.json", {"hand_animation_on_swap": False, "model": {"type": "minecraft:select", "property": "minecraft:display_context", "cases": [{"when": "gui", "model": selon("marotte", "marotte_rire", "marotte_rire")}],
                              "fallback": selon("marotte_3d", "marotte_3d_1", "marotte_3d_2")}})
if __name__ == "__main__":
    print("images prêtes")
