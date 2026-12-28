"""Les polices de l'interface : elles portent le texte, les images de la fenêtre et des espaces au huitième d'unité."""
import hashlib, io, json
import numpy as np
from fontTools.ttLib import TTFont
from PIL import Image
from dessin import S

ESPACES = {chr(0xE100 + k): 2 ** k / 8 for k in range(13)} | {chr(0xE120 + k): -(2 ** k) / 8 for k in range(13)}
BLANC = 2.0                                     # largeur d'une espace dans le texte


def sp(n):
    """Avance (ou recule) de n unités."""
    n = round(n * 8); b = 0xE100 if n > 0 else 0xE120; n = abs(n)
    return "".join(chr(b + k) for k in range(13) if n >> k & 1)


class Polices:
    def __init__(self, ttf):
        self.ttf = ttf; f = TTFont(ttf); self.em, self.cm, self.hm = f["head"].unitsPerEm, f.getBestCmap(), f["hmtx"]
        self.fichiers, self.images, self.deja, self.icones, self.n, self.ni = {}, [], {}, [], 0xE200, 0xE400
        self.vues = {}

    def largeur(self, t, taille=10):
        return sum(BLANC * taille / 10 if c == " " else self.hm[self.cm.get(ord(c), "question")][0] * taille / self.em for c in t)

    def couper(self, t, maxi):
        """Raccourcit un nom trop long."""
        if self.largeur(t) <= maxi: return t
        while self.largeur(t + "…") > maxi: t = t[:-1].rstrip(" -'")
        return t + "…"

    def image(self, im, haut):
        """Une image de l'interface, dont le haut est « haut » unités sous le haut de la ligne de texte. Renvoie les lettres qui la
        dessinent ; elles avancent exactement de sa largeur."""
        r, w, h = "", im.width / S, im.height // S
        x = 0
        while x < im.width:
            l = min(64 * S, im.width - x); m = im.crop((x, 0, x + l, im.height)); a = np.array(m)
            if not a[:, -1, 3].any(): a[0, -1] = (0, 0, 0, 1)
            m = Image.fromarray(a); cle = hashlib.sha1(a.tobytes() + str((a.shape, haut)).encode()).hexdigest()
            if cle not in self.deja:
                c = chr(self.n); self.n += 1; self.deja[cle] = c
                b = io.BytesIO(); m.save(b, "PNG"); nom = f"i{ord(c):x}.png"; self.fichiers[f"assets/hdv/textures/font/{nom}"] = b.getvalue()
                self.images.append({"type": "bitmap", "file": f"hdv:font/{nom}", "height": h, "ascent": 7 - haut, "chars": [c]})
            r += self.deja[cle] + sp(l / S - (int(.5 + l / S) + 1)); x += l
        return r

    def icone(self, fichier, im, etages=1):
        """L'image d'un objet, 16 unités de haut, qui avance toujours de 18."""
        if fichier not in self.vues:
            a = np.array(im.convert("RGBA")); t = a.shape[1]; col = np.nonzero(a[:t, :, 3].any(axis=0))[0]
            avance = int(.5 + ((col[-1] + 1) if len(col) else t) * 16 / t) + 1
            if etages > 1:                      # toutes les images de l'animation sont dans la même lettre : la largeur est celle de la première
                pass
            c = chr(self.ni); self.ni += 1
            self.icones.append({"type": "bitmap", "file": fichier, "height": 16, "ascent": 11, "chars": [c] + ["\0"] * (etages - 1)})
            self.vues[fichier] = c, avance
        c, avance = self.vues[fichier]
        return c + sp(18 - avance)

    def chiffres(self):
        """Les quantités posées sur les objets : des chiffres blancs cernés de noir, de 5 unités de large chacun."""
        from PIL import ImageDraw, ImageFont
        im = Image.new("RGBA", (170, 32)); police = ImageFont.truetype(self.ttf, 27)
        for n in range(10):
            c = Image.new("RGBA", (17, 32)); ImageDraw.Draw(c).text((8.5, 27), str(n), font=police, fill="#FFFFFF", anchor="ms", stroke_width=2, stroke_fill="#1A0C16")
            if not np.array(c)[:, -1, 3].any(): c.putpixel((16, 0), (0, 0, 0, 1))
            im.paste(c, (n * 17, 0))
        b = io.BytesIO(); im.save(b, "PNG"); self.fichiers["assets/hdv/textures/font/chiffres.png"] = b.getvalue()
        return {"type": "bitmap", "file": "hdv:font/chiffres.png", "height": 8, "ascent": 2, "chars": ["0123456789"]}

    def ecrire(self):
        f = self.fichiers; ecrit = lambda n, d: f.__setitem__(f"assets/hdv/font/{n}.json", json.dumps({"providers": d}, ensure_ascii=False, separators=(",", ":")).encode())
        f["assets/hdv/font/texte.ttf"] = open(self.ttf, "rb").read()
        espace = lambda b: {"type": "space", "advances": ESPACES | {" ": b, "\u00a0": b}}
        texte = lambda t, bas: {"type": "ttf", "file": "hdv:texte.ttf", "size": t, "oversample": 8, "shift": [0, bas]}
        reste = {"type": "reference", "id": "minecraft:include/default"}
        ecrit("ui", [espace(BLANC), *self.images, texte(10, 0), reste])
        ecrit("pied", [espace(BLANC), texte(10, -1.25), reste])
        ecrit("onglet", [espace(BLANC), texte(10, 1), reste])
        ecrit("fin", [espace(BLANC * .9), texte(9, -.3), reste])
        ecrit("compte", [espace(BLANC), self.chiffres()])
        ecrit("icones", [espace(4), *self.icones])
        return f
