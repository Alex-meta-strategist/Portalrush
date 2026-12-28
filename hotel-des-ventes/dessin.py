"""Le dessin de l'hôtel des ventes. Tout est original et dessiné par ce fichier, à 4 pixels par unité d'interface."""
import math
import cairocffi as cairo
import numpy as np
from PIL import Image

S = 4
ENCRE, OMBRE = "#1A0C16", "#24101F"
BOIS, BOIS_C, BOIS_F = "#5A2F4B", "#7A4465", "#3C1C32"
OR, OR_C, OR_F = "#F0B943", "#FFE7A3", "#A5661A"
PARCHEMIN, PANNEAU, PANNEAU_F = "#F6E7C6", "#E8D2A4", "#C9A670"
ROSE, ROSE_C, ROSE_F = "#E46A97", "#FFC4DA", "#A93A66"
VERT, VERT_C, VERT_F = "#74AE45", "#B9E07F", "#3E6B22"
GRIS = "#D3BD92"

# la grande fenêtre
W, H = 372, 197
X0, Y0, COLS, PAS = 6, 45, (80, 196, 80), 22
XC = (X0, X0 + 82, X0 + 82 + 198)
ACHAT, VENTE = (248, 132), (268, 184)      # les deux petites fenêtres
Y_ACHAT, Y_VENTE = 90, 142                 # hauteur de leurs boutons


def rgb(c, a=1.0):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)


