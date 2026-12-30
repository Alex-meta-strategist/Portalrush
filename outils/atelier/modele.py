"""Lit un .bbmodel, calcule ses poses et le dessine.  Sans dépendance au jeu.

    python modele.py infos  loup.bbmodel
    python modele.py image  loup.bbmodel loup.png [animation] [seconde] [yaw]
    python modele.py planche loup.bbmodel planche.png     toutes les vues, puis 8 images de chaque animation
"""
import base64
import io
import json
import sys

import numpy as np
from PIL import Image


def tourner(r):
    """Matrice d'une rotation Blockbench (x, puis y, puis z), en degrés."""
    x, y, z = np.radians(r)
    cx, sx, cy, sy, cz, sz = np.cos(x), np.sin(x), np.cos(y), np.sin(y), np.cos(z), np.sin(z)
    X = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Y = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Z = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return Z @ Y @ X


def M(r=np.eye(3), t=(0, 0, 0)):
    m = np.eye(4)
    m[:3, :3] = r
    m[:3, 3] = t
    return m


class Modele:
    """bones : {nom: origine, rotation, parent, cubes} ; order : parents avant enfants ; anims : {nom: durée, boucle, pistes}"""


def charger(chemin):
    d = json.load(open(chemin, encoding="utf8"))
    E = {e["uuid"]: e for e in d["elements"] if e.get("type", "cube") == "cube"}
    groupes = {g["uuid"]: g for g in d.get("groups", [])}  # Blockbench 5 range les groupes à part
    m = Modele()
    m.bones, m.order, m.anims = {}, [], {}

    def visiter(n, parent):
        n = {**groupes.get(n["uuid"], {}), **n}
        if n["name"] in m.bones:
            raise SystemExit(f"{chemin} : deux groupes s'appellent « {n['name']} ». Renomme l'un d'eux dans Blockbench.")
        m.bones[n["name"]] = dict(parent=parent, origin=np.array(n["origin"], float), rot=np.array(n.get("rotation") or [0, 0, 0], float),
                                  cubes=[E[c] for c in n["children"] if isinstance(c, str) and c in E])
        m.order.append(n["name"])
        for c in n["children"]:
            if not isinstance(c, str):
                visiter(c, n["name"])

    seuls = [c for c in d["outliner"] if isinstance(c, str) and c in E]
    if seuls:
        m.bones["_racine"] = dict(parent=None, origin=np.zeros(3), rot=np.zeros(3), cubes=[E[c] for c in seuls])
        m.order.append("_racine")
    for n in d["outliner"]:
        if not isinstance(n, str):
            visiter(n, None)
    m.textures = [Image.open(io.BytesIO(base64.b64decode(t["source"].split(",")[1]))).convert("RGBA") for t in d["textures"]]
    m.tex = m.textures[0]
    m.uv = (d.get("resolution", {}).get("width", m.tex.width), d.get("resolution", {}).get("height", m.tex.height))
    for a in d.get("animations", []):
        pistes = {}
        for v in a["animators"].values():
            ch = {}
            for k in v["keyframes"]:
                p = k["data_points"][0]
                try:
                    ch.setdefault(k["channel"], []).append((float(k["time"]), [float(p[c]) for c in "xyz"]))
                except ValueError:
                    raise SystemExit(f"{chemin} : l'animation « {a['name']} » contient une formule. Il faut des nombres.")
            for c in ch:
                ch[c].sort(key=lambda q: q[0])
            pistes[v["name"]] = {c: (np.array([q[0] for q in l]), np.array([q[1] for q in l])) for c, l in ch.items()}
        m.anims[a["name"].split(".")[-1]] = dict(len=a["length"], loop=a["loop"], tr=pistes)
    return m


def _valeur(ch, t, defaut):
    if ch is None:
        return np.array(defaut, float)
    T, V = ch
    return np.array([np.interp(t, T, V[:, i]) for i in range(3)])


def pose(m, anim=None, t=0):
    """Matrice de chaque groupe : coordonnées du modèle au repos -> modèle animé."""
    W = {}
    tr = m.anims[anim]["tr"] if anim else {}
    for n in m.order:
        b, a = m.bones[n], tr.get(n, {})
        r, p, s = _valeur(a.get("rotation"), t, (0, 0, 0)), _valeur(a.get("position"), t, (0, 0, 0)), _valeur(a.get("scale"), t, (1, 1, 1))
        L = M(t=b["origin"] + p * [-1, 1, 1]) @ M(tourner(b["rot"] + r * [-1, -1, 1])) @ np.diag([*s, 1]) @ M(t=-b["origin"])
        W[n] = (W[b["parent"]] if b["parent"] else np.eye(4)) @ L
    return W


