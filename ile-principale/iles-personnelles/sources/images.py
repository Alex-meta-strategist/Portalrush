#!/usr/bin/env python3
"""Dessine tout ce que montrent les îles personnelles : bandeau, boutons, passeur, objet du 9e emplacement (il faut Pillow).  python images.py"""
import json, math, random
from pathlib import Path
from PIL import Image, ImageDraw
A = Path(__file__).resolve().parent / "textures/assets/iles"; R = random.Random(8)
def c(h, d=0): return (*[max(0, min(255, int(h[i:i + 2], 16) + d)) for i in (1, 3, 5)], 255)
def ecrire(p, o):
    p = A / p; p.parent.mkdir(parents=True, exist_ok=True)
    o.save(p) if hasattr(o, "save") else p.write_text(json.dumps(o, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
def melange(a, b, t): return tuple(int(x + (y - x) * t) for x, y in zip(c(a), c(b)))

# ------------------------------------------------------------------ une petite île flottante, en pixels (bandeau et objet)
def ilot(im, X, Y, w, arbre=True, k=1.0, teinte=0):
    """X, Y : milieu de l'herbe. w : demi-largeur."""
    p = im.load(); W, H = im.size
    def m(x, y, h, d=0):
        if 0 <= x < W and 0 <= y < H: p[x, y] = c(h, d + teinte)
    for x in range(-w, w + 1):
        t = abs(x) / (w + .5); fond = int((1 - t ** 1.6) * w * .85) + R.randint(0, 1) + 2
        for y in range(fond):
            m(X + x, Y + 2 + y, "#7A5638" if y < 2 + (x % 3 == 0) else ("#7C808C" if x < w * .2 else "#5E6270"), R.randint(-6, 6))
        m(X + x, Y, "#8FD45A"); m(X + x, Y + 1, "#5FA83C")
        if x % 4 == 0: m(X + x, Y + 2, "#5FA83C")
    if arbre:
        a = max(2, int(w * .55 * k)); tx = X - w // 3
        for y in range(1, a + 2):
            for q in range(max(1, w // 8)): m(tx + q, Y - y, "#6B4628" if q else "#825632")
        r = max(2, int(w * .5 * k)); cy = Y - a - r + 1
        for x in range(-r - 1, r + 2):
            for y in range(-r, r + 1):
                d = math.hypot(x / 1.15, y)
                if d <= r + .3 * math.sin(x * 2 + y): m(tx + x, cy + y, "#A8E070" if d < r and x + y < -r * .5 else "#5DAE3E" if x + y < r * .5 else "#3C7F36", 0)

# ------------------------------------------------------------------ le bandeau de la fenêtre : 256 x 64
def bandeau(nom, haut, bas, soleil, nuit=False):
    im = Image.new("RGBA", (256, 64)); p = im.load()
    for y in range(64):
        for x in range(256): p[x, y] = melange(haut, bas, min(1, y / 56 + ((x + y) % 2) * .02))
    d = ImageDraw.Draw(im)
    if nuit:
        for _ in range(40): p[R.randrange(4, 252), R.randrange(4, 40)] = c("#FFF6D0", -R.randint(0, 60))
    d.ellipse((196, 8, 216, 28), fill=c(soleil))
    if nuit: d.ellipse((192, 6, 210, 24), fill=melange(haut, bas, .3))
    for cx, cy, l in ((30, 20, 15), (92, 11, 11), (160, 17, 13), (232, 38, 14), (128, 50, 22), (20, 54, 17)):
        for q in range(4):
            o = (q - 1.5) * l * .55; h_ = l * (.26 if q in (0, 3) else .4); f = (255, 255, 255, 255) if not nuit else c("#5A6A9A")
            d.ellipse((cx + o - l * .45, cy - h_, cx + o + l * .45, cy + l * .22), fill=f)
        d.rectangle((cx - l, cy + l * .1, cx + l, cy + l * .22), fill=c("#D8E8F4") if not nuit else c("#46548A"))
    ilot(im, 206, 41, 9, k=.9); ilot(im, 46, 36, 11); ilot(im, 164, 33, 6, teinte=14, k=.8); ilot(im, 92, 31, 5, teinte=18, k=.8); ilot(im, 128, 36, 21)
    for x in range(256):                                          # le cadre de bois
        for y in range(64):
            b = min(x, y, 255 - x, 63 - y)
            if b < 4: p[x, y] = c(("#3A2416", "#8A5A34", "#6B4326", "#3A2416")[b], R.randint(-4, 4))
    for x, y in ((0, 0), (0, 63), (255, 0), (255, 63)): p[x, y] = (0, 0, 0, 0)
    for X, Y in ((2, 2), (249, 2), (2, 57), (249, 57)): d.rectangle((X, Y, X + 4, Y + 4), fill=c("#E8B84A")); p[X + 1, Y + 1] = c("#FFF0B0")
    ecrire(f"textures/font/{nom}.png", im)
bandeau("jour", "#5AB0E8", "#C8ECFA", "#FFE27A")

# ------------------------------------------------------------------ les boutons, à la taille exacte de ceux du jeu
STYLES = {"bois": ("#8A5A34", "#A87244", "#5A371E"), "vert": ("#4E8F38", "#6DB450", "#2E5A22"), "rouge": ("#A03A34", "#C85A4C", "#64201E"), "bleu": ("#3A78A8", "#5AA0D0", "#214A6E"), "creux": ("#3A2C24", "#4A392E", "#241A14")}
GL = {}
def glyphe(nom, im, haut, ascent):
    g = chr(0xE000 + len(GL)); GL[nom] = (g, im.width); ecrire(f"textures/font/{nom}.png", im)
    FOURNIS.append({"type": "bitmap", "file": f"iles:font/{nom}.png", "height": haut, "ascent": ascent, "chars": [g]})
FOURNIS = []
b = Image.open(A / "textures/font/jour.png"); glyphe("jour", b, 64, 9)
LARGEURS = (150, 306, 196, 100)
for s, (m, cl, f) in STYLES.items():
    for w in LARGEURS:
        im = Image.new("RGBA", (w, 20)); p = im.load()
        for x in range(w):
            for y in range(20):
                bx, by = min(x, w - 1 - x), min(y, 19 - y); q = min(bx, by)
                if bx + by < 1: continue
                if q == 0: v = c("#1E130C")
                elif q == 1: v = c(cl if (y < 10 and by == 1) or (x == 1) else f)
                else: v = c(m, (4 if (y * 7 + x // 9 * 3) % 5 == 0 else 0) + (-7 if y % 6 == 5 else 0) + R.randint(-2, 2))
                p[x, y] = v
        glyphe(f"{s}_{w}", im, 20, 13)
# ---- les icônes des boutons, 12 x 12
def icone(nom, dessin, pal):
    im = Image.new("RGBA", (12, 12)); L = dessin.strip().split("\n")
    for y, l in enumerate(L):
        for x, q in enumerate(l.strip()):
            if q in pal: im.putpixel((x, y), c(pal[q]))
    glyphe("i_" + nom, im, 12, 10)
P_ = dict(v="#8FD45A", V="#4C9A38", t="#7A5638", s="#7C808C", b="#6B4628", o="#FFD76A", O="#C98A20", w="#FFFFFF", g="#C8D0DC", r="#F07060", R="#B03030", n="#5AB0E8", N="#2A6A9A", p="#E8B890", k="#2A1C14", h="#5A3820")
icone("ile", "....vvv.....\n...vVvVv....\n...VVvVV....\n....VVV.....\n.....b......\n.vvvvbvvvvv.\n.VVVVVVVVVV.\n..ttttttttt.\n...sttsts...\n....ssss....\n.....ss.....\n............", P_)
icone("ville", "............\n.....r......\n....rrr.....\n...rrRrr....\n..rrRRRrr...\n.rrRRRRRrr..\n..ggggggg...\n..gngbgng...\n..gggbggg...\n..gggbggg...\n............\n............", P_)
icone("membres", "............\n...hh..hh...\n..hpph.hpph.\n..hppp.pppp.\n...pp...pp..\n..nnnn.rrrr.\n.nnnnnrrrrrr\n.nNnnNrRrrRr\n..nnnn.rrrr.\n..N..N.R..R.\n............\n............", P_)
icone("plus", "............\n....www.....\n....www.....\n....www.....\n.wwwwwwwww..\n.wwwwwwwww..\n.wwwwwwwww..\n....www.....\n....www.....\n....www.....\n............\n............", P_)
icone("lettre", "............\n............\n.wwwwwwwwww.\n.wgwwwwwwgw.\n.wwgwwwwgww.\n.wwwgwwgwww.\n.wwwwggwwww.\n.wwwwwwwwww.\n.wwwwwwwwww.\n............\n............\n............", P_)
icone("croix", "............\n..ww....ww..\n..www..www..\n...wwwwww...\n....wwww....\n....wwww....\n...wwwwww...\n..www..www..\n..ww....ww..\n............\n............\n............", P_)
icone("fanion", "............\n..o.........\n..oooooo....\n..orrrrrrr..\n..orrrrrr...\n..orrrrrrr..\n..o.........\n..o.........\n..o.........\n.VvV........\n............\n............", P_)
icone("retour", "............\n....ww......\n...www......\n..wwwwwwww..\n.wwwwwwwwww.\n..wwwwwwwww.\n...www...ww.\n....ww...ww.\n.....wwwww..\n............\n............\n............", P_)
icone("pioche", "............\n...ggggg....\n..gwwwwwgg..\n.......hwg..\n......hbgg..\n.....hb.gg..\n....hb..gg..\n...hb....g..\n..hb........\n.hb.........\n............\n............", P_)
icone("oui", "............\n.........vv.\n........vvv.\n.......vvv..\n.vv...vvv...\n.vvv.vvv....\n..vvvvv.....\n...vvv......\n....v.......\n............\n............\n............", P_)

# ------------------------------------------------------------------ polices : dessins, espaces, et la même écriture en largeur négative
puis = [1, 2, 4, 8, 16, 32, 64, 128, 256]
av = {}
for i, n in enumerate(puis): av[chr(0xF000 + i)] = n; av[chr(0xF010 + i)] = -n
ecrire("font/ui.json", {"providers": [*FOURNIS, {"type": "space", "advances": av}]})
LG = {**{ch: 6 for ch in "ABCDEFGHJKLMNOPQRSTUVWXYZabcdeghjmnopqrsuvwxyz0123456789_"}, "I": 4, "f": 5, "k": 5, "t": 4, "l": 3, "i": 2, " ": 4}
ecrire("font/recul.json", {"providers": [{"type": "space", "advances": {k: -v for k, v in LG.items()}}]})
(Path(__file__).resolve().parent / "donnees").mkdir(exist_ok=True)
(Path(__file__).resolve().parent / "donnees/glyphes.json").write_text(json.dumps(GL))

# ------------------------------------------------------------------ Brumelin, le passeur : ciré bleu nuit, écharpe, longue-vue, bonnet et barbe d'écume
def bloc(im, u, v, w, h, p, peint):
    for face, x0, y0, l, k in (("dessus", u + p, v, w, p), ("dessous", u + p + w, v, w, p), ("droite", u, v + p, p, h), ("devant", u + p, v + p, w, h), ("gauche", u + p + w, v + p, p, h), ("dos", u + 2 * p + w, v + p, w, h)):
        for y in range(k):
            for x in range(l):
                q = peint(face, x, y)
                if q: im.putpixel((x0 + x, y0 + y), c(q, R.randint(-5, 5)))
PEAU, BARBE, CIRE, CIRE2, ORANGE, OR, CUIR = "#D8A078", "#E8EEF2", "#2E5C86", "#3F78A8", "#F08A38", "#E8B84A", "#4A3020"
def tete(f, x, y):
    if f == "devant":
        if y == 3 and x in (1, 2, 5, 6): return BARBE
        if y == 4: return {1: "#FFFFFF", 2: "#3A9AC8", 5: "#3A9AC8", 6: "#FFFFFF"}.get(x, PEAU)
        if y == 5: return "#C88868" if x in (3, 4) else BARBE if x in (0, 7) else PEAU
        if y == 6: return BARBE if x not in (3, 4) else "#D0DAE0"
        if y == 7: return "#A05848" if x in (3, 4) else BARBE
        return PEAU
    if f == "dessous": return BARBE
    if f in ("droite", "gauche"): return BARBE if y > 4 and (x > 3 if f == "droite" else x < 4) else BARBE if y == 3 else PEAU
    return BARBE if y > 2 else CIRE
def bonnet(f, x, y):
    if f == "dessus": return CIRE2 if 2 <= x <= 5 and 2 <= y <= 5 else CIRE
    if f == "dessous": return None
    return CIRE if y < 2 else ORANGE if y == 2 else None
def corps(f, x, y):
    if f in ("dessus",): return ORANGE
    if f == "dessous": return CUIR
    if y < 2: return ORANGE if (x + y) % 3 else "#FFA858"
    if f == "devant":
        if x == 5 and y < 7: return ORANGE
        if x == 3 and y in (3, 5, 7): return OR
        if y in (0, 1, 2) and x in (2,): return BARBE
    if y == 8: return CUIR if not (f == "devant" and x in (3, 4)) else OR
    return CIRE2 if (x * 5 + y * 3) % 11 == 0 else CIRE
def bras(f, x, y):
    if f == "dessous" or (y > 9 and f != "dessus"): return PEAU
    return ORANGE if y in (8, 9) and f != "dessus" else CIRE if (x + y) % 5 else CIRE2
def jambe(f, x, y): return "#3A2A20" if f == "dessous" or (y > 6 and f != "dessus") else OR if y == 6 and f == "devant" and x == 1 else CUIR if y == 6 else "#5A6472" if (x + y) % 4 else "#4C5562"
im = Image.new("RGBA", (64, 64)); bloc(im, 0, 0, 8, 8, 8, tete); bloc(im, 32, 0, 8, 8, 8, bonnet); bloc(im, 16, 16, 8, 12, 4, corps)
bloc(im, 40, 16, 4, 12, 4, bras); bloc(im, 32, 48, 4, 12, 4, bras); bloc(im, 0, 16, 4, 12, 4, jambe); bloc(im, 16, 48, 4, 12, 4, jambe); ecrire("textures/entity/brumelin.png", im)

# ------------------------------------------------------------------ l'Île de poche : image 2D dans l'inventaire, petit modèle 3D ailleurs
L = """
.......vv.......
.....vvvvvv.....
....vvwvvvvV....
....vwvvvVvV....
...vvvvvVvVVV...
....vvVvVVVV....
.....VVbVV......
.......bh.......
.oo....bh....oo.
oOvvvvvbhvvvvvOo
.VvVvvVvvVvvVvV.
..tttttttttttt..
...ssttstttss...
....ssssstss....
......ssss......
.......ss.......""".strip().split("\n")
im = Image.new("RGBA", (16, 16))
for y, l in enumerate(L):
    for x, q in enumerate(l):
        if q in P_: im.putpixel((x, y), c({"w": "#C8F090"}.get(q, P_[q])))
src = im.copy()
for y in range(16):
    for x in range(16):
        if src.getpixel((x, y))[3] == 0 and any(0 <= x + a < 16 and 0 <= y + b_ < 16 and src.getpixel((x + a, y + b_))[3] for a, b_ in ((1, 0), (-1, 0), (0, 1), (0, -1))): im.putpixel((x, y), c("#2A1C14"))
ecrire("textures/item/ile_de_poche.png", im)
PAL = dict(v="#8FD45A", V="#5DAE3E", F="#3C7F36", t="#7A5638", s="#7C808C", S="#5E6270", b="#6B4628", e="#5AB0E8", o="#E8B84A"); pal = Image.new("RGBA", (16, 16)); UV = {}
for i, (k, h) in enumerate(PAL.items()):
    X, Y = i % 4 * 4, i // 4 * 4; UV[k] = (X, Y)
    for x in range(4):
        for y in range(4): pal.putpixel((X + x, Y + y), c(h, R.randint(-9, 9)))
ecrire("textures/item/palette.png", pal); E_ = []
def cube(a, b_, k):
    X, Y = UV[k]; E_.append({"from": list(a), "to": list(b_), "faces": {f: {"uv": [X + .1, Y + .1, X + 3.9, Y + 3.9], "texture": "#0"} for f in ("north", "south", "east", "west", "up", "down")}})
cube((1, 6, 2), (15, 7.5, 14), "v"); cube((2, 6.01, 1), (14, 7.49, 15), "V"); cube((2, 4.5, 2.5), (14, 6, 13.5), "t"); cube((3.5, 2.8, 4), (12.5, 4.5, 12), "s"); cube((5, 1, 5.5), (10.5, 2.8, 10.5), "S"); cube((7, 0, 7), (9, 1, 9), "s")
cube((5, 7.5, 6), (6.6, 11.5, 7.6), "b"); cube((2.5, 10.5, 3.5), (9.1, 14, 10.1), "V"); cube((3.6, 13.5, 4.6), (8, 16, 9), "v"); cube((1.6, 11.2, 5), (10, 12.8, 8.6), "F"); cube((10, 7.3, 8), (13, 7.6, 12), "e"); cube((11.5, 7.5, 4), (12.7, 9.5, 5.2), "o")
aff = lambda e, r=(0, 0, 0), t=(0, 0, 0): {"rotation": list(r), "translation": list(t), "scale": [e] * 3}
ecrire("models/item/ile_de_poche_3d.json", {"textures": {"0": "iles:item/palette", "particle": "iles:item/palette"}, "elements": E_, "display": {
    "thirdperson_righthand": aff(.4, (0, 0, 0), (0, 2.5, 1)), "thirdperson_lefthand": aff(.4, (0, 0, 0), (0, 2.5, 1)), "firstperson_righthand": aff(.3, (8, 30, 0), (2.5, 2.6, 0)), "firstperson_lefthand": aff(.3, (8, 30, 0), (2.5, 2.6, 0)),
    "ground": aff(.4, (0, 0, 0), (0, 3, 0)), "fixed": aff(.7), "head": aff(.8, (0, 0, 0), (0, 13, 0))}})
ecrire("models/item/ile_de_poche.json", {"parent": "minecraft:item/generated", "textures": {"layer0": "iles:item/ile_de_poche"}})
m = lambda n: {"type": "minecraft:model", "model": f"iles:item/{n}"}
ecrire("items/ile_de_poche.json", {"model": {"type": "minecraft:select", "property": "minecraft:display_context", "cases": [{"when": "gui", "model": m("ile_de_poche")}], "fallback": m("ile_de_poche_3d")}})
# planche de contrôle
if __name__ == "__main__":
    o = Image.new("RGB", (1060, 420), "#3a3a44"); o.paste((q := Image.open(A / "textures/font/jour.png").resize((768, 192), 0)), (10, 10), q)
    x = 10
    for n in ("i_ile", "i_ville", "i_membres", "i_plus", "i_lettre", "i_croix", "i_fanion", "i_retour", "i_pioche", "i_oui"): q = Image.open(A / f"textures/font/{n}.png").resize((48, 48), 0); o.paste(q, (x, 215), q); x += 56
    y = 275
    for s in STYLES: q = Image.open(A / f"textures/font/{s}_150.png").resize((300, 40), 0); o.paste(q, (10 + (y - 275) // 45 % 3 * 310 if False else 10 + list(STYLES).index(s) % 3 * 310, 275 + list(STYLES).index(s) // 3 * 50), q)
    q = Image.open(A / "textures/item/ile_de_poche.png").resize((160, 160), 0); o.paste(q, (800, 20), q); q = Image.open(A / "textures/entity/brumelin.png").resize((192, 192), 0); o.paste(q, (800, 200), q); o.save("/home/user/iles/images.png")
