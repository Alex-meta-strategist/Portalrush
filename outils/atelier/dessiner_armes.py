"""Dessine une arme par le code et l'enregistre en .bbmodel, avec sa texture peinte et sa tenue en main.

Écris une recette par arme (exemple complet : assets/exemple_arme.py), puis ouvre le .bbmodel dans Blockbench pour
la retoucher. Une recette empile des cubes ; l'arme est debout, pointe en haut, le tranchant vers la gauche (x petit).

    from dessiner_armes import Arme, bandes, motif
    A = Arme("croc_meute", graine=11)
    A.groupe("poignee")
    A.centre("poignee", 8, -3.5, 4, 2, 2, "cuir")            # nom, x, bas, haut, largeur, épaisseur, matière
    p = A.segment("croc_1", (8, 6.5), 0, 5, 4.5, 2, "os")    # nom, départ, angle, longueur, largeur, épaisseur, matière
    p = A.segment("croc_2", p, 22.5, 5, 4, 1.8, "os")        # repart du bout ; angle multiple de 22,5
    A.enregistrer("croc_meute.bbmodel", poignee=.25, echelle=.56, angle=-14)

Unités : pixels de Blockbench (16 = un bloc). Le jeu refuse tout ce qui sort de -16 à 32.
"""
import base64
import io
import json
import math
import uuid

import numpy as np
from PIL import Image

from modele import tourner

T = lambda *a: [tuple(c) for c in a]
MATIERES = {  # du plus foncé au plus clair
    "bois": T((53, 33, 15), (77, 50, 27), (102, 70, 39), (128, 92, 55)), "bois_noir": T((42, 28, 24), (61, 42, 34), (82, 58, 46), (106, 77, 60)), "bois_rouge": T((42, 26, 18), (63, 40, 27), (87, 56, 38), (112, 74, 51)),
    "cuir": T((31, 20, 16), (48, 32, 26), (68, 45, 34), (90, 61, 45), (112, 80, 60)), "os": T((138, 120, 88), (171, 153, 116), (202, 187, 149), (228, 215, 181), (244, 236, 212)),
    "acier": T((52, 55, 58), (76, 81, 84), (106, 112, 114), (141, 147, 147)), "fil": T((141, 147, 147), (179, 184, 181), (221, 224, 218), (238, 240, 236)),
    "acier_noir": T((23, 24, 28), (38, 40, 48), (56, 59, 69), (79, 83, 95), (108, 113, 126)), "fil_noir": T((79, 83, 95), (108, 113, 126), (150, 155, 166), (186, 191, 200)),
    "braise": T((168, 52, 12), (236, 95, 18), (253, 147, 31), (255, 200, 69), (255, 236, 150)), "orage": T((84, 84, 205), (122, 124, 255), (134, 200, 255), (196, 238, 255), (255, 255, 255)),
    "plume": T((40, 43, 76), (58, 63, 107), (86, 93, 140), (112, 120, 168)), "poil": T((58, 56, 58), (80, 76, 75), (105, 99, 95), (133, 125, 117), (165, 155, 143)), "poil_brun": T((39, 28, 23), (59, 42, 33), (84, 61, 47), (111, 83, 64)),
    "rouge": T((112, 30, 20), (147, 40, 24), (165, 51, 29), (188, 70, 42)), "corne": T((31, 27, 28), (45, 39, 39), (61, 53, 52), (79, 69, 67)), "or": T((150, 96, 22), (204, 142, 40), (246, 196, 72), (255, 232, 140))}
POIDS = {4: (.16, .36, .36, .12), 5: (.06, .2, .38, .28, .08)}
FACES = {"north": ("x", "y", 0, 1), "south": ("x", "y", 0, 1), "east": ("z", "y", 2, 1), "west": ("z", "y", 2, 1), "up": ("x", "z", 0, 2), "down": ("x", "z", 0, 2)}