COINS = {"north": [(1, 1, 0), (0, 1, 0), (0, 0, 0), (1, 0, 0)], "south": [(0, 1, 1), (1, 1, 1), (1, 0, 1), (0, 0, 1)],
         "east": [(1, 1, 1), (1, 1, 0), (1, 0, 0), (1, 0, 1)], "west": [(0, 1, 0), (0, 1, 1), (0, 0, 1), (0, 0, 0)],
         "up": [(0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)], "down": [(0, 0, 1), (1, 0, 1), (1, 0, 0), (0, 0, 0)]}


def dessiner(m, anim=None, t=0, yaw=28, pitch=12, taille=512, marge=.06, cadre=None):
    """Image RGBA du modèle, vu de devant quand yaw vaut 0. cadre=(centre, pixels par unité) fixe le cadrage."""
    W = pose(m, anim, t)
    y, p = np.radians(yaw), np.radians(pitch)
    droite, devant0 = np.array([-np.cos(y), 0, np.sin(y)]), np.array([np.sin(y), 0, np.cos(y)])
    devant = devant0 * np.cos(p) + np.array([0, -np.sin(p), 0])
    haut = devant0 * np.sin(p) + np.array([0, np.cos(p), 0])
    faces = []
    for n in m.order:
        for e in m.bones[n]["cubes"]:
            f, u = np.array(e["from"], float) - e.get("inflate", 0), np.array(e["to"], float) + e.get("inflate", 0)
            o = np.array(e["origin"], float)
            C = W[n] @ M(t=o) @ M(tourner(e.get("rotation") or [0, 0, 0])) @ M(t=-o)
            for k, F in e["faces"].items():
                if F.get("texture") is not None:
                    faces.append((np.array([[*np.where(np.array(c) == 1, u, f), 1] for c in COINS[k]]) @ C.T, F["uv"], F["texture"]))
    P = np.array([q[:, :3] for q, _, _ in faces])
    if cadre is None:
        a, b = P @ droite, P @ haut
        ech = taille * (1 - 2 * marge) / max(np.ptp(a), np.ptp(b))
        ox, oy = (a.max() + a.min()) / 2, (b.max() + b.min()) / 2
    else:
        c = np.array(cadre[0], float)
        ech, ox, oy = cadre[1], c @ droite, c @ haut
    lum = np.array([.35, .8, -.5]) / np.linalg.norm([.35, .8, -.5])
    im, prof = np.zeros((taille, taille, 4), np.uint8), np.full((taille, taille), 1e9)
    for q, uv, ti in faces:
        q = q[:, :3]
        nrm = -np.cross(q[1] - q[0], q[3] - q[0])
        if np.linalg.norm(nrm) < 1e-9:
            continue
        nrm /= np.linalg.norm(nrm)
        S = np.stack([(q @ droite - ox) * ech + taille / 2, -(q @ haut - oy) * ech + taille / 2, q @ devant], 1)
        A = np.array([S[1, :2] - S[0, :2], S[3, :2] - S[0, :2]]).T
        if abs(np.linalg.det(A)) < 1e-6:
            continue
        x0, y0 = np.maximum(np.floor(S[:, :2].min(0)).astype(int), 0)
        x1, y1 = np.minimum(np.ceil(S[:, :2].max(0)).astype(int) + 1, taille)
        if x0 >= x1 or y0 >= y1:
            continue
        X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5)
        s, r = np.linalg.inv(A) @ np.stack([X.ravel() - S[0, 0], Y.ravel() - S[0, 1]])
        s, r = s.reshape(X.shape), r.reshape(X.shape)
        z = S[0, 2] + s * (S[1, 2] - S[0, 2]) + r * (S[3, 2] - S[0, 2])
        tex = np.array(m.textures[ti if isinstance(ti, int) and ti < len(m.textures) else 0])
        kx, ky = tex.shape[1] / m.uv[0], tex.shape[0] / m.uv[1]
        tu = np.clip(((uv[0] + s * (uv[2] - uv[0])) * kx).astype(int), 0, tex.shape[1] - 1)
        tv = np.clip(((uv[1] + r * (uv[3] - uv[1])) * ky).astype(int), 0, tex.shape[0] - 1)
        c = tex[tv, tu]
        ok = (s >= 0) & (s <= 1) & (r >= 0) & (r <= 1) & (z < prof[y0:y1, x0:x1]) & (c[..., 3] > 20)
        o = c.copy()
        o[..., :3] = np.clip(c[..., :3] * (.55 + .5 * np.clip(nrm @ lum, -.2, 1)), 0, 255)
        o[..., 3] = 255
        im[y0:y1, x0:x1][ok] = o[ok]
        prof[y0:y1, x0:x1][ok] = z[ok]
    return Image.fromarray(im)


