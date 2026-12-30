"""Crée un monstre 3D de zéro : squelette, cubes, texture peinte, animations, et l'enregistre en .bbmodel.

Écris une recette par monstre (exemples complets : assets/exemple_bipede.py et assets/exemple_quadrupede.py).

    from dessiner_monstres import Monstre, dessin
    M = Monstre("gardetourbe", graine=4)
    M.bipede(hanches=13, epaules=25, ecart_epaules=7, ecart_jambes=2.5)     # ou M.quadrupede(...) ou M.flottant(...)
    M.cube("torso", "poitrine", (-5, 18, -3), (10, 8, 6), "peau")           # groupe, nom, coin bas, taille, matière
    M.paire("arm", "epaule", (5, 21, -2), (4, 5, 4), "peau")                # les deux côtés d'un coup
    M.animer_bipede(lourdeur=.6)                                            # repos, marche, course, mort
    M.frappe_haute("attack", 1.1)                                           # annonce le tick où le coup arrive
    M.enregistrer("gardetourbe.bbmodel")

Repères : 16 unités = 1 bloc, 1 unité = 1 pixel de texture. Le monstre regarde vers -Z, pieds à y = 0, sa droite est
du côté des x positifs (suffixe _right). Les tailles de cubes sont des nombres entiers ; les positions sont libres.

Angles des poses, en degrés, comme dans Blockbench :
    x : un bras ou une jambe négatif se lève vers l'avant ; un torse ou une tête positif se penche en avant
    y : positif = se tourne vers sa droite        z : positif = le bas du membre part vers sa droite
"""
import base64
import hashlib
import io
import json
import math
import uuid
from pathlib import Path

import numpy as np
from PIL import Image

from dessiner_armes import MATIERES as BASES
from modele import M as matrice
from modele import tourner

T = lambda *a: [tuple(c) for c in a]
# matière : (tons du plus foncé au plus clair, grain)
MATIERES = {**{k: (v, {"poil": "poil", "poil_brun": "poil", "os": "os", "corne": "os", "cuir": "cuir", "braise": "lueur", "orage": "lueur", "bois": "ecorce", "bois_noir": "ecorce", "bois_rouge": "ecorce"}.get(k, "uni")) for k, v in BASES.items()},
            "peau": (T((120, 72, 46), (150, 92, 60), (176, 112, 74), (197, 134, 92)), "peau"), "peau_pale": (T((122, 116, 104), (150, 144, 130), (176, 170, 154), (200, 195, 180)), "peau"),
            "peau_verte": (T((44, 58, 38), (60, 78, 49), (80, 100, 62), (104, 126, 78)), "peau"), "mousse": (T((34, 48, 22), (50, 70, 30), (70, 94, 40), (94, 120, 52), (124, 148, 70)), "mousse"),
            "tourbe": (T((26, 20, 16), (38, 29, 23), (52, 40, 31), (68, 53, 40)), "roche"), "roche": (T((62, 62, 64), (84, 84, 86), (106, 106, 107), (130, 130, 130), (152, 152, 150)), "roche"),
            "ecorce": (T((38, 28, 21), (56, 42, 31), (76, 58, 43), (98, 77, 57)), "ecorce"), "tissu": (T((120, 92, 58), (146, 114, 74), (170, 138, 94), (192, 162, 116)), "tissu"),
            "glace": (T((92, 140, 180), (124, 176, 210), (160, 206, 232), (200, 230, 246), (240, 250, 255)), "lueur"), "champignon": (T((116, 34, 26), (150, 46, 32), (182, 62, 40), (206, 86, 56)), "peau"),
            "noir": (T((10, 8, 10), (20, 17, 20), (32, 28, 32)), "uni"), "blanc": (T((196, 192, 184), (222, 218, 210), (244, 242, 236)), "uni"), "lueur_verte": (T((60, 120, 40), (110, 176, 56), (170, 220, 90), (224, 250, 160)), "lueur")}
COTES = ((1, "_right"), (-1, "_left"))
FPS = 40


def dessin(lignes, couleurs, face="north", u=0, v=0):
    """Détail peint à la main (yeux, peinture de guerre). « . » = rien ; sinon une lettre de couleurs = {"n": ("noir", 0)}.

    On dessine la face comme on la voit de devant. u, v = coin de départ. face peut être une liste.
    """
    return dict(faces=[face] if isinstance(face, str) else face, u=u, v=v, px=[(x, y, *couleurs[c]) for y, l in enumerate(lignes) for x, c in enumerate(l) if c not in ". "])


# ------------------------------------------------------------------ courbes
doux = lambda u: u * u * (3 - 2 * u)              # part et arrive doucement
elan = lambda u: u * u * u                        # accélère : pour frapper
arret = lambda u: 1 - (1 - u) ** 3                # freine : pour encaisser, retomber
droit = lambda u: u
sin = lambda x: math.sin(2 * math.pi * x)
cos = lambda x: math.cos(2 * math.pi * x)


def euler(R):
    y = math.asin(max(-1, min(1, -R[2, 0])))
    if abs(R[2, 0]) < .999999:
        return np.degrees([math.atan2(R[2, 1], R[2, 2]), y, math.atan2(R[1, 0], R[0, 0])])
    return np.degrees([math.atan2(-R[1, 2], R[1, 1]), y, 0])


SIGNES = np.array([-1., -1., 1.])


def _empreinte(doc):
    return hashlib.sha1(json.dumps({k: v for k, v in doc.items() if k != "recette"}, sort_keys=True).encode()).hexdigest()