class Toile:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w * S), int(h * S)); self.c = cairo.Context(self.s); self.c.scale(S, S)

    def chemin(self, x, y, w, h, r=0):
        c = self.c; c.new_path()
        if isinstance(r, (int, float)): r = (r,) * 4            # haut gauche, haut droit, bas droit, bas gauche
        c.arc(x + w - r[1], y + r[1], r[1], -math.pi / 2, 0); c.arc(x + w - r[2], y + h - r[2], r[2], 0, math.pi / 2)
        c.arc(x + r[3], y + h - r[3], r[3], math.pi / 2, math.pi); c.arc(x + r[0], y + r[0], r[0], math.pi, 1.5 * math.pi); c.close_path()

    def boite(self, x, y, w, h, r=0, fond=None, bord=None, trait=1.0, bas=None, a=1.0):
        """Un rectangle arrondi ; « bas » donne la couleur du bas d'un dégradé ; le trait reste à l'intérieur."""
        c = self.c
        if fond:
            self.chemin(x, y, w, h, r)
            if bas:
                g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, *rgb(fond, a)); g.add_color_stop_rgba(1, *rgb(bas, a)); c.set_source(g)
            else: c.set_source_rgba(*rgb(fond, a))
            c.fill()
        if bord:
            t = trait / 2; rr = [max(0, q - t) for q in ((r,) * 4 if isinstance(r, (int, float)) else r)]
            self.chemin(x + t, y + t, w - trait, h - trait, rr); c.set_source_rgba(*rgb(bord, a)); c.set_line_width(trait); c.stroke()

    def ligne(self, x1, y1, x2, y2, coul, t=.5, a=1.0):
        c = self.c; c.new_path(); c.move_to(x1, y1); c.line_to(x2, y2); c.set_line_width(t); c.set_source_rgba(*rgb(coul, a)); c.stroke()

    def poly(self, pts, coul, a=1.0):
        c = self.c; c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_source_rgba(*rgb(coul, a)); c.fill()

    def rond(self, x, y, r, coul, a=1.0):
        c = self.c; c.new_path(); c.arc(x, y, r, 0, math.tau); c.set_source_rgba(*rgb(coul, a)); c.fill()

    def image(self):
        b = np.frombuffer(self.s.get_data(), np.uint8).reshape(self.s.get_height(), self.s.get_width(), 4)[:, :, [2, 1, 0, 3]].copy()
        a = b[:, :, 3:].astype(np.uint16); m = a[:, :, 0] > 0
        b[m, :3] = np.minimum(255, b[m, :3].astype(np.uint16) * 255 // a[m])
        return Image.fromarray(b, "RGBA")


def coin(t, x, y, r):
    """Une Skycoin : une pièce d'or avec un petit nuage et une aile de portail."""
    t.rond(x, y, r, ENCRE); t.rond(x, y, r * .88, OR_F); t.rond(x - r * .04, y - r * .06, r * .8, OR); t.rond(x, y, r * .62, "#FFD467")
    for a, b, q in ((-.24, .1, .2), (.02, -.06, .27), (.27, .1, .19)): t.rond(x + a * r, y + b * r, q * r, "#FFFBEF")
    t.boite(x - .42 * r, y + .08 * r, .86 * r, .22 * r, .1 * r, "#FFFBEF")
    t.c.new_path(); t.c.arc(x, y, r * .74, math.pi * 1.08, math.pi * 1.5); t.c.set_line_width(r * .1); t.c.set_source_rgba(*rgb(OR_C)); t.c.stroke()


def veines(t, x, y, w, h, n=5, graine=1):
    """Le fil du bois."""
    rng = np.random.default_rng(graine); c = t.c; c.save(); t.chemin(x, y, w, h, 0); c.clip()
    for k in range(n):
        yy = y + h * (k + rng.uniform(.2, .8)) / n; c.new_path(); c.move_to(x, yy)
        for i in range(8): c.curve_to(x + w * (i + .3) / 8, yy + rng.uniform(-1, 1), x + w * (i + .7) / 8, yy + rng.uniform(-1, 1), x + w * (i + 1) / 8, yy + rng.uniform(-.6, .6))
        c.set_line_width(rng.uniform(.4, .9)); c.set_source_rgba(*rgb(BOIS_C if k % 2 else BOIS_F, .32)); c.stroke()
    c.restore()


def cadre(w, h, y_panneau, h_panneau, graine=1):
    """Bois prune, filet d'or, parchemin."""
    t = Toile(w, h)
    t.boite(0, 0, w, h, 7, BOIS, None, bas=BOIS_F); veines(t, 1, 1, w - 2, h - 2, 26, graine)
    t.boite(0, 0, w, h, 7, None, ENCRE, 1); t.boite(1, 1, w - 2, h - 2, 6, None, OR_F, 1.3); t.boite(1.2, 1.2, w - 2.4, h - 2.4, 5.8, None, OR, .7)
    t.boite(2.4, 2.4, w - 4.8, h - 4.8, 5, None, ENCRE, .5, a=.55)
    x, y, l, k = 3, y_panneau, w - 6, h_panneau
    t.boite(x, y, l, k, 2.5, ENCRE); t.boite(x + .8, y + .8, l - 1.6, k - 1.6, 2, PANNEAU)
    t.ligne(x + 1, y + 1.4, x + l - 1, y + 1.4, PANNEAU_F, 1.2, .8)
    for a in (5.2, w - 5.2):
        for b in (5.2,): t.rond(a, b, 1.9, ENCRE); t.rond(a, b, 1.4, OR); t.rond(a - .35, b - .4, .55, OR_C)
    return t


def grande():
    t = cadre(W, H, 37, 139, 3)
    for x in (XC[1] - 1, XC[2] - 1): t.ligne(x, 41, x, 173, PANNEAU_F, .7)
    t.boite(272, 17, 92, 17, 5, "#2A1222", ENCRE, 1, "#3E1D34"); t.boite(273, 18, 90, 15, 4, None, OR_F, .6)
    coin(t, 281.5, 25.5, 6)
    return t


def onglet(actif):
    t = Toile(84, 22)
    if actif:
        t.boite(0, 0, 84, 26, (5, 5, 0, 0), ENCRE); t.boite(1, 1, 82, 26, (4, 4, 0, 0), OR); t.boite(1.9, 2, 80.2, 26, (3.4, 3.4, 0, 0), PARCHEMIN, bas=PANNEAU)
    else:
        t.boite(1, 3, 82, 17, (4, 4, 0, 0), ENCRE); t.boite(1.9, 3.9, 80.2, 16.1, (3.3, 3.3, 0, 0), BOIS_C, bas=BOIS); t.ligne(4, 5, 80, 5, "#A66C8F", .6, .7)
    return t


def enseigne(police):
    """La pancarte, au-dessus de la fenêtre."""
    w, h = 176, 27; t = Toile(w, h)
    t.poly([(0, 6), (22, 6), (22, 24), (0, 24), (6, 15)], ENCRE); t.poly([(w, 6), (w - 22, 6), (w - 22, 24), (w, 24), (w - 6, 15)], ENCRE)
    t.poly([(2, 7), (22, 7), (22, 23), (2, 23), (7.2, 15)], ROSE_F); t.poly([(w - 2, 7), (w - 22, 7), (w - 22, 23), (w - 2, 23), (w - 7.2, 15)], ROSE_F)
    t.boite(13, 1, w - 26, 23, 6, ENCRE); t.boite(14, 2, w - 28, 21, 5, OR, bas=OR_F); t.boite(15.3, 3.3, w - 30.6, 18.4, 4, ROSE, bas=ROSE_F); t.boite(16, 4, w - 32, 5, 3, "#FFFFFF", a=.16)
    im = t.image()
    from PIL import ImageDraw, ImageFont
    d = ImageDraw.Draw(im); f = ImageFont.truetype(police, 15 * S); txt = "Hôtel des ventes"
    d.text((w * S / 2, 12.3 * S), txt, font=f, fill="#FFF6E0", anchor="mm", stroke_width=5, stroke_fill="#4A1230")
    d.text((w * S / 2, 12.3 * S), txt, font=f, fill="#FFF6E0", anchor="mm")
    return im


# ------------------------------------------------------------------------------------------ ce qui recouvre les boutons du jeu
def couvrir(fond, x, y, w, peindre=None, h=20, bouton=False):
    """Un morceau de la fenêtre, dessiné par-dessus un bouton. « bouton » laisse voir le liseré du jeu, qui blanchit au survol."""
    t = Toile(w, h)
    if peindre: peindre(t)
    im = Image.alpha_composite(fond.crop((int(x * S), int(y * S), int((x + w) * S), int((y + h) * S))), t.image())
    if bouton:
        a = np.array(im); n = a.shape[0]; l = a.shape[1]; r = 2.4 * S
        yy, xx = np.mgrid[0:n, 0:l] + .5
        dx = np.maximum(np.maximum(r - xx, xx - (l - r)), 0); dy = np.maximum(np.maximum(r - yy, yy - (n - r)), 0)
        dedans = np.hypot(dx, dy) <= r
        anneau = (xx < S) | (yy < S) | (xx > l - S) | (yy > n - S)
        a[anneau & dedans] = 0
        im = Image.fromarray(a)
    return im


def rempli(w, haut, bas, clair, r=2.4, h=20):
    def p(t):
        t.boite(0, 0, w, h, r, ENCRE); t.boite(1, 1, w - 2, h - 2, r - .6, haut, bas=bas); t.ligne(2.5, 1.7, w - 2.5, 1.7, clair, .7, .9)
    return p


def creux(w, h=20):
    def p(t): t.boite(2, 2, w - 4, h - 4, 2, PANNEAU_F, a=.22)
    return p


def plaque(w, h=20):
    def p(t):
        t.boite(1, 2, w - 2, h - 4, 3, BOIS_F); t.boite(1.8, 2.8, w - 3.6, h - 5.6, 2.3, BOIS, bas=BOIS_F); t.boite(1.8, 2.8, w - 3.6, h - 5.6, 2.3, None, OR_F, .5)
    return p


def case(w=20, h=20, vide=False, barre=False):
    def p(t):
        t.boite(0, 0, w, h, 2.4, ENCRE if not vide else PANNEAU_F); t.boite(1, 1, w - 2, h - 2, 1.8, "#CDB07C" if not vide else "#D9BF8D", bas="#E2CA9A" if not vide else "#DFC797")
        t.ligne(2, 1.9, w - 2, 1.9, "#9C7A48", .9, .55 if not vide else .3)
        if barre: t.boite(1, 1, w - 2, h - 2, 1.8, OR, a=.13)
    return p


def pied(w, actif=True, fleche=False):
    """Les boutons du bas, posés sur le bois."""
    def p(t):
        t.boite(1, 1.5, w - 2, 13.5, 4, ENCRE)
        t.boite(2, 2.5, w - 4, 11.5, 3.2, BOIS_C if actif else BOIS, bas=BOIS if actif else BOIS_F)
        t.ligne(5, 3.4, w - 5, 3.4, "#B47C9D" if actif else BOIS_C, .6, .8)
        if fleche and actif:
            t.poly([(w - 13, 5), (w - 7.5, 8.2), (w - 13, 11.4)], OR)
    return p