def planche(m, taille=300, images=8):
    """Une ligne de vues au repos, puis une ligne par animation, au même cadrage, avec le sol."""
    from PIL import ImageDraw
    def bornes(anim, t):
        W, pts = pose(m, anim, t), []
        for n in m.order:
            for e in m.bones[n]["cubes"]:
                o = np.array(e["origin"], float)
                C = W[n] @ M(t=o) @ M(tourner(e.get("rotation") or [0, 0, 0])) @ M(t=-o)
                if np.linalg.norm(C[:3, 0]) > .05:
                    pts += [(C @ np.array([*np.where(np.array(c) == 1, e["to"], e["from"]), 1]))[:3] for c in np.ndindex(2, 2, 2)]
        return np.array(pts)
    P = np.concatenate([bornes("idle" if "idle" in m.anims else None, 0)] + [bornes(a, m.anims[a]["len"] * u) for a in m.anims if a != "spawn" for u in (0, .5, 1)])
    lo, hi = P.min(0), P.max(0)
    lo[1] = max(lo[1], -2)
    centre, ech = (0, (lo[1] + hi[1]) / 2, (lo[2] + hi[2]) / 2), taille * .92 / max(hi[1] - lo[1], hi[2] - lo[2], hi[0] - lo[0])
    im = Image.new("RGB", (taille * images, taille * (1 + len(m.anims))), (58, 66, 84))
    D = ImageDraw.Draw(im)

    def case(i, j, anim, t, yaw, pitch, texte):
        sol = taille / 2 + centre[1] * ech * np.cos(np.radians(pitch))
        D.line([(i * taille, j * taille + sol), ((i + 1) * taille, j * taille + sol)], fill=(90, 100, 122))
        q = dessiner(m, anim, t, yaw, pitch, taille, cadre=(centre, ech))
        im.paste(q, (i * taille, j * taille), q)
        D.text((i * taille + 6, j * taille + 5), texte, fill=(230, 232, 238))
    r = "idle" if "idle" in m.anims else None
    for i, (y, p, n) in enumerate(((0, 0, "devant"), (30, 12, "trois quarts"), (90, 0, "profil droit"), (150, 12, "trois quarts dos"), (180, 0, "dos"), (270, 0, "profil gauche"), (30, 50, "dessus"), (30, -20, "dessous"))[:images]):
        case(i, 0, r, 0, y, p, n)
    for j, (a, v) in enumerate(m.anims.items(), 1):
        for i in range(images):
            t = v["len"] * i / (images if v["loop"] == "loop" else images - 1)
            case(i, j, a, t, 65, 8, f"{a}  {t:.2f} s")
    return im


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    m = charger(sys.argv[2])
    if sys.argv[1] == "infos":
        pts = np.array([[*c, 1] for n in m.order for e in m.bones[n]["cubes"] for c in (e["from"], e["to"])])
        print("groupes :", ", ".join(m.order))
        print("cubes   :", sum(len(b["cubes"]) for b in m.bones.values()), "  taille (blocs) :", np.round(np.ptp(pts[:, :3], axis=0) / 16, 2))
        for a, v in m.anims.items():
            print(f"animation {a:16} {v['len']:5.2f} s = {round(v['len'] * 20):3} ticks   {'boucle' if v['loop'] == 'loop' else 'une fois'}")
    elif sys.argv[1] == "planche":
        planche(m).save(sys.argv[3])
    else:
        a = sys.argv[4:] + [None] * 3
        dessiner(m, a[0], float(a[1] or 0), float(a[2] or 28)).save(sys.argv[3])