def bandes(lignes, matiere, largeur, ton=1, faces=("north", "south", "east", "west")):
    """Bandes peintes en travers, aux lignes de pixels données."""
    return dict(faces=faces, miroir=False, px=[(u, y, matiere, (ton + (u * 7 + y * 3) % 3) % len(MATIERES[matiere])) for y in lignes for u in range(largeur)])


def motif(lignes, matiere, faces=("north", "south")):
    """Motif dessiné en texte : « . » vide, un chiffre = le ton (0 = le plus foncé)."""
    return dict(faces=faces, px=[(u, v, matiere, int(c)) for v, l in enumerate(lignes) for u, c in enumerate(l) if c not in ". "])


class Arme:
    def __init__(s, id, graine):
        s.id, s.cubes, s.r, s.g = id, [], np.random.default_rng(graine), "arme"

    def groupe(s, nom):
        s.g = nom

    def cube(s, nom, de, a, matiere, tourne=None, pivot=None, motif=None, lumiere=0, sens=None):
        """tourne = ("z", 45) ; lumiere de 0 à 15 ; sens = axe du fil de la matière."""
        de, a = np.array(de, float), np.array(a, float)
        de, a = np.minimum(de, a), np.maximum(de, a)
        s.cubes.append(dict(n=nom, g=s.g, f=de, t=a, mat=matiere, rot=np.zeros(3) if tourne is None else np.array([tourne[1] if k == tourne[0] else 0 for k in "xyz"], float),
                            o=(de + a) / 2 if pivot is None else np.array(pivot, float), motif=motif or [], lum=lumiere, sens=sens))

    def centre(s, nom, x, bas, haut, largeur, epaisseur, matiere, z=8, **k):
        """Cube centré sur l'axe de l'arme."""
        s.cube(nom, (x - largeur / 2, bas, z - epaisseur / 2), (x + largeur / 2, haut, z + epaisseur / 2), matiere, **k)

    def segment(s, nom, depart, angle, longueur, largeur, epaisseur, matiere, z=8, recul=0, **k):
        """Tronçon dans le plan de l'arme : 0 = vers le haut, positif = vers le tranchant. Renvoie son bout."""
        q = round(angle / 90)
        r, (x, y), L0, L, w = angle - 90 * q, depart, -recul, longueur, largeur
        b = {0: ((x - w / 2, y + L0), (x + w / 2, y + L)), 1: ((x - L, y - w / 2), (x - L0, y + w / 2)), 2: ((x - w / 2, y - L), (x + w / 2, y - L0)), 3: ((x + L0, y - w / 2), (x + L, y + w / 2))}[q % 4]
        s.cube(nom, (*b[0], z - epaisseur / 2), (*b[1], z + epaisseur / 2), matiere, tourne=("z", r) if abs(r) > .01 else None, pivot=(x, y, z), sens="y" if q % 2 == 0 else "x", **k)
        a = math.radians(angle)
        return x - math.sin(a) * L, y + math.cos(a) * L

    # ------------------------------------------------------------------ texture
    def _peindre(s, c, face, w, h):
        r, P = s.r, np.array(MATIERES[c["mat"]], float)
        n, d, (hx, vx) = len(P), c["t"] - c["f"], FACES[face][:2]
        long, m = c["sens"] or "xyz"[int(np.argmax(d))], c["mat"]
        axe = 1 if long == vx else 0 if long == hx else None
        seuils = np.cumsum(POIDS[n])[:-1]
        idx = np.searchsorted(seuils, r.random((h, w)))
        yy, xx = np.mgrid[0:h, 0:w]
        if m.startswith("bois") and axe is not None:                 # veines
            col = np.searchsorted(seuils, r.random(w if axe == 1 else h))
            idx = np.where(r.random((h, w)) < .62, np.repeat(col[None, :], h, 0) if axe == 1 else np.repeat(col[:, None], w, 1), idx)
        if m == "cuir" and axe is not None:                          # lanières enroulées
            idx = np.where((yy if axe == 1 else xx) % 3 == 2, 1, np.where(r.random((h, w)) < .3, 3, 2))
            idx = np.where(r.random((h, w)) < .06, 4, idx)
        if m in ("os", "fil", "fil_noir"):
            idx = np.clip(idx + (r.random((h, w)) < .25), 0, n - 1)
            if m == "os" and axe is not None and max(w, h) > 3:      # base sombre, pointe claire
                t = np.linspace(1, 0, h)[:, None] if axe == 1 else np.linspace(0, 1, w)[None, :]
                idx = np.clip(np.round(idx * .55 + 1.3 + 1.1 * t - .5), 0, n - 1).astype(int)
        if m in ("acier", "acier_noir"):                             # plaques et éclats
            q = np.kron(r.random((h // 2 + 2, w // 2 + 2)), np.ones((2, 2)))[r.integers(2):, r.integers(2):][:h, :w]
            idx = np.where(r.random((h, w)) < .7, np.searchsorted(seuils, q), idx)
            if face in ("north", "south") and min(w, h) > 2:
                idx[0], idx[-1] = np.clip(idx[0] + 1, 0, n - 1), np.clip(idx[-1] - 1, 0, n - 1)
        if m in ("braise", "orage"):                                 # cœur clair
            cx = (np.minimum(xx + .5, w - xx - .5) / max(w / 2, 1) + np.minimum(yy + .5, h - yy - .5) / max(h / 2, 1)) / 2
            idx = np.clip(np.round(.6 + 2.2 * cx + r.normal(0, .55, (h, w))), 0, n - 1).astype(int)
            if m == "orage":
                idx = np.where((xx + yy) % 5 == 0, np.clip(idx + 1, 0, n - 1), idx)
        im = P[np.clip(idx, 0, n - 1)]
        for mo in c["motif"]:
            for u, v, mat, k in mo["px"] if face in mo["faces"] else []:
                u = w - 1 - u if face == "south" and mo.get("miroir", True) else u
                if 0 <= u < w and 0 <= v < h:
                    im[v, u] = MATIERES[mat][k]
        return im.astype(np.uint8)

    def _texture(s):
        F = [(i, f, *(max(1, int(math.ceil((c["t"] - c["f"])[k] - 1e-6))) for k in (ia, ib))) for i, c in enumerate(s.cubes) for f, (_, _, ia, ib) in FACES.items()]
        F.sort(key=lambda q: (-q[3], -q[2]))
        S = next(t for t in (16, 32, 48, 64, 96, 128, 256) if t * t > sum(w * h for *_, w, h in F) * 1.18)
        while True:
            x = y = ligne = 0
            s.pos, ok = {}, True
            for i, f, w, h in F:
                if x + w > S:
                    x, y, ligne = 0, y + ligne, 0
                if y + h > S:
                    ok = False
                    break
                s.pos[(i, f)] = (x, y, w, h)
                x, ligne = x + w, max(ligne, h)
            if ok:
                break
            S = {16: 32, 32: 48, 48: 64, 64: 96, 96: 128, 128: 256}[S]
        S = {48: 64, 96: 128}.get(S, S)
        im = np.zeros((S, S, 4), np.uint8)
        for (i, f), (x, y, w, h) in sorted(s.pos.items()):
            im[y:y + h, x:x + w, :3], im[y:y + h, x:x + w, 3] = s._peindre(s.cubes[i], f, w, h), 255
        s.S, s.tex = S, Image.fromarray(im)

    # ------------------------------------------------------------------ tenue en main
    def _affichage(s, poignee, echelle, angle, echelle_3e):
        P = np.array([tourner(c["rot"]) @ (np.where(np.array(k) == 1, c["t"], c["f"]) - c["o"]) + c["o"] - 8 for c in s.cubes for k in np.ndindex(2, 2, 2)])
        R = lambda r: tourner([r[0], 0, 0]) @ tourner([0, r[1], 0]) @ tourner([0, 0, r[2]])
        arrondi = lambda v: [round(float(x), 2) for x in v]

        def tenir(rot, e, main):                                     # la poignée arrive dans la main
            return dict(rotation=list(rot), translation=arrondi(np.array(main) - R(rot) @ np.array([0, (poignee - 8) * e, 0])), scale=[e] * 3)

        def cadrer(rot, taille, haut=0, maxi=2):                     # l'arme remplit la case
            Q = P @ R(rot).T
            lo, hi = Q.min(0), Q.max(0)
            e = round(min(maxi, taille / max((hi - lo)[:2])), 3)
            t = -(lo + hi) / 2 * e
            t[1], t[2] = t[1] + haut, 0
            return dict(rotation=list(rot), translation=arrondi(t), scale=[e] * 3)
        m1, m3 = (-.6, -1.2, -3.2), (0, -1.36, 1.45)
        return {"thirdperson_righthand": tenir((0, -90, 10), echelle_3e, m3), "thirdperson_lefthand": tenir((0, 90, -10), echelle_3e, m3), "firstperson_righthand": tenir((0, -78, angle), echelle, m1),
                "firstperson_lefthand": tenir((0, 102, -angle), echelle, m1), "gui": cadrer((18, -28, -45), 15.6), "fixed": cadrer((0, 180, -45), 17), "ground": cadrer((0, 0, -45), 14, 4, .55)}

    def enregistrer(s, chemin, poignee=.25, echelle=.5, angle=-12, echelle_3e=1.):
        """poignee : hauteur tenue par la main ; echelle et angle : première personne."""
        for c in s.cubes:
            if min(*c["f"], *c["t"]) < -16 or max(*c["f"], *c["t"]) > 32:
                raise SystemExit(f"{s.id} : « {c['n']} » sort des limites du jeu (-16 à 32)")
        s._texture()
        u, arrondi, P, G = lambda k: str(uuid.uuid5(uuid.NAMESPACE_URL, f"portalrush/{s.id}/{k}")), lambda v: [round(float(x), 4) for x in v], [], {}
        for i, c in enumerate(s.cubes):
            G.setdefault(c["g"], []).append(u(i))
            uv = lambda f: (lambda x, y, w, h: [x, y, x + w, y + h])(*s.pos[(i, f)])
            P.append({"name": c["n"], "box_uv": False, "rescale": False, "locked": False, "light_emission": c["lum"], "render_order": "default", "allow_mirror_modeling": True, "from": arrondi(c["f"]), "to": arrondi(c["t"]), "autouv": 0,
                      "color": list(MATIERES).index(c["mat"]) % 8, "origin": arrondi(c["o"]), "rotation": arrondi(c["rot"]), "faces": {f: {"uv": uv(f), "texture": 0} for f in ("north", "east", "south", "west", "up", "down")}, "type": "cube", "uuid": u(i)})
        b = io.BytesIO()
        s.tex.save(b, "PNG")
        json.dump({"meta": {"format_version": "4.10", "model_format": "java_block", "box_uv": False}, "name": s.id, "parent": "", "ambientocclusion": True, "front_gui_light": True, "visible_box": [1, 1, 0], "variable_placeholders": "",
                   "variable_placeholder_buttons": [], "timeline_setups": [], "unhandled_root_fields": {}, "resolution": {"width": s.S, "height": s.S}, "elements": P,
                   "outliner": [{"name": g, "origin": [8, 8, 8], "color": k % 8, "uuid": u("g" + g), "export": True, "mirror_uv": False, "isOpen": False, "locked": False, "visibility": True, "autouv": 0, "children": l} for k, (g, l) in enumerate(G.items())],
                   "textures": [{"path": "", "name": s.id + ".png", "folder": "item/armes", "namespace": "", "id": "0", "width": s.S, "height": s.S, "uv_width": s.S, "uv_height": s.S, "particle": True, "layers_enabled": False, "render_mode": "default",
                                 "render_sides": "auto", "visible": True, "internal": True, "saved": False, "uuid": u("tex"), "source": "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()}],
                   "display": s._affichage(poignee, echelle, angle, echelle_3e)}, open(chemin, "w", encoding="utf8"), ensure_ascii=False)