class Monstre:
    def __init__(s, id, graine=1):
        s.id, s.r, s.groupes, s.ordre, s.anims = id, np.random.default_rng(graine), {}, [], {}
        s.jambes, s.souples, s.garde, s.matieres, s.impacts = [], [], {}, dict(MATIERES), {}
        s.pousse, s.arme, s.main = {}, None, "right"

    # ------------------------------------------------------------------ forme
    def os(s, nom, pivot, parent=None, rot=(0, 0, 0)):
        """Un groupe, qui tourne autour de son pivot."""
        if nom in s.groupes:
            raise SystemExit(f"{s.id} : le groupe « {nom} » existe déjà")
        s.groupes[nom] = dict(pivot=np.array(pivot, float), parent=parent, rot=np.array(rot, float), cubes=[])
        s.ordre.append(nom)

    def matiere(s, nom, tons, grain="uni"):
        """Nouvelle matière. grain : uni, peau, poil, mousse, roche, ecorce, tissu, cuir, os, lueur."""
        s.matieres[nom] = (T(*tons), grain)

    def cube(s, groupe, nom, coin, taille, matiere, gonfle=0, tourne=(0, 0, 0), pivot=None, motifs=(), franges=0, lueur=0, dessus=None, dessous=None):
        """gonfle : épaissit sans changer la texture (0.25 pour un vêtement) ; franges : bas effiloché, en pixels.

        dessus=("mousse", 3) : une autre matière coule du haut sur 3 pixels ; dessous=("soies_claires", 4) : pareil depuis le bas.
        """
        if any(int(v) != v or v < 1 for v in taille):
            raise SystemExit(f"{s.id}, « {nom} » : la taille doit être en nombres entiers, au moins 1 (utilise gonfle pour ajuster)")
        if getattr(s, "pret", False):
            raise SystemExit(f"{s.id}, « {nom} » : ajoute tous les cubes avant la première animation")
        if matiere not in s.matieres:
            raise SystemExit(f"{s.id}, « {nom} » : matière inconnue « {matiere} »")
        coin, taille = np.array(coin, float), np.array(taille, int)
        s.groupes[groupe]["cubes"].append(dict(nom=nom, f=coin, t=coin + taille, d=taille, mat=matiere, gonfle=gonfle, rot=np.array(tourne, float), o=coin + taille / 2 if pivot is None else np.array(pivot, float),
                                               motifs=[motifs] if isinstance(motifs, dict) else list(motifs), franges=franges, lueur=lueur, dessus=dessus, dessous=dessous))

    def paire(s, groupe, nom, coin, taille, matiere, tourne=(0, 0, 0), pivot=None, **k):
        """Un cube à droite et son reflet à gauche. Si groupe_right n'existe pas, les deux vont dans le même groupe."""
        for c, suf in COTES:
            x = coin[0] if c > 0 else -coin[0] - taille[0]
            s.cube(groupe + suf if groupe + suf in s.groupes else groupe, nom + suf, (x, *coin[1:]), taille, matiere, tourne=(tourne[0], tourne[1] * c, tourne[2] * c), pivot=None if pivot is None else (pivot[0] * c, *pivot[1:]), **k)

    def _fils(s, n):
        return next((m for m in s.ordre if s.groupes[m]["parent"] == n and s.groupes[m]["pivot"][1] < s.groupes[n]["pivot"][1] and n.split("_")[-1] == m.split("_")[-1]), None)

    def membre(s, groupe, largeur, epaisseur, matiere, avance=0, haut=1, bas=0, longueur=None, nom=None, **k):
        """Remplit un segment de membre, de son pivot jusqu'au pivot suivant, des deux côtés. haut, bas : dépassements."""
        for _, suf in COTES:
            n = groupe + suf
            x, y, z = s.groupes[n]["pivot"]
            L = longueur or y - s.groupes[s._fils(n)]["pivot"][1]
            h = int(math.ceil(L + haut + bas - 1e-6))
            s.cube(n, (nom or groupe) + suf, (x - largeur / 2, y + haut - h, z - epaisseur / 2 + avance), (largeur, h, epaisseur), matiere, **k)

    def pied(s, groupe, largeur, longueur, matiere, hauteur=3, talon=1.5, nom=None, **k):
        """Un pied ou une patte, posé au sol des deux côtés. talon : ce qui dépasse derrière la cheville."""
        for J in s.jambes:
            n = J["chaine"][-1]
            if n.startswith(groupe):
                x, y, z = s.groupes[n]["pivot"]
                s.cube(n, (nom or groupe) + n[len(groupe):], (x - largeur / 2, y - J["cheville"][1], z + talon - longueur), (largeur, hauteur, longueur), matiere, **k)

    # ------------------------------------------------------------------ squelettes prêts à l'emploi
    def bipede(s, hanches=13, epaules=25, ecart_epaules=7, ecart_jambes=2.5, coude=None, main=None, tete=None, taille=None, flexion=1.):
        """root > body > torso > head, arm > forearm > main ; body > leg > shin > foot."""
        s.genre, g, co = "bipede", hanches / 13, coude or epaules - (epaules - hanches) * .52
        s.os("root", (0, 0, 0))
        s.os("body", (0, hanches, 0), "root")
        s.os("torso", (0, taille or hanches + 2, 0), "body")
        s.os("head", (0, tete or epaules + 2, 0), "torso")
        for c, suf in COTES:
            s.os("arm" + suf, (ecart_epaules * c, epaules, 0), "torso")
            s.os("forearm" + suf, (ecart_epaules * c, co, 0), "arm" + suf)
            s.os("main" + suf, (ecart_epaules * c, main or co - (epaules - co) * 1.1, 0), "forearm" + suf)
        for c, suf in COTES:
            s.os("leg" + suf, (ecart_jambes * c, hanches, 0), "body")
            s.os("shin" + suf, (ecart_jambes * c, 7 * g, 0), "leg" + suf)
            s.os("foot" + suf, (ecart_jambes * c, 2 * g, 0), "shin" + suf)
            s.jambes.append(dict(nom=suf[1:], chaine=["leg" + suf, "shin" + suf, "foot" + suf], genou=1, cheville=np.array([ecart_jambes * c, 2 * g, -.4 + .8 * (c < 0)]), jarret=0))
        s.baisse, s.taille = flexion * g, g
        s.garde = {"arm_right": (-6, 0, 8), "arm_left": (-6, 0, -8), "forearm_right": (-22, 0, 0), "forearm_left": (-22, 0, 0), "torso": (4, 0, 0), "head": (-3, 0, 0)}

    def quadrupede(s, dos=16, avant=-7, arriere=8, ecart=4, cou=(0, 17, -10), tete=(0, 18, -15), queue=None, flexion=1.):
        """root > body > chest (cou, tête, pattes avant) et hips (queue, pattes arrière)."""
        s.genre, g = "quadrupede", dos / 16
        s.os("root", (0, 0, 0))
        s.os("body", (0, dos, 0), "root")
        s.os("chest", (0, dos, avant * .15), "body")
        s.os("neck", cou, "chest")
        s.os("head", tete, "neck")
        s.os("hips", (0, dos, arriere * .15), "body")
        if queue:
            s.os("tail", queue, "hips")
        for c, suf in COTES:
            s.os("leg_front" + suf, (ecart * c, 13 * g, avant), "chest")
            s.os("foreleg" + suf, (ecart * c, 7 * g, avant), "leg_front" + suf)
            s.os("paw_front" + suf, (ecart * c, 1.5 * g, avant), "foreleg" + suf)
            s.jambes.append(dict(nom="avant_" + suf[1:], chaine=["leg_front" + suf, "foreleg" + suf, "paw_front" + suf], genou=-1, cheville=np.array([ecart * c, 1.5 * g, avant - .5]), jarret=0))
        for c, suf in COTES:
            s.os("leg_back" + suf, (ecart * c, 14 * g, arriere), "hips")
            s.os("shin" + suf, (ecart * c, 8.5 * g, arriere), "leg_back" + suf)
            s.os("hock" + suf, (ecart * c, 3.5 * g, arriere), "shin" + suf)
            s.os("paw_back" + suf, (ecart * c, -1 * g, arriere), "hock" + suf)
            s.jambes.append(dict(nom="arriere_" + suf[1:], chaine=["leg_back" + suf, "shin" + suf, "hock" + suf, "paw_back" + suf], genou=1, cheville=np.array([ecart * c, 1.5 * g, arriere + 1.5]), jarret=20))
        s.baisse, s.taille, s.garde = flexion * g, g, {}

    def flottant(s, centre=18, epaules=24, ecart_epaules=7, tete=None):
        """root > body > torso > head, arm > forearm > main. Pas de jambes : ajoute des voiles avec os() et souple()."""
        s.genre, s.baisse, s.taille = "flottant", 0, centre / 18
        s.os("root", (0, 0, 0))
        s.os("body", (0, centre, 0), "root")
        s.os("torso", (0, centre, 0), "body")
        s.os("head", (0, tete or epaules + 2, 0), "torso")
        for c, suf in COTES:
            s.os("arm" + suf, (ecart_epaules * c, epaules, 0), "torso")
            s.os("forearm" + suf, (ecart_epaules * c, epaules - 6, 0), "arm" + suf)
            s.os("main" + suf, (ecart_epaules * c, epaules - 12, 0), "forearm" + suf)
        s.garde = {"arm_right": (-20, 0, 14), "arm_left": (-20, 0, -14), "forearm_right": (-40, 0, 0), "forearm_left": (-40, 0, 0)}

    def tient(s, groupe, repos=18, main="right"):
        """Déclare l'arme tenue : les attaques et la mort la font tourner. Dessine-la à l'horizontale, pointe vers -Z."""
        s.arme, s.main = groupe, main
        s.garde[groupe] = (repos, 0, 0)

    def souple(s, groupe, bout, raideur=60, amorti=7, bornes=(-60, 60), pesanteur=0):
        """Ce groupe traîne derrière le mouvement (cape, queue, oreilles, chaînes). bout = position de son extrémité.

        Déclare le haut d'une chaîne avant le bas. bornes : angles x permis, pour ne pas entrer dans le corps.
        """
        s.souples.append(dict(nom=groupe, bout=np.array(bout, float), k=raideur, c=amorti, bornes=bornes, g=pesanteur))

    def pan(s, groupe, sens):
        """Pan de tissu poussé par les cuisses. sens = -1 devant, 1 derrière."""
        s.pousse[groupe] = sens

    # ------------------------------------------------------------------ cinématique
    def _monde(s, v, arreter=None):
        """v : {groupe: (rotation, position)} en valeurs de Blockbench -> matrice de chaque groupe"""
        W = {}
        for n in s.ordre:
            b, (r, p, e) = s.groupes[n], v.get(n, (np.zeros(3), np.zeros(3), 1.))
            L = matrice(t=b["pivot"] + p * np.array([-1, 1, 1])) @ matrice(tourner(b["rot"] + r * SIGNES)) @ np.diag([e, e, e, 1]) @ matrice(t=-b["pivot"])
            W[n] = (W[b["parent"]] if b["parent"] else np.eye(4)) @ L
        return W

    def _poser(s, n, R):
        """rotation R du groupe -> valeurs x, y, z d'image clé"""
        r = (euler(R) - s.groupes[n]["rot"]) * SIGNES
        return (r + 180) % 360 - 180

    def _semelle(s, n, angle):
        """point le plus bas du pied, par rapport à la cheville, quand il bascule"""
        g, bas = s.groupes[n], 0
        for c in g["cubes"]:
            for y in (c["f"][1], c["t"][1]):
                for z in (c["f"][2], c["t"][2]):
                    a = math.radians(angle)
                    bas = min(bas, (y - g["pivot"][1]) * math.cos(a) - (z - g["pivot"][2]) * math.sin(a))
        return bas

    def _jambe(s, v, J, decal):
        """Pose le pied à l'endroit voulu et plie la jambe en conséquence. decal = (droite, haut, arrière, bascule du pied)."""
        W, C = s._monde(v), J["chaine"]
        P = [s.groupes[n]["pivot"] for n in C]
        par = W[s.groupes[C[0]]["parent"]]
        bascule = -decal[3] if len(decal) > 3 else 0
        cible = J["cheville"] + np.array(decal[:3], float) + (0, s._semelle(C[-1], 0) - s._semelle(C[-1], bascule), 0)
        if len(C) == 4:                                                         # jarret : tenu à un angle presque fixe, il se plie en levant la patte
            a = math.radians(J["jarret"] + 6 * decal[1] - 3.5 * decal[2])
            d3 = P[3] - P[2]
            cible = cible - np.array([0, d3[1] * math.cos(a) - d3[2] * math.sin(a), d3[1] * math.sin(a) + d3[2] * math.cos(a)])
        t = (np.linalg.inv(par) @ np.array([*cible, 1]))[:3] - P[0]
        gam = math.atan2(t[0], -t[1])
        y, z = -math.hypot(t[0], t[1]), t[2]
        d1, d2 = (P[1] - P[0])[1:], (P[2] - P[1])[1:]
        L1, L2, D = np.hypot(*d1), np.hypot(*d2), math.hypot(y, z)
        s.tire = max(getattr(s, "tire", 0), 0 if getattr(s, "tombe", False) else D - (L1 + L2))
        D = min(max(D, abs(L1 - L2) + .01), (L1 + L2) * .9995)
        phi, al = math.atan2(z, y), math.acos((L1 * L1 + D * D - L2 * L2) / (2 * L1 * D))
        b1 = phi + J["genou"] * al
        k = np.array([math.cos(b1), math.sin(b1)]) * L1
        b2 = math.atan2(math.sin(phi) * D - k[1], math.cos(phi) * D - k[0])
        th1, th12 = b1 - math.atan2(d1[1], d1[0]), b2 - math.atan2(d2[1], d2[0])
        Rz = tourner([0, 0, math.degrees(gam)])
        zero = (np.zeros(3), 1.)
        v[C[0]] = (s._poser(C[0], Rz @ tourner([math.degrees(th1), 0, 0])), *zero)
        v[C[1]] = (s._poser(C[1], tourner([math.degrees(th12 - th1), 0, 0])), *zero)
        cumul = par[:3, :3] @ Rz @ tourner([math.degrees(th12), 0, 0])
        if len(C) == 4:
            Rj = tourner([math.degrees(a), 0, 0])
            v[C[2]] = (s._poser(C[2], cumul.T @ Rj), *zero)
            cumul = Rj
        v[C[-1]] = (s._poser(C[-1], cumul.T @ tourner([bascule, 0, 0])), *zero)

    def _valeurs(s, pose):
        """pose : {groupe: (x, y, z), "groupe@": décalage, "groupe*": échelle, "pied_nom": décalage}, complétée par la garde"""
        q, v = {**s.garde, **pose}, {}
        for n in s.ordre:
            if n in q or n + "@" in q or n + "*" in q:
                v[n] = (np.array(q.get(n, (0, 0, 0)), float), np.array(q.get(n + "@", (0, 0, 0)), float) * [-1, 1, 1], float(q.get(n + "*", 1)))
        if s.baisse:
            r, p, e = v.get("body", (np.zeros(3), np.zeros(3), 1.))
            v["body"] = (r, p + [0, -s.baisse, 0], e)
        for J in s.jambes:
            if q.get("pied_" + J["nom"], 0) is not None:
                s._jambe(v, J, q.get("pied_" + J["nom"], (0, 0, 0, 0)))
        return v

    def _preparer(s):
        """Plie les jambes au repos, pour que le modèle soit juste dès le mode Édition de Blockbench."""
        if getattr(s, "pret", False):
            return
        s.pret = True
        if s.jambes:
            garde, baisse = s.garde, s.baisse
            s.groupes["body"]["rot"] = np.zeros(3)
            s.garde = {}
            v = s._valeurs({})
            s.garde = garde
            for J in s.jambes:
                for n in J["chaine"]:
                    s.groupes[n]["rot"] = v[n][0] * SIGNES
            for n in s.ordre:                                                   # et pose le modèle au sol
                if n != "root":
                    s.groupes[n]["pivot"][1] -= baisse
                    for c in s.groupes[n]["cubes"]:
                        for k in "fto":
                            c[k][1] -= baisse
            for S in s.souples:
                S["bout"][1] -= baisse
            s.baisse = 0

    # ------------------------------------------------------------------ animations
    def animation(s, nom, duree, f, boucle=False, tenir=False):
        """f(t) renvoie une pose. Tout le reste (jambes, parties souples, simplification) est calculé."""
        s._preparer()
        N = int(round(duree * FPS))
        temps = [i / FPS for i in range(N + 1)]
        s.tombe = nom == "death"
        V = [s._valeurs(f(t % duree if boucle else t)) for t in temps]
        if nom != "death" and nom != "spawn":
            for g in ["neck"] if s.genre == "quadrupede" else ([s.arme] if s.arme else []) + ["arm_right", "arm_left"]:
                for v in V:
                    s._au_dessus_du_sol(v, g)
        if s.souples:
            s._trainer(V, boucle)
        for n, sens in s.pousse.items():                                        # pans poussés par les cuisses
            for v in V:
                c = [v[J["chaine"][0]][0][0] + s.groupes[J["chaine"][0]]["rot"][0] * -1 for J in s.jambes if J["chaine"][0] in v]
                r, p, e = v.get(n, (np.zeros(3), np.zeros(3), 1.))
                r = r.copy()
                r[0] = min(r[0], min(c) * .75) if sens < 0 else max(r[0], max(c) * .75)
                v[n] = (r, p, e)
        if boucle:
            V[-1] = V[0]
        s.anims[nom] = dict(duree=duree, boucle="loop" if boucle else "hold" if tenir else "once", temps=temps, V=V)

    def _au_dessus_du_sol(s, v, g):
        """Relève une tête ou une arme juste assez pour qu'elle ne traverse pas le sol."""
        fils = [n for n in s.ordre if n == g or n in s._descendants(g)]

        def bas(x):
            r, p, e = v.get(g, (np.zeros(3), np.zeros(3), 1.))
            W = s._monde({**v, g: (r - [x, 0, 0], p, e)})
            return min((W[n] @ np.array([*np.where(np.array(k) == 1, c["t"], c["f"]), 1]))[1] for n in fils for c in s.groupes[n]["cubes"] for k in np.ndindex(2, 2, 2))
        if bas(0) >= .3:
            return
        a, b = 0, 70
        for _ in range(9):
            m = (a + b) / 2
            a, b = (a, m) if bas(m) >= .3 else (m, b)
        r, p, e = v.get(g, (np.zeros(3), np.zeros(3), 1.))
        v[g] = (r - [b, 0, 0], p, e)

    def _descendants(s, g):
        out = []
        for n in s.ordre:
            if s.groupes[n]["parent"] == g or s.groupes[n]["parent"] in out:
                out.append(n)
        return out

    def _trainer(s, V, boucle):
        """Ressort amorti par partie souple, simulé en coordonnées du monde."""
        N, pas = len(V) - 1, 4
        etat, h = {}, 1 / FPS / pas
        tours = (N * 3 if boucle else FPS) + N + 1                              # d'abord un temps de mise en route
        for i in range(tours):
            j = (i % N) if boucle else max(0, i - FPS)
            v = V[j if not (boucle and i == tours - 1) else N]
            for S in s.souples:
                n = S["nom"]
                b = s.groupes[n]
                v.pop(n, None)
                W = s._monde(v)
                par = W[b["parent"]]
                piv = (par @ np.array([*b["pivot"], 1]))[:3]
                d0 = tourner(b["rot"]) @ (S["bout"] - b["pivot"])
                L, vise = np.linalg.norm(d0), piv + par[:3, :3] @ d0
                x, vit = etat.get(n, (vise.copy(), np.zeros(3)))
                for _ in range(pas):
                    vit = vit + (S["k"] * (vise - x) - S["c"] * vit + np.array([0, -S["g"], 0])) * h
                    x = x + vit * h
                u = x - piv
                x = piv + u / max(np.linalg.norm(u), 1e-6) * L
                etat[n] = (x, vit)
                a, c = d0 / L, par[:3, :3].T @ (x - piv) / L
                axe, co = np.cross(a, c), float(np.clip(a @ c, -1, 1))
                K = np.array([[0, -axe[2], axe[1]], [axe[2], 0, -axe[0]], [-axe[1], axe[0], 0]])
                r = s._poser(n, (np.eye(3) + K + K @ K / (1 + co + 1e-9)) @ tourner(b["rot"]))
                r = np.array([np.clip(r[0], *S["bornes"]), np.clip(r[1], -40, 40), np.clip(r[2], -40, 40)])
                v[n] = (r, np.zeros(3), 1.)

    def par_cles(s, nom, duree, cles, boucle=False, tenir=False):
        """cles = [(seconde, pose, courbe d'arrivée)]. Un groupe absent d'une pose garde sa valeur de garde."""
        cles = [(t, p, c[0] if c else doux) for t, p, *c in cles]

        def f(t):
            i = max(k for k in range(len(cles)) if cles[k][0] <= t + 1e-9)
            if i == len(cles) - 1:
                return cles[i][1]
            (t0, a, _), (t1, b, c) = cles[i], cles[i + 1]
            u, q = c((t - t0) / (t1 - t0)), {}
            for k in set(a) | set(b):
                z = s.garde.get(k, 1 if k.endswith("*") else (0, 0, 0, 0) if k.startswith("pied_") else (0, 0, 0))
                va, vb = a.get(k, z), b.get(k, z)
                if k.endswith("*"):
                    q[k] = va * (1 - u) + vb * u
                else:
                    n = max(len(va), len(vb))
                    q[k] = tuple((va[j] if j < len(va) else 0) * (1 - u) + (vb[j] if j < len(vb) else 0) * u for j in range(n))
            return q
        s.animation(nom, duree, f, boucle, tenir)

    def _pas(s, ph, long, haut, appui=.6, talon=18):
        """Trajet d'un pied : posé, il recule avec le sol ; levé, il revient en arc."""
        ph %= 1
        if ph < appui:
            return 0, 0, -long + 2 * long * ph / appui, -talon * .35 * max(0, 1 - ph / .08) + talon * max(0, (ph - appui * .75) / (appui * .25)) ** 2
        u = (ph - appui) / (1 - appui)
        return 0, haut * math.sin(math.pi * u) ** .8, long - 2 * long * doux(u), talon * (1 - u) ** 1.5 * (1 if u < .5 else .6) - talon * .35 * u ** 3

    def animer_bipede(s, lourdeur=.5, penche=6, pas=4.5, course=True, voute=0):
        """idle, walk, run et death. lourdeur : 0 vif et léger, 1 lent et massif. penche : dos en marche."""
        L, g, G = lourdeur, s.taille, s.garde
        plus = lambda n, x=0, y=0, z=0: tuple(np.array(G.get(n, (0, 0, 0))) + (x, y, z))
        d = round(2.6 + 1.4 * L, 1)
        s.animation("idle", d, lambda t: {"body@": (.25 * sin(t / d), -.35 * g * (1 + cos(2 * t / d)) / 2, 0), "torso": plus("torso", 1.6 * sin(2 * t / d + .1), 1.5 * sin(t / d)), "head": plus("head", -1.2 * sin(2 * t / d), 7 * sin(t / d + .15)),
                                          "arm_right": plus("arm_right", 1.8 * sin(2 * t / d + .3), 0, 1.2 * sin(2 * t / d)), "arm_left": plus("arm_left", 1.8 * sin(2 * t / d + .35), 0, -1.2 * sin(2 * t / d)),
                                          "forearm_right": plus("forearm_right", 2 * sin(2 * t / d + .2)), "forearm_left": plus("forearm_left", 2 * sin(2 * t / d + .25))}, boucle=True)

        def allure(D, long, haut, inclinaison, bras, rebond, appui):
            vol = appui < .5                                                    # en course, le corps est au plus haut entre deux appuis
            def f(t):
                p = t / D                                                       # p = 0 : pied droit sous le corps
                q = {"body@": (.45 * g * cos(p), -rebond * g * (1 + (1 if vol else -1) * cos(2 * p - .08)) / 2, 0), "body": (0, 5 * sin(p) * (1 - .4 * L), 1.6 * cos(p)),
                     "torso": plus("torso", inclinaison, -10 * sin(p) * (1 - .3 * L), -1.6 * cos(p)), "head": plus("head", -inclinaison * .75 + 1.4 * cos(2 * p - .2), 5 * sin(p) * (1 - .4 * L)),
                     "pied_right": s._pas(p + .5 * appui, long, haut, appui), "pied_left": s._pas(p + .5 + .5 * appui, long, haut, appui)}
                for c, suf in COTES:
                    q["arm" + suf] = plus("arm" + suf, -bras * c * sin(p))
                    q["forearm" + suf] = plus("forearm" + suf, -bras * .4 * (1 + c * sin(p - .1)))
                return q
            return f
        D = round((.95 + .45 * L) / .05) * .05
        s.animation("walk", D, allure(D, pas * g, 2.6 * g, penche, 24 - 10 * L, 1.1, .6), boucle=True)
        if course:
            D = round((.55 + .2 * L) / .05) * .05
            s.animation("run", D, allure(D, pas * 1.55 * g, 4.6 * g, penche * 2.4, 42 - 14 * L, 1.7, .46), boucle=True)
        e = 1 + .35 * L                                                         # mort : recule, genoux, s'effondre
        bas = s.groupes["body"]["pivot"][1]
        ep = max([-c["f"][2] for n in ("body", "torso") for c in s.groupes[n]["cubes"] if abs(c["f"][0] + c["t"][0]) < 2] + [3 * g]) + .3     # épaisseur devant : il repose dessus
        A = {s.arme: (74, 0, 0)} if s.arme else {}
        s.par_cles("death", round(1.7 * e, 1), [
            (0, {}), (.18 * e, {"body@": (0, -.3, 1.8 * g), "torso": plus("torso", -18, -10), "head": plus("head", -20, 12), "arm_right": plus("arm_right", -14, 0, 24), "arm_left": plus("arm_left", -24, 0, -30)}, arret),
            (.62 * e, {"body@": (0, -bas * .46, .6 * g), "torso": plus("torso", 14, 4), "head": plus("head", 22, -4), "arm_right": plus("arm_right", 6, 0, 8), "arm_left": plus("arm_left", 4, 0, -8), "pied_right": (0, 0, 5.4 * g, 70), "pied_left": (0, 0, 4.6 * g, 70)}, elan),
            (.86 * e, {"body@": (0, -bas * .44, .4 * g), "torso": plus("torso", 20, 6), "head": plus("head", 26, -8), "arm_right": plus("arm_right", 2, 0, 10), "arm_left": plus("arm_left", 0, 0, -10), "pied_right": (0, 0, 5.4 * g, 70), "pied_left": (0, 0, 4.6 * g, 70)}),
            (1.2 * e, {"body": (74, 0, 5), "body@": (0, -bas + ep, -3 * g), "torso": (12, 4, 0), "head": (-8, 34, 0), "arm_right": (-172, 0, 24), "arm_left": (-168, 0, -52), "forearm_right": (-4, 0, 0), "forearm_left": (-8, 0, 0), **A,
                      "pied_right": (.6, 0, 7 * g, 80), "pied_left": (-.6, 0, 6.4 * g, 80)}, elan),
            (1.32 * e, {"body": (71, 0, 5), "body@": (0, -bas + ep + .5, -3 * g), "torso": (10, 4, 0), "head": (-14, 32, 0), "arm_right": (-168, 0, 24), "arm_left": (-164, 0, -52), "forearm_right": (-4, 0, 0), "forearm_left": (-8, 0, 0), **A,
                       "pied_right": (.6, 0, 7 * g, 80), "pied_left": (-.6, 0, 6.4 * g, 80)}, arret),
            (1.45 * e, {"body": (74, 0, 5), "body@": (0, -bas + ep, -3 * g), "torso": (12, 4, 0), "head": (-8, 36, 0), "arm_right": (-172, 0, 24), "arm_left": (-168, 0, -52), "forearm_right": (-4, 0, 0), "forearm_left": (-8, 0, 0), **A,
                       "pied_right": (.6, 0, 7 * g, 80), "pied_left": (-.6, 0, 6.4 * g, 80)})], tenir=True)

    # ---- attaques de bipède ; chacune note le tick de l'impact dans M.impacts
    def _attaque(s, nom, duree, cles, impact):
        s.par_cles(nom, duree, [(t * duree, p, *c) for t, p, *c in cles])
        s.impacts[nom] = [round(i * duree * 20) for i in (impact if isinstance(impact, (list, tuple)) else [impact])]

    def _g(s, n, x=0, y=0, z=0):
        return tuple(np.array(s.garde.get(n, (0, 0, 0)), float) + (x, y, z))

    def frappe_haute(s, nom="attack", duree=1.1, main=None):
        """Lève l'arme au-dessus de la tête et l'abat devant."""
        main = main or s.main
        c, a, b, g = (1, "_right", "_left", s.taille) if main == "right" else (-1, "_left", "_right", s.taille)
        A = lambda x: {s.arme: (x, 0, 0)} if s.arme else {}
        s._attaque(nom, duree, [
            (0, {}), (.26, {"body@": (0, -.2, 1.4 * g), "body": (0, 13 * c, 0), "torso": s._g("torso", -14, 20 * c), "head": s._g("head", 8, -30 * c), "arm" + a: (-156, 0, -8 * c), "forearm" + a: (-52, 0, 0), "arm" + b: (-52, 0, -20 * c), "forearm" + b: (-36, 0, 0), "pied_" + b[1:]: (0, 0, -1, 0), **A(-6)}, arret),
            (.36, {"body@": (0, -.1, 1.7 * g), "body": (0, 14 * c, 0), "torso": s._g("torso", -17, 22 * c), "head": s._g("head", 9, -32 * c), "arm" + a: (-164, 0, -8 * c), "forearm" + a: (-60, 0, 0), "arm" + b: (-56, 0, -22 * c), "forearm" + b: (-36, 0, 0), "pied_" + b[1:]: (0, 1.2 * g, -3 * g, -10), **A(-12)}),
            (.47, {"body@": (0, -2.2 * g, -3 * g), "body": (0, -10 * c, 0), "torso": s._g("torso", 20, -22 * c), "head": s._g("head", -12, 24 * c), "arm" + a: (-72, 0, -6 * c), "forearm" + a: (-8, 0, 0), "arm" + b: (24, 0, -26 * c), "forearm" + b: (-30, 0, 0), "pied_" + b[1:]: (0, 0, -5 * g, 0), "pied_" + a[1:]: (0, 0, 1 * g, 14), **A(62)}, elan),
            (.56, {"body@": (0, -2.6 * g, -3.2 * g), "body": (0, -12 * c, 0), "torso": s._g("torso", 25, -26 * c), "head": s._g("head", -14, 28 * c), "arm" + a: (-62, 0, -10 * c), "forearm" + a: (-6, 0, 0), "arm" + b: (30, 0, -28 * c), "forearm" + b: (-30, 0, 0), "pied_" + b[1:]: (0, 0, -5 * g, 0), "pied_" + a[1:]: (0, 0, 1 * g, 16), **A(58)}, arret),
            (.72, {"body@": (0, -1.8 * g, -2.4 * g), "body": (0, -8 * c, 0), "torso": s._g("torso", 18, -18 * c), "head": s._g("head", -10, 18 * c), "arm" + a: (-44, 0, 0), "forearm" + a: (-20, 0, 0), "arm" + b: (14, 0, -18 * c), "pied_" + b[1:]: (0, 0, -5 * g, 0), "pied_" + a[1:]: (0, 0, .5 * g, 8), **A(46)}),
            (.88, {"body@": (0, -.6 * g, -.8 * g), "torso": s._g("torso", 6, -5 * c), "pied_" + b[1:]: (0, 1 * g, -2 * g, 0), **A(26)}), (1, {})], .46)

    def frappe_large(s, nom="swing", duree=1.2, main=None):
        """Grand coup de côté, à hauteur de poitrine."""
        main = main or s.main
        c, a, b, g = (1, "_right", "_left", s.taille) if main == "right" else (-1, "_left", "_right", s.taille)
        s._attaque(nom, duree, [
            (0, {}), (.32, {"body@": (.8 * c, -.8 * g, .8 * g), "body": (0, 26 * c, 0), "torso": s._g("torso", 4, 44 * c), "head": s._g("head", 0, -58 * c), "arm" + a: (-58, 40 * c, 58 * c), "forearm" + a: (-30, 0, 0), "arm" + b: (-40, 0, 10 * c), "forearm" + b: (-50, 0, 0), "pied_" + a[1:]: (.6 * c, 0, 1.6 * g, 0)}, arret),
            (.40, {"body@": (1 * c, -.9 * g, .9 * g), "body": (0, 28 * c, 0), "torso": s._g("torso", 4, 47 * c), "head": s._g("head", 0, -60 * c), "arm" + a: (-60, 42 * c, 62 * c), "forearm" + a: (-34, 0, 0), "arm" + b: (-42, 0, 12 * c), "forearm" + b: (-52, 0, 0), "pied_" + a[1:]: (.6 * c, 0, 1.6 * g, 0)}),
            (.55, {"body@": (-.8 * c, -1.7 * g, -1.8 * g), "body": (0, -22 * c, 0), "torso": s._g("torso", 12, -46 * c), "head": s._g("head", -4, 56 * c), "arm" + a: (-76, -30 * c, 20 * c), "forearm" + a: (-6, 0, 0), "arm" + b: (22, 0, -34 * c), "forearm" + b: (-26, 0, 0), "pied_" + a[1:]: (0, 0, -3.4 * g, 0), "pied_" + b[1:]: (0, 0, 1.4 * g, 8)}, elan),
            (.66, {"body@": (-1 * c, -1.6 * g, -1.8 * g), "body": (0, -27 * c, 0), "torso": s._g("torso", 12, -56 * c), "head": s._g("head", -4, 64 * c), "arm" + a: (-70, -52 * c, 6 * c), "forearm" + a: (-20, 0, 0), "arm" + b: (26, 0, -36 * c), "forearm" + b: (-26, 0, 0), "pied_" + a[1:]: (0, 0, -3.4 * g, 0), "pied_" + b[1:]: (0, 0, 1.4 * g, 10)}, arret),
            (.85, {"body@": (0, -.8 * g, -.6 * g), "body": (0, -8 * c, 0), "torso": s._g("torso", 6, -18 * c), "head": s._g("head", 0, 18 * c), "arm" + a: (-34, 0, 4 * c), "forearm" + a: (-34, 0, 0), "pied_" + a[1:]: (0, .8 * g, -1.4 * g, 0)}), (1, {})], .5)

    def ecrasement(s, nom="slam", duree=1.6):
        """Les deux mains en l'air, puis au sol : gros coup lent, facile à voir venir."""
        g = s.taille
        lever = lambda x, f, w=0: {"arm_right": (x, 0, -14), "arm_left": (x, 0, 14), "forearm_right": (f, 0, 0), "forearm_left": (f, 0, 0), **({s.arme: (w, 0, 0)} if s.arme else {})}
        s._attaque(nom, duree, [
            (0, {}), (.16, {"body@": (0, -2 * g, .6 * g), "torso": s._g("torso", 18), "head": s._g("head", -8), **lever(-10, -46, 30)}),
            (.42, {"body@": (0, .9 * g, 1.6 * g), "torso": s._g("torso", -24), "head": s._g("head", 6), **lever(-172, -34, -10), "pied_right": (0, 0, 0, 12), "pied_left": (0, 0, 0, 12)}, arret),
            (.5, {"body@": (0, 1 * g, 1.8 * g), "torso": s._g("torso", -27), "head": s._g("head", 8), **lever(-176, -40, -14), "pied_right": (0, 0, 0, 14), "pied_left": (0, 0, 0, 14)}),
            (.6, {"body@": (0, -4.6 * g, -2.4 * g), "torso": s._g("torso", 50), "head": s._g("head", -34), **lever(-94, -6, 52), "pied_right": (.4, 0, -1.5 * g, 0), "pied_left": (-.4, 0, 1 * g, 10)}, elan),
            (.76, {"body@": (0, -4.9 * g, -2.4 * g), "torso": s._g("torso", 53), "head": s._g("head", -36), **lever(-90, -10, 52), "pied_right": (.4, 0, -1.5 * g, 0), "pied_left": (-.4, 0, 1 * g, 10)}, arret),
            (1, {})], .58)

    def incantation(s, nom="cast", duree=1.6, main="left"):
        """Rassemble l'énergie, puis tend la main : pour lancer un pouvoir."""
        c, a, b, g = (1, "_right", "_left", s.taille) if main == "right" else (-1, "_left", "_right", s.taille)
        s._attaque(nom, duree, [
            (0, {}), (.3, {"body@": (0, -.8 * g, .8 * g), "torso": s._g("torso", 10, 16 * c), "head": s._g("head", 6, -12 * c), "arm" + a: (-46, 0, -16 * c), "forearm" + a: (-96, 0, 0), "arm" + b: (-50, 0, 20 * c), "forearm" + b: (-88, 0, 0)}),
            (.5, {"body@": (0, .2 * g, 1.2 * g), "torso": s._g("torso", -16, 22 * c), "head": s._g("head", -10, -18 * c), "arm" + a: (-128, 0, 12 * c), "forearm" + a: (-58, 0, 0), "arm" + b: (-70, 0, -8 * c), "forearm" + b: (-60, 0, 0)}, arret),
            (.6, {"body@": (0, -1.4 * g, -2 * g), "torso": s._g("torso", 20, -26 * c), "head": s._g("head", -14, 22 * c), "arm" + a: (-94, 0, -4 * c), "forearm" + a: (-2, 0, 0), "arm" + b: (26, 0, -20 * c), "forearm" + b: (-20, 0, 0), "pied_" + b[1:]: (0, 0, -3 * g, 0)}, elan),
            (.78, {"body@": (0, -1.3 * g, -1.8 * g), "torso": s._g("torso", 17, -23 * c), "head": s._g("head", -12, 20 * c), "arm" + a: (-90, 0, -4 * c), "forearm" + a: (-6, 0, 0), "arm" + b: (20, 0, -18 * c), "forearm" + b: (-20, 0, 0), "pied_" + b[1:]: (0, 0, -3 * g, 0)}),
            (1, {})], .6)

    def apparition(s, nom="spawn", duree=1.4):
        """Sort de terre. À déclarer comme attaque dans monstres.json."""
        h = s.groupes["body"]["pivot"][1] * 2.4
        vide = {"pied_" + J["nom"]: (0, -h, 0, 0) for J in s.jambes}
        s._attaque(nom, duree, [(0, {"root@": (0, -h, 0)} if not s.jambes else {"body@": (0, -h, 0), **vide}), (.55, {"body@": (0, 1.2, 0), **{k: (0, 0, 0, 0) for k in vide}}, arret), (.72, {"body@": (0, -1.6 * s.taille, 0)}), (1, {})], .55)

    # ---- quadrupède
    def animer_quadrupede(s, lourdeur=.5, pas=4.6, course=True):
        L, g = lourdeur, s.taille
        d = round(2.8 + 1.2 * L, 1)
        P = lambda **k: k
        s.animation("idle", d, lambda t: {"body@": (.2 * sin(t / d), -.25 * g * (1 + sin(2 * t / d)) / 2, 0), "chest": s._g("chest", .7 * sin(2 * t / d)), "neck": s._g("neck", 1.6 * sin(2 * t / d + .1), 3 * sin(t / d)), "head": s._g("head", -1.4 * sin(2 * t / d + .2), 6 * sin(t / d + .1), 2 * sin(t / d + .3))}, boucle=True)
        noms, ordre = ("arriere_right", "avant_right", "arriere_left", "avant_left"), (0, .22, .5, .72)

        def marche(t, D):
            p = t / D
            q = {"body@": (.3 * g * sin(p), -.55 * g * (1 + cos(2 * p)) / 2, 0), "chest": s._g("chest", 1.2 * cos(2 * p + .25), 4 * sin(p + .2), 1.5 * sin(p)), "hips": s._g("hips", -1.2 * cos(2 * p), -4 * sin(p), -1.5 * sin(p + .1)),
                 "neck": s._g("neck", 6 + 2.4 * cos(2 * p + .1), -2.5 * sin(p + .2)), "head": s._g("head", -5 - 2 * cos(2 * p + .22), -1.5 * sin(p + .2))}
            for n, o in zip(noms, ordre):
                q["pied_" + n] = s._pas(p + o, pas * g, 2.4 * g, .62, 24)
            return q
        D = round((.9 + .4 * L) / .05) * .05
        s.animation("walk", D, lambda t: marche(t, D), boucle=True)
        if course:
            R = round((.5 + .16 * L) / .05) * .05

            def galop(t):                                                       # rassemblé, détente, suspension
                p = t / R
                q = {"body@": (0, 1.5 * g * sin(p + .3) - .8 * g, .6 * g * cos(p)), "body": (4.5 * cos(p + .42) * -1, 0, 0), "chest": s._g("chest", 8 * sin(p + .32)), "hips": s._g("hips", -11 * sin(p + .32)), "neck": s._g("neck", 12 - 5 * sin(p + .2)), "head": s._g("head", -10 + 3 * sin(p + .1))}
                for n, o in zip(noms, (.02, .52, .12, .62)):
                    q["pied_" + n] = s._pas(p + o, pas * 1.75 * g, 4.4 * g, .4, 40)
                return q
            s.animation("run", R, galop, boucle=True)
        e, h = 1 + .3 * L, s.groupes["body"]["pivot"][1] - s.baisse              # mort : vacille puis tombe sur le flanc
        demi = max([abs(c["f"][0]) for n in ("body", "chest", "hips") for c in s.groupes[n]["cubes"]] + [4 * g])
        libre = {"pied_" + J["nom"]: None for J in s.jambes}

        def mort(t):
            u = t / e
            if u < .55:
                a = arret(min(1, u / .18)) if u < .3 else 1 - .3 * doux((u - .3) / .25)
                return {"body@": (1.2 * a, -2.4 * g * doux(min(1, u / .5)), 1.4 * a), "body": (0, 0, -7 * a), "chest": s._g("chest", 9 * a), "neck": s._g("neck", 20 * doux(min(1, u / .5)), 14 * a), "head": s._g("head", -16 * a, 10 * a)}
            v = min(1, (u - .55) / .4)
            k, r = elan(v), 3.5 * math.sin(math.pi * min(1, max(0, u - .95) / .2))   # r : petit rebond au sol
            return {"body@": (0, -2.4 * g - (h - 2.4 * g - demi) * k + r * .16, 0), "body": (0, 0, -4.9 - (85.1 - r) * k), "chest": s._g("chest", 6), "neck": s._g("neck", 20 - 6 * k, 10 * (1 - k)), "head": s._g("head", -16 * (1 - k) + 6 * k),
                    **{n: (0, 0, 0, 0) if v <= 0 else None for n in libre}, "_v": v}
        s._mort_quadrupede(e, mort)

    def _mort_quadrupede(s, e, f):
        """Les pattes quittent le sol pendant la chute : on fige leur pose juste avant et on les laisse partir."""
        s._preparer()
        avant = s._valeurs({k: w for k, w in f(.55 * e - 1e-3).items() if k != "_v"})
        vieux = s._valeurs

        def valeurs(pose):
            v = pose.pop("_v", 0)
            q = vieux(pose)
            if v > 0:
                for i, J in enumerate(s.jambes):
                    for j, n in enumerate(J["chaine"]):
                        r = avant[n][0].copy()
                        r[0] += (6 if i % 2 else -8) * v * (1 if j == 0 else -.6)
                        q[n] = (r, np.zeros(3), 1.)
            return q
        s._valeurs = valeurs
        s.animation("death", round(1.5 * e, 1), f, tenir=True)
        s._valeurs = vieux

    def morsure(s, nom="bite", duree=.9, machoire="jaw"):
        """Se tasse, puis détend le cou. machoire : groupe à ouvrir, s'il existe."""
        g, m = s.taille, machoire if machoire in s.groupes else None
        J = lambda x: {m: (x, 0, 0)} if m else {}
        s._attaque(nom, duree, [
            (0, {}), (.26, {"body@": (0, -1.8 * g, 2.4 * g), "chest": s._g("chest", 5), "neck": s._g("neck", -16), "head": s._g("head", 14, 0, 6), **J(16)}, arret), (.34, {"body@": (0, -1.9 * g, 2.6 * g), "chest": s._g("chest", 6), "neck": s._g("neck", -18), "head": s._g("head", 12, 0, 8), **J(34)}),
            (.45, {"body@": (0, -1.7 * g, -3.6 * g), "chest": s._g("chest", 6), "neck": s._g("neck", 16), "head": s._g("head", -14, 8), "pied_avant_right": (0, 0, -3 * g, 0), **J(38)}, elan), (.5, {"body@": (0, -1.8 * g, -3.8 * g), "chest": s._g("chest", 7), "neck": s._g("neck", 20), "head": s._g("head", -10, 10), "pied_avant_right": (0, 0, -3 * g, 0), **J(-4)}, droit),
            (.62, {"body@": (0, -1.7 * g, -3.4 * g), "chest": s._g("chest", 6), "neck": s._g("neck", 16), "head": s._g("head", -8, -14, -8), "pied_avant_right": (0, 0, -3 * g, 0), **J(-2)}), (.72, {"body@": (0, -1.4 * g, -2.8 * g), "neck": s._g("neck", 12), "head": s._g("head", -8, 10, 6), "pied_avant_right": (0, 0, -3 * g, 0), **J(-2)}),
            (.88, {"body@": (0, -.5 * g, -.8 * g), "pied_avant_right": (0, 1 * g, -1.2 * g, 0)}), (1, {})], .46)

    def coup_de_tete(s, nom="gore", duree=1.1):
        """Baisse la tête, charge et relève : pour des cornes ou des défenses."""
        g = s.taille
        s._attaque(nom, duree, [
            (0, {}), (.3, {"body@": (0, -2.6 * g, 3 * g), "body": (7, 0, 0), "neck": s._g("neck", 30), "head": s._g("head", 18)}, arret), (.38, {"body@": (0, -2.8 * g, 3.2 * g), "body": (8, 0, 0), "neck": s._g("neck", 32), "head": s._g("head", 20)}),
            (.5, {"body@": (0, -1.8 * g, -4.4 * g), "body": (4, 0, 0), "neck": s._g("neck", 22), "head": s._g("head", 4), "pied_avant_right": (0, 0, -3.6 * g, 0), "pied_avant_left": (0, 0, -2 * g, 0)}, elan),
            (.6, {"body@": (0, .2 * g, -4.6 * g), "body": (-9, 0, 0), "neck": s._g("neck", -26), "head": s._g("head", -26, 0, 10), "pied_avant_right": (0, 0, -3.6 * g, 0), "pied_avant_left": (0, 0, -2 * g, 0)}, arret),
            (.8, {"body@": (0, -.8 * g, -2.4 * g), "neck": s._g("neck", 4), "head": s._g("head", -4), "pied_avant_right": (0, .8 * g, -1.8 * g, 0), "pied_avant_left": (0, 0, -1 * g, 0)}), (1, {})], .52)

    def bond(s, machoire="jaw"):
        """pounce_prepare, pounce_air et pounce_land : le saut du moteur Portalrush."""
        g, m = s.taille, machoire if machoire in s.groupes else None
        J = lambda x: {m: (x, 0, 0)} if m else {}
        noms = ("avant_right", "avant_left", "arriere_right", "arriere_left")
        P = lambda av, ar: {"pied_" + n: (av if n.startswith("avant") else ar) for n in noms}
        tasse = {"body@": (0, -5 * g, 3 * g), "body": (3, 0, 0), "neck": s._g("neck", -8), "head": s._g("head", 6), **P((0, 0, -2 * g, 0), (0, 0, .8 * g, 0))}
        depart = {"body@": (0, 2 * g, -2 * g), "body": (-20, 0, 0), "chest": s._g("chest", -6), "neck": s._g("neck", 6), "head": s._g("head", 6), **P((0, 8 * g, -4 * g, 30), (0, 2.6 * g, 3 * g, 40)), **J(12)}
        fin = {"body@": (0, -1.6 * g, -1 * g), "body": (9, 0, 0), "neck": s._g("neck", 10), "head": s._g("head", -12), **P((0, .4 * g, -7 * g, -10), (0, 5.4 * g, -3 * g, 20)), **J(32)}
        s.par_cles("pounce_prepare", .5, [(0, {}), (.3, tasse, arret), (.4, tasse), (.5, depart, elan)])
        s.par_cles("pounce_air", .45, [(0, depart), (.18, {"body@": (0, 1.2 * g, -1.4 * g), "body": (-8, 0, 0), "neck": s._g("neck", 2), "head": s._g("head", -4), **P((0, 9 * g, -9 * g, 10), (0, 6 * g, 4.6 * g, 60)), **J(26)}), (.45, fin)], tenir=True)
        s.par_cles("pounce_land", 1.1, [(0, fin), (.14, {"body@": (0, -4.6 * g, -2 * g), "body": (6, 0, 0), "neck": s._g("neck", 26), "head": s._g("head", -10), **P((0, 0, -7 * g, 0), (0, 0, -4 * g, 0)), **J(-3)}, arret),
                                        (.4, {"body@": (0, -4.4 * g, -2 * g), "body": (5, 0, 0), "neck": s._g("neck", 22, 10), "head": s._g("head", -10, 12, 8), **P((0, 0, -7 * g, 0), (0, 0, -4 * g, 0)), **J(-3)}), (.62, {"body@": (0, -4 * g, -2 * g), "body": (4, 0, 0), "neck": s._g("neck", 18, -8), "head": s._g("head", -10, -12, -8), **P((0, 0, -7 * g, 0), (0, 0, -4 * g, 0))}),
                                        (.86, {"body@": (0, -1.6 * g, -1 * g), "pied_avant_right": (0, 1.4 * g, -3 * g, 0), "pied_avant_left": (0, 0, -5 * g, 0), "pied_arriere_right": (0, 0, -3 * g, 0), "pied_arriere_left": (0, 1.2 * g, -1.6 * g, 0)}), (1.1, {})])

    # ---- flottant
    def animer_flottant(s, lourdeur=.4, penche=16):
        g, d = s.taille, round(2.8 + 1.4 * lourdeur, 1)
        s.animation("idle", d, lambda t: {"body@": (.5 * sin(t / d), 1.3 * g * sin(2 * t / d), 0), "body": (2 * sin(2 * t / d + .2), 0, 2 * sin(t / d)), "head": s._g("head", -2 * sin(2 * t / d + .3), 7 * sin(t / d)), "arm_right": s._g("arm_right", 5 * sin(2 * t / d + .35), 0, 3 * sin(t / d)), "arm_left": s._g("arm_left", 5 * sin(2 * t / d + .45), 0, 3 * sin(t / d))}, boucle=True)
        D = 1.4
        s.animation("walk", D, lambda t: {"body@": (.6 * sin(t / D), .8 * g * sin(2 * t / D), 0), "body": (penche, 0, 2.5 * sin(t / D)), "head": s._g("head", -penche * .8, 3 * sin(t / D)), "arm_right": s._g("arm_right", 22 + 5 * sin(t / D)), "arm_left": s._g("arm_left", 22 - 5 * sin(t / D))}, boucle=True)
        s.par_cles("death", 1.8, [(0, {}), (.25, {"body@": (0, 1.5, 2), "body": (-18, 0, 6), "head": s._g("head", -24), "arm_right": (-30, 0, 60), "arm_left": (-30, 0, -60)}, arret), (1.2, {"body@": (0, -6 * g, 0), "body": (24, 40, 0), "head": s._g("head", 30), "arm_right": (10, 0, 10), "arm_left": (10, 0, -10), "root*": .8}, elan),
                                  (1.8, {"body@": (0, -14 * g, 0), "body": (40, 120, 0), "head": s._g("head", 40), "arm_right": (10, 0, 10), "arm_left": (10, 0, -10), "root*": .05}, elan)], tenir=True)

    # ------------------------------------------------------------------ texture
    def _face(s, c, face, w, h):
        """Peint une face : tons par paquets, selon le grain, plus claire en haut et plus sombre dessous."""
        r, (tons, grain) = s.r, s.matieres[c["mat"]]
        P, n = np.array(tons, float), len(tons)
        lisse = lambda a, b: np.kron(r.random((h // b + 2, w // a + 2)), np.ones((b, a)))[r.integers(b):, r.integers(a):][:h, :w]
        yy, xx = np.mgrid[0:h, 0:w]
        if grain == "poil":
            q = .55 * lisse(1, 3) + .45 * r.random((h, w))
        elif grain == "ecorce":
            q = .75 * np.repeat(r.random(w)[None], h, 0) + .25 * lisse(1, 2)
        elif grain == "roche":
            q = .6 * lisse(3, 2) + .4 * lisse(2, 3)
        elif grain == "mousse":
            q = .45 * lisse(2, 2) + .55 * r.random((h, w))
        elif grain == "tissu":
            q = .5 + .16 * ((xx + yy) % 2) + .3 * (r.random((h, w)) - .5)
        elif grain == "cuir":
            q = .62 * lisse(2, 2) + .38 * r.random((h, w))
        elif grain == "os":
            q = .6 + .3 * (r.random((h, w)) - .5) - .3 * (yy / max(h - 1, 1)) * (h > 2)
        elif grain == "lueur":
            q = 1.15 * (np.minimum(xx + .5, w - xx - .5) / max(w / 2, 1) + np.minimum(yy + .5, h - yy - .5) / max(h / 2, 1)) / 2 + .35 * (r.random((h, w)) - .4)
        else:
            q = .5 + .55 * (lisse(3, 2) - .5) + .2 * (r.random((h, w)) - .5)
        if grain != "lueur":
            q = (q - .5) * .8 + .5 + {"up": .14, "down": -.24, "east": -.05, "west": -.05}.get(face, 0) + (.09 - .18 * yy / max(h - 1, 1) if face not in ("up", "down") and h > 3 else 0)
        im = np.zeros((h, w, 4), np.uint8)
        im[..., :3], im[..., 3] = P[np.clip((q * n).astype(int), 0, n - 1)], 255
        return im

    def _texture(s):
        L = [(n, c) for n in s.ordre for c in s.groupes[n]["cubes"]]
        F = sorted(range(len(L)), key=lambda i: (-(L[i][1]["d"][1] + L[i][1]["d"][2]), -(L[i][1]["d"][0] + L[i][1]["d"][2])))
        for tw, th in ((64, 64), (128, 64), (128, 128), (256, 128), (256, 256), (512, 256), (512, 512)):
            x = y = ligne = 0
            for i in F:
                w, h, d = L[i][1]["d"]
                if x + 2 * (w + d) > tw:
                    x, y, ligne = 0, y + ligne, 0
                if y + h + d > th:
                    break
                L[i][1]["uv"] = (int(x), int(y))
                x, ligne = x + 2 * (w + d), max(ligne, h + d)
            else:
                break
        else:
            raise SystemExit(f"{s.id} : trop de cubes pour une texture de 512")
        im = np.zeros((th, tw, 4), np.uint8)
        for _, c in L:
            (w, h, d), (u, v) = c["d"], c["uv"]
            zones = {"up": (u + d, v, w, d), "down": (u + d + w, v, w, d), "east": (u, v + d, d, h), "north": (u + d, v + d, w, h), "west": (u + d + w, v + d, d, h), "south": (u + 2 * d + w, v + d, w, h)}
            for f, (x, y, a, b) in zones.items():
                q = s._face(c, f, a, b)
                for cle, plein in (("dessus", "up"), ("dessous", "down")):      # seconde matière, au bord irrégulier
                    if c[cle] and f != {"up": "down", "down": "up"}[plein]:
                        autre = s._face({**c, "mat": c[cle][0]}, f, a, b)
                        n = np.clip(c[cle][1] + np.repeat(s.r.integers(-1, 2, a // 2 + 2), 2)[s.r.integers(2):][:a] + (s.r.random(a) < .2), 0, b)
                        rang = np.arange(b)[:, None] if cle == "dessus" else np.arange(b)[::-1, None]
                        m = np.ones((b, a), bool) if f == plein else rang < n[None]
                        q[m] = autre[m]
                for m in c["motifs"]:
                    for px, py, mat, k in m["px"] if f in m["faces"] else []:
                        if 0 <= px + m["u"] < a and 0 <= py + m["v"] < b:
                            q[py + m["v"], px + m["u"], :3] = s.matieres[mat][0][k]
                if c["franges"]:
                    if f == "down":
                        q[..., 3] = 0
                    elif f != "up":
                        coupe = np.repeat(s.r.integers(0, c["franges"] + 1, a // 2 + 2), 2)[s.r.integers(2):][:a]
                        coupe = np.where(s.r.random(a) < .3, s.r.integers(0, c["franges"] + 1, a), coupe)
                        q[np.arange(b)[:, None] >= b - np.minimum(coupe, b - 1)[None], 3] = 0
                im[y:y + b, x:x + a] = q
        s.taille_texture, s.tex = (tw, th), Image.fromarray(im)

    def fiche(s, dossier_ile, nom, vie=30, degats=6, **champs):
        """Ajoute ce monstre à monstres.json, avec des réglages de départ et les coups au bon tick. N'écrase jamais une fiche."""
        p = Path(dossier_ile) / "monstres.json"
        d = json.loads(p.read_text("utf8"))
        if s.id in d["monstres"]:
            print(f"{s.id} a déjà sa fiche dans {p} : je n'y touche pas. Coups : {s.impacts}")
            return
        pattes = s.genre == "quadrupede"
        haut = (s.groupes["body"]["pivot"][1] + 6 if pattes else s.groupes["head"]["pivot"][1] + 9) / 16       # sans cornes ni crinière
        dessus, avant = ("^ ^.8", 1.9) if pattes else ("^ ^1", 1.7)
        att, choix = {}, []
        for i, (a, coups) in enumerate(s.impacts.items()):
            t, gros = coups[0], a in ("slam", "gore")
            if a == "spawn":
                att[a] = {"vise": 0, "coups": {"2": [{"son": ["block.rooted_dirt.break", 1, 0.6]}, {"particules": ["block{block_state:\"minecraft:dirt\"}", "~ ~.2 ~", ".6 .1 .6", 0.1, 30]}]}, "repos": [10, 20]}
                continue
            att[a] = {"vise": max(2, t - 4), "coups": {str(max(1, t - 1)): [{"son": ["entity.player.attack.sweep", 1, 0.7]}], str(t): [{"frappe": [f"{dessus} ^{avant + .4 * gros:g}", 2.4 if gros else 2, round(degats * (1.5 if gros else 1))]}]}, "repos": [12, 26]}
            if a == "cast":                                                     # un sort : de plus loin, à remplacer par un vrai pouvoir
                att[a]["coups"][str(t)] = [{"particules": ["soul_fire_flame", "^ ^1.1 ^3", ".5 .4 .5", 0.03, 24]}, {"son": ["entity.evoker.cast_spell", 1, 0.8]}, {"frappe": ["^ ^1 ^3", 2.2, degats, "magic"]}]
                continue
            choix.append(a)
        P = len(choix)
        choix = [{"quand": "proche", **({"chance": round(100 * (i + 1) / P)} if i + 1 < P else {}), "action": a} for i, a in enumerate(choix)]
        F = {"nom": nom, "couleur": "white", "corps": "ravager" if pattes else "husk", "echelle": round(haut / (2.2 if pattes else 1.95), 2), "vie": vie, "armure": 4, "vitesse": 0.3 if pattes else 0.23, "vue": 32, "stabilite": 0.3,
             "garde": {"reveil": 22, "pas": 0.18}, "distances": {"arret": 2.2 if pattes else 1.8, "proche": 2.8, "moyen": 4.2, "loin": 9},
             "sons": {"repos": ["entity.hoglin.ambient", 1, 0.8], "blesse": ["entity.hoglin.hurt", 1, 0.8], "mort": ["entity.hoglin.death", 1, 0.7]} if pattes else {"repos": ["entity.pillager.ambient", 1, 0.6], "blesse": ["entity.pillager.hurt", 1, 0.65], "mort": ["entity.pillager.death", 1, 0.6]},
             "attaques": att}
        if "cast" in att:
            choix.append({"quand": "moyen", "action": "cast"})
        if "pounce_air" in s.anims:
            F["saut"] = {"cri": [F["sons"]["repos"][0], 1.3, 0.6], "morsure": [{"frappe": ["^ ^.6 ^1.1", 2, degats + 1]}], "choc": [{"son": ["entity.ravager.step", 1.2, 0.7]}, {"particules": ["block{block_state:\"minecraft:dirt\"}", "~ ~.1 ~", ".7 .1 .7", 0.1, 24]}]}
            choix.append({"quand": "saut", "chance": 45, "action": "pounce"})
        lum = [n for n in s.ordre if any(c["lueur"] for c in s.groupes[n]["cubes"])]
        if lum:
            F["lumineux"] = lum
        d["monstres"][s.id] = {**F, "choix": choix, "butin": [], **champs}
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", "utf8")
        print(f"{nom} ajouté à {p}. À régler : sons, butin, distances, dégâts.")

    # ------------------------------------------------------------------ contrôles et écriture
    def controler(s):
        """Défauts qui se voient en jeu."""
        for n in s.ordre:
            C = [c for c in s.groupes[n]["cubes"] if not c["rot"].any()]
            for i, a in enumerate(C):
                for b in C[i + 1:]:
                    A, B = (a["f"] - a["gonfle"], a["t"] + a["gonfle"]), (b["f"] - b["gonfle"], b["t"] + b["gonfle"])
                    for x in range(3):
                        o = [k for k in range(3) if k != x]
                        if any(abs(A[q][x] - B[q][x]) < .02 for q in (0, 1)) and all(min(A[1][k], B[1][k]) - max(A[0][k], B[0][k]) > .5 for k in o) and min(A[1][x], B[1][x]) - max(A[0][x], B[0][x]) > .02:
                            print(f"  à corriger, {n} : « {a['nom']} » et « {b['nom']} » ont une face au même endroit, elle va scintiller. Décale ou gonfle l'un des deux de 0,1.")
                            break
            par = s.groupes[n]["parent"]
            if par and any(n in J["chaine"][1:] for J in s.jambes) or n.startswith(("forearm", "main")):
                for a in s.groupes[n]["cubes"]:
                    for b in s.groupes[par]["cubes"]:
                        if not a["rot"].any() and not b["rot"].any() and any(abs(a[q][0] + d * a["gonfle"] - b[q][0] - d * b["gonfle"]) < .02 for q, d in (("f", -1), ("t", 1))):
                            print(f"  à corriger, {n} : « {a['nom']} » a la même largeur que « {b['nom']} », les flancs vont scintiller quand le membre plie. Mets un gonfle différent.")
        nus = [n for n in s.ordre if not s.groupes[n]["cubes"] and n not in ("root", "body") and not any(s.groupes[m]["parent"] == n for m in s.ordre)]
        if nus:
            print("  groupes vides :", ", ".join(nus))
        if getattr(s, "tire", 0) > .6:
            print(f"  une jambe est trop courte de {s.tire:.1f} unités dans une animation : raccourcis pas, ou augmente flexion")
        manque = [a for a in ("idle", "walk", "death") if a not in s.anims]
        if manque:
            print("  animations manquantes :", ", ".join(manque))
        print(f"{s.id} : {sum(len(g['cubes']) for g in s.groupes.values())} cubes, {len([n for n in s.ordre if s.groupes[n]['cubes']])} pièces, texture {s.taille_texture[0]}×{s.taille_texture[1]}")
        for a, v in s.anims.items():
            print(f"  {a:15} {v['duree']:4.2f} s = {round(v['duree'] * 20):2} ticks" + (f"   le coup arrive au tick {', '.join(map(str, s.impacts[a]))}" if a in s.impacts else ""))

    @staticmethod
    def _alleger(T_, V, tol):
        """Garde le moins d'images clés possible sans s'écarter de plus de tol."""
        garde, pile = {0, len(T_) - 1}, [(0, len(T_) - 1)]
        while pile:
            a, b = pile.pop()
            if b - a < 2:
                continue
            u = (T_[a + 1:b] - T_[a]) / (T_[b] - T_[a])
            e = np.abs(V[a] + (V[b] - V[a]) * u[:, None] - V[a + 1:b]).max(1)
            if e.max() > tol:
                m = a + 1 + int(e.argmax())
                garde.add(m)
                pile += [(a, m), (m, b)]
        i = sorted(garde)
        return [0] if np.abs(V - V[0]).max() < tol else i

    def enregistrer(s, chemin, ecraser=False):
        """Écrit le .bbmodel et annonce les défauts. Un modèle retouché à la main n'est jamais écrasé, sauf ecraser=True."""
        if not s.anims:
            print("Attention : aucune animation")
        s._preparer()
        s._texture()
        u = lambda k: str(uuid.uuid5(uuid.NAMESPACE_URL, f"portalrush/{s.id}/{k}"))
        a4 = lambda v: [int(x) if float(x).is_integer() else x for x in (round(float(q), 4) for q in v)]
        nb = lambda x: str(int(x)) if float(x).is_integer() else str(x)
        E, ids = [], {}
        for g, n in enumerate(s.ordre):
            for i, c in enumerate(s.groupes[n]["cubes"]):
                (w, h, d), (x, y) = map(int, c["d"]), c["uv"]
                uv = {"north": [x + d, y + d, x + d + w, y + d + h], "east": [x, y + d, x + d, y + d + h], "south": [x + 2 * d + w, y + d, x + 2 * d + 2 * w, y + d + h], "west": [x + d + w, y + d, x + 2 * d + w, y + d + h],
                      "up": [x + d + w, y + d, x + d, y], "down": [x + d + 2 * w, y, x + d + w, y + d]}
                k = u(f"{n}/{i}/{c['nom']}")
                ids.setdefault(n, []).append(k)
                E.append({"name": c["nom"], "box_uv": True, "rescale": False, "locked": False, "light_emission": c["lueur"], "render_order": "default", "allow_mirror_modeling": True, "from": a4(c["f"]), "to": a4(c["t"]), "autouv": 0, "color": g % 8, "inflate": c["gonfle"],
                          "origin": a4(c["o"]), "rotation": a4(c["rot"]), "uv_offset": [x, y], "faces": {f: {"uv": v, "texture": 0} for f, v in uv.items()}, "type": "cube", "uuid": k})

        def noeud(n):
            return {"name": n, "origin": a4(s.groupes[n]["pivot"]), "rotation": a4(s.groupes[n]["rot"]), "color": s.ordre.index(n) % 8, "uuid": u("groupe/" + n), "export": True, "mirror_uv": False, "isOpen": True, "locked": False, "visibility": True, "autouv": 0,
                    "children": ids.get(n, []) + [noeud(m) for m in s.ordre if s.groupes[m]["parent"] == n]}
        A = []
        for nom, an in s.anims.items():
            T_, anim = np.array(an["temps"]), {}
            for n in s.ordre:
                K = []
                for canal, j, tol, repos in (("rotation", 0, .35, 0), ("position", 1, .06, 0), ("scale", 2, .01, 1)):
                    V = np.array([np.broadcast_to(np.atleast_1d(v[n][j]), 3) if n in v else np.full(3, float(repos)) for v in an["V"]])
                    if j == 0:
                        V = np.degrees(np.unwrap(np.radians(V), axis=0))
                    if np.abs(V - repos).max() < tol / 3:
                        continue
                    for i in s._alleger(T_, V, tol):
                        K.append({"channel": canal, "data_points": [dict(zip("xyz", (nb(round(float(q), 2)) for q in V[i])))], "uuid": u(f"{nom}/{n}/{canal}/{i}"), "time": round(float(T_[i]), 4), "color": -1, "interpolation": "linear"})
                if K:
                    anim[u("groupe/" + n)] = {"name": n, "type": "bone", "keyframes": K}
            A.append({"uuid": u("anim/" + nom), "name": f"animation.{s.id}.{nom}", "loop": an["boucle"], "override": False, "length": an["duree"], "snapping": FPS, "selected": False, "anim_time_update": "", "blend_weight": "", "start_delay": "", "loop_delay": "", "animators": anim})
        b = io.BytesIO()
        s.tex.save(b, "PNG")
        tw, th = s.taille_texture
        doc = {
            "meta": {"format_version": "4.10", "model_format": "bedrock", "box_uv": True}, "name": s.id, "model_identifier": s.id, "visible_box": [6, 5, 2], "variable_placeholders": "", "variable_placeholder_buttons": [], "timeline_setups": [], "unhandled_root_fields": {},
            "resolution": {"width": tw, "height": th}, "elements": E, "outliner": [noeud(n) for n in s.ordre if s.groupes[n]["parent"] is None],
            "textures": [{"path": "", "name": s.id + ".png", "folder": "", "namespace": "", "id": "0", "width": tw, "height": th, "uv_width": tw, "uv_height": th, "particle": False, "layers_enabled": False, "sync_to_project": "", "render_mode": "default", "render_sides": "auto", "frame_time": 1,
                          "frame_order_type": "loop", "frame_order": "", "frame_interpolate": False, "visible": True, "internal": True, "saved": False, "uuid": u("texture"), "source": "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()}],
            "animations": A}
        doc["recette"], p = _empreinte(doc), Path(chemin)
        if p.exists() and not ecraser:                                          # retouché dans Blockbench : on ne perd pas ce travail
            try:
                vieux = json.loads(p.read_text("utf8"))
            except ValueError:
                vieux = {}
            if vieux.get("recette") != _empreinte(vieux):
                p = p.with_name(p.stem + ".nouveau" + p.suffix)
                print(f"{chemin} a été dessiné ou retouché à la main, je n'y touche pas. Nouvelle version dans {p.name}.")
        p.write_text(json.dumps(doc, ensure_ascii=False), "utf8")
        s.controler()
