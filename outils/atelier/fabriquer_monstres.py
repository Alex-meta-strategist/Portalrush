"""Fabrique les monstres d'une île Portalrush à partir de leurs modèles Blockbench et de leur fiche.

    python fabriquer_monstres.py ../Portalrush-pierrame

Lit      <île>/ile.json (id), <île>/monstres.json, <île>/blockbench/monstres/<monstre>.bbmodel
Écrit    <île>/datapacks/<id>-monstres        comportement, attaques, poses, butin
         <île>/resourcepacks/<id>-textures    modèles, textures, icônes des œufs
Ne touche jamais aux fichiers écrits à la main : monstres/<monstre>/pouvoir/

Le format de monstres.json est décrit dans references/monstres.md.
"""
import json
import math
import re
import shutil
import sys
from pathlib import Path

import numpy as np
from PIL import Image

import modele as bb
from modele import M, tourner

# corps invisible qui porte le modèle : hauteur où s'accroche un passager, à l'échelle 1, et vitesse réelle où la marche devient course
CORPS = {"husk": dict(haut=2.075, extra="IsBaby:0b,CanBreakDoors:0b,"), "ravager": dict(haut=2.2625, extra="CanJoinRaid:0b,")}
OBLIGATOIRES = ("idle", "walk", "death")         # animations que chaque modèle doit avoir
LISSAGE = 3                                     # ticks d'interpolation des rotations
PAS_MAX = {"idle": 20, "walk": 8, "run": 6}     # écart maximal entre deux poses
RY = np.diag([-1., 1., -1.])                    # Blockbench regarde vers -Z, le jeu vers +Z
MAGIQUES = {"in_fire", "lightning_bolt", "fireball", "magic", "thrown", "sweet_berry_bush"}   # ces coups sont 100 % élémentaires, les autres moitié-moitié
DEMI_MAX = 23.9                                   # demi-taille maximale d'une pièce, en pixels (limite du jeu : -16 à 32)


# ------------------------------------------------------------------ nombres et rotations
def rn(x, k=4):
    x = round(float(x), k)
    return 0 if x == 0 else (int(x) if x == int(x) else x)


def euler(R):
    y = math.asin(max(-1, min(1, -R[2, 0])))
    if abs(R[2, 0]) < .999999:
        return np.degrees([math.atan2(R[2, 1], R[2, 2]), y, math.atan2(R[1, 0], R[0, 0])])
    return np.degrees([math.atan2(-R[1, 2], R[1, 1]), y, 0])


def quat(R):
    K = np.array([[R[0, 0] - R[1, 1] - R[2, 2], 0, 0, 0], [R[0, 1] + R[1, 0], R[1, 1] - R[0, 0] - R[2, 2], 0, 0],
                  [R[0, 2] + R[2, 0], R[1, 2] + R[2, 1], R[2, 2] - R[0, 0] - R[1, 1], 0], [R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1], R.trace()]]) / 3
    q = np.linalg.eigh(K, UPLO="L")[1][:, -1]
    return q if q[3] >= 0 else -q


def melange(a, b, u):
    b = -b if np.dot(a, b) < 0 else b
    q = a * (1 - u) + b * u
    return q / np.linalg.norm(q)


def appliquer(q, v):
    u = q[:3]
    return v + 2 * np.cross(u, np.cross(u, v) + q[3] * v)


def snbt(x):
    f = lambda v, k=4: "[" + ",".join(f"{rn(a, k)}f" for a in v) + "]"
    return f"translation:{f(x[0], 5)},left_rotation:{f(x[1])},scale:{f(x[2])},right_rotation:[0f,0f,0f,1f]"


# ------------------------------------------------------------------ modèle -> pièces
def pieces(m, textures, ile, mob, cx):
    """Une pièce par groupe animé. Les groupes immobiles sont fondus dans leur premier parent animé."""
    animes = {n for a in m.anims.values() for n in a["tr"]}
    hote = {}
    for n in m.order:
        p = n
        while p not in animes and m.bones[p]["parent"]:
            p = m.bones[p]["parent"]
        hote[n] = p
    W0, sortie, (tw, th) = bb.pose(m), [], m.uv
    for h in m.order:
        inv, el = np.linalg.inv(W0[h]), []
        for n in m.order:
            if hote[n] != h:
                continue
            for e in m.bones[n]["cubes"]:
                f, t = np.array(e["from"], float) - e.get("inflate", 0), np.array(e["to"], float) + e.get("inflate", 0)
                o = np.array(e["origin"], float)
                C = inv @ W0[n] @ M(t=o) @ M(tourner(e.get("rotation") or [0, 0, 0])) @ M(t=-o)
                el.append(((C @ np.array([*(f + t) / 2, 1]))[:3] - m.bones[h]["origin"], (t - f) / 2, C[:3, :3], e["faces"]))
        if not el:
            continue
        lo, hi = np.min([c - s for c, s, _, _ in el], 0), np.max([c + s for c, s, _, _ in el], 0)
        c0, k = (lo + hi) / 2, min(1., DEMI_MAX / np.max((hi - lo) / 2))   # pièce trop grande : réduite ici, agrandie à l'affichage
        els = []
        for c, s, R, F in el:
            q = 8 + k * (c - c0)
            e = {"from": [rn(v) for v in q - k * s], "to": [rn(v) for v in q + k * s]}
            a = euler(R)
            if np.abs(a).max() > 1e-4:
                e["rotation"] = {"origin": [rn(v) for v in q], "x": rn(a[0], 3), "y": rn(a[1], 3), "z": rn(a[2], 3)}
            e["faces"] = {key: {"uv": [rn(u * 16 / d, 5) for u, d in zip(v["uv"], (tw, th, tw, th))], "texture": "#0", "tintindex": 0}
                          for key, v in F.items() if v.get("texture") is not None and v["uv"][0] != v["uv"][2] and v["uv"][1] != v["uv"][3]}
            els.append(e)
        lumineux = h in cx.get("lumineux", []) or h.startswith("fx_")
        sortie.append(dict(name=h, c0=c0, k=k, fx=lumineux, els=els))
        base = f"{ile}:item/monstres/{mob}"
        ecrire_json(textures / f"models/item/monstres/{mob}/{h}.json", {"texture_size": [tw, th], "textures": {"0": base, "particle": base}, "elements": els})
        ecrire_json(textures / f"items/monstres/{mob}/{h}.json", {"model": {"type": "minecraft:model", "model": f"{base}/{h}", "tints": [{"type": "minecraft:custom_model_data", "index": 0, "default": 16777215}]}})
    (textures / "textures/item/monstres").mkdir(parents=True, exist_ok=True)
    m.tex.save(textures / f"textures/item/monstres/{mob}.png")
    return sortie


def figee(m, textures, ile, mob, off):
    """Le monstre au repos, fondu en une seule pièce : la statue qui lui ressemble trait pour trait. Rend sa transformation d'affichage."""
    W, (tw, th), el = bb.pose(m, "idle", 0), m.uv, []
    for n in m.order:
        if np.linalg.norm(W[n][:3, :3], axis=0).max() < 1e-3:
            continue
        for e in m.bones[n]["cubes"]:
            f, t = np.array(e["from"], float) - e.get("inflate", 0), np.array(e["to"], float) + e.get("inflate", 0)
            o = np.array(e["origin"], float)
            C = W[n] @ M(t=o) @ M(tourner(e.get("rotation") or [0, 0, 0])) @ M(t=-o)
            s = np.linalg.norm(C[:3, :3], axis=0)
            el.append(((C @ np.array([*(f + t) / 2, 1]))[:3], (t - f) / 2 * s, C[:3, :3] / s, e["faces"]))
    coins = np.array([c + R @ (s * k) for c, s, R, _ in el for k in COINS])
    lo, hi = coins.min(0), coins.max(0)
    c0, k = (lo + hi) / 2, min(1., DEMI_MAX / np.max((hi - lo) / 2))
    els = []
    for c, s, R, F in el:
        q, a = 8 + k * (c - c0), euler(R)
        e = {"from": [rn(v) for v in q - k * s], "to": [rn(v) for v in q + k * s]}
        if np.abs(a).max() > 1e-4:
            e["rotation"] = {"origin": [rn(v) for v in q], "x": rn(a[0], 3), "y": rn(a[1], 3), "z": rn(a[2], 3)}
        e["faces"] = {key: {"uv": [rn(u * 16 / d, 5) for u, d in zip(v["uv"], (tw, th, tw, th))], "texture": "#0"}
                      for key, v in F.items() if v.get("texture") is not None and v["uv"][0] != v["uv"][2] and v["uv"][1] != v["uv"][3]}
        els.append(e)
    base = f"{ile}:item/monstres/{mob}"
    ecrire_json(textures / f"models/item/monstres/{mob}/statue.json", {"texture_size": [tw, th], "textures": {"0": base, "particle": base}, "elements": els})
    ecrire_json(textures / f"items/monstres/{mob}/statue.json", {"model": {"type": "minecraft:model", "model": f"{base}/statue"}})
    return RY @ c0 / 16 + np.array([0, off, 0]), np.array([0, 0, 0, 1.]), np.ones(3) / k


def placer(m, P, anim, t, off, avant):
    """Transformation d'affichage de chaque pièce : (translation, quaternion, échelle)."""
    W, out = bb.pose(m, anim, t), []
    for i, b in enumerate(P):
        A, O = W[b["name"]], m.bones[b["name"]]["origin"]
        L = A[:3, :3]
        T = RY @ (L @ b["c0"] + (A @ np.array([*O, 1]))[:3]) / 16 + np.array([0, off, 0])
        Lin = RY @ L @ RY / b["k"]
        s = np.linalg.norm(Lin, axis=0)
        if s.max() < 1e-3:
            out.append((T, avant[i][1] if avant else np.array([0, 0, 0, 1.]), np.zeros(3)))
            continue
        U, _, Vt = np.linalg.svd(Lin)
        R = U @ Vt
        if np.linalg.det(R) < 0:
            raise SystemExit(f"Animation « {anim} », groupe « {b['name']} » : échelle négative, le jeu ne sait pas l'afficher.")
        q = quat(R)
        out.append((T, -q if avant is not None and np.dot(avant[i][1], q) < 0 else q, np.diag(R.T @ Lin).copy()))
    return out


# ------------------------------------------------------------------ animation -> poses clés
COINS = np.array([[a, b, c] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)], float)
fondu = lambda a: 2 if a in ("pounce_air", "pounce_land") else 4


def cles(P, j, demi, dmax, eps, ob):
    """Instants clés d'une pièce : le moins possible, sans que ses coins s'écartent de plus de eps blocs."""
    N, T = len(P) - 1, [0]
    while T[-1] < N:
        a = T[-1]
        mieux = min(a + 2, N)
        for b in list(range(a + 4, min(N, a + dmax) + 1, 2)) + ([N] if N % 2 and N <= a + dmax and N > a + 2 else []):
            if a < ob < b:
                break
            bon = True
            for i in range(a + 1, b):
                u = (i - a) / (b - a)
                A, B, C = P[a][j], P[b][j], P[i][j]
                if A[2].max() == 0 and B[2].max() == 0 and C[2].max() == 0:
                    continue
                t, q, s = A[0] * (1 - u) + B[0] * u, melange(A[1], B[1], u), A[2] * (1 - u) + B[2] * u
                if max(np.linalg.norm(t + appliquer(q, c * demi * s) - C[0] - appliquer(C[1], c * demi * C[2])) for c in COINS) > eps:
                    bon = False
                    break
            if not bon:
                break
            mieux = b
        T.append(mieux)
    return T


def extrapoler(p, x, u):
    """Vise un tick plus loin : si le serveur a du retard, la pièce continue sur sa lancée au lieu de se figer."""
    if np.abs(p[2] - x[2]).max() > 1e-3 or x[2].max() == 0:
        return None
    return p[0] + (x[0] - p[0]) * u, melange(p[1], x[1], u), x[2]


# ------------------------------------------------------------------ écriture
def ecrire(p, t):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(t.strip("\n") + "\n", "utf8", newline="\n")


def ecrire_json(p, o, beau=False):
    ecrire(p, json.dumps(o, ensure_ascii=False, indent=2) if beau else json.dumps(o, ensure_ascii=False, separators=(",", ":")))


def lire_affinites(dossier, tout=False):
    """La fiche des éléments du socle, rangé à côté de l'île : Portalrush/affinites.json (tout : aussi les niveaux et les raretés)."""
    f = Path(dossier).resolve().parent / "Portalrush/affinites.json"
    if not f.exists():
        raise SystemExit(f"Introuvable : {f}. Clone le socle Portalrush à côté de l'île.")
    d = json.loads(f.read_text("utf8"))
    return d if tout else d["elements"]


def fabriquer(dossier):
    dossier = Path(dossier)
    ELEMENTS = lire_affinites(dossier)
    SYMBOLE = {e: chr(0xE100 + i) for i, e in enumerate(ELEMENTS)}     # caractères de la police affinites:icones
    ile = json.loads((dossier / "ile.json").read_text("utf8"))
    fiche = json.loads((dossier / "monstres.json").read_text("utf8"))
    I, NOM_ILE, MOBS = ile["id"], ile["nom"], fiche["monstres"]
    ESP, ET = f"{I}:monstres/", f"{I}.monstres."
    DP, RP = dossier / f"datapacks/{I}-monstres", dossier / f"resourcepacks/{I}-textures"
    FN, TX = DP / f"data/{I}/function/monstres", RP / f"assets/{I}"
    fn = lambda nom, lignes: ecrire(FN / f"{nom}.mcfunction", lignes if isinstance(lignes, str) else "\n".join(lignes))
    etiquette = lambda espace, nom, valeurs: ecrire_json(DP / f"data/{espace}/tags/function/{nom}.json", {"values": valeurs}, True)

    # table rase, sauf ce qui est écrit à la main
    for mob in MOBS:
        for f in (FN / mob).rglob("*.mcfunction") if (FN / mob).exists() else []:
            if "pouvoir" not in f.relative_to(FN / mob).parts:
                f.unlink()
    for vieux in FN.glob("*/creer.mcfunction"):
        if vieux.parent.name not in MOBS:
            print(f"« {vieux.parent.name} » n'est plus dans monstres.json. Si c'est voulu, supprime {vieux.parent}")
    for genre in ("models/item", "items", "textures/item"):
        shutil.rmtree(TX / genre / "monstres", ignore_errors=True)

    # ---- phrases du jeu
    SI, CORPS_ = "execute if score @s moteur.", "execute on vehicle at @s rotated ~ 0 run "
    son = lambda s, v=1, p=1: f"playsound minecraft:{s} hostile @a[distance=..48] ~ ~ ~ {v} {p}"
    proie = lambda d, cmd: [f"execute on vehicle at @s if entity @a[tag=moteur.proie,distance=..{d}] run {cmd}",
                            f"execute if score #autres moteur.var matches 1.. on vehicle at @s if entity @e[tag=moteur.proie,distance=..{d}] run {cmd}"]
    futur = lambda o, a, b: [f"execute store result score @s moteur.{o} run random value {a}..{b}", f"scoreboard players operation @s moteur.{o} += #t moteur.var"]

    def dominant(F):
        """L'élément de ses coups : celui où il a le plus de points."""
        A = F.get("affinites", {})
        return max(A, key=A.get) if A else ""

    def effets(liste, mob):
        """Traduit les effets d'une fiche : son, particules, frappe, pouvoir, ou commande telle quelle."""
        L, frappes = [], []

        def vider():
            if frappes:
                L.extend(["tag @s add moteur.frappeur", *frappes, "tag @s remove moteur.frappeur"])
                frappes.clear()
        for e in liste:
            if isinstance(e, dict) and "frappe" in e:
                pos, rayon, degats, *genre = e["frappe"]
                element = e.get("element", dominant(MOBS[mob]))
                magie = e.get("magie", 100 if genre and genre[0] in MAGIQUES else 50)
                frappes.append(f'execute positioned {pos} as @e[type=#moteur:cibles,distance=..{rayon}] run function moteur:frapper {{degats:{degats},magie:{magie},element:"{element}",par:"@n[tag=moteur.frappeur]"}}')
                continue
            vider()
            if isinstance(e, str):
                L.append(e)
            elif "son" in e:
                L.append(son(*e["son"]))
            elif "particules" in e:
                t, pos, ecart, vitesse, nombre = e["particules"]
                L.append(f"particle minecraft:{t} {pos} {ecart} {vitesse} {nombre} normal @a[distance=..64]")
            elif "pouvoir" in e:
                L.append(f"function {ESP}{mob}/pouvoir/{e['pouvoir']}")
            else:
                raise SystemExit(f"{mob} : effet inconnu {e}")
        vider()
        return L

    bilan, barres = {}, []
    for mob, F in MOBS.items():
        source = dossier / f"blockbench/monstres/{mob}.bbmodel"
        if not source.exists():
            raise SystemExit(f"Modèle introuvable : {source}")
        if not re.fullmatch(r"[a-z0-9_]+", mob):
            raise SystemExit(f"« {mob} » : seulement des minuscules, des chiffres et _")
        m, NOM, chef, AFF = bb.charger(source), F["nom"], F.get("chef", False), F.get("affinites", {})
        for e, n in AFF.items():
            if e not in ELEMENTS or not 0 < n <= 100:
                raise SystemExit(f"{mob} : affinité « {e} : {n} » impossible. Éléments : {', '.join(ELEMENTS)}, de 1 à 100 points")
        for a in OBLIGATOIRES:
            if a not in m.anims:
                raise SystemExit(f"{mob} : il manque l'animation « {a} » dans Blockbench")
        C, P = CORPS[F["corps"]], pieces(m, TX, I, mob, F)
        haut, D, saut = C["haut"] * F["echelle"], F["distances"], F.get("saut")
        doc = lambda t: f"# {NOM}. {t}"
        ici = lambda nom, lignes, d: fn(f"{mob}/{nom}", [doc(d), *lignes])
        anims = [a for a in m.anims if a != "pounce"]
        base = ["idle", "walk"] + (["run"] if "run" in anims else [])
        anims = base + [a for a in anims if a not in base]
        ID = {a: i for i, a in enumerate(anims)}
        demi = [np.max([np.abs(np.array(v) - 8) for e in b["els"] for v in (e["from"], e["to"])], 0) / 16 for b in P]
        ev = {a: {} for a in anims}                         # ce que la racine exécute, par animation et par tick
        ajouter = lambda a, t, l: ev[a].setdefault(t, []).append(l)
        ticks = lambda a: int(round(m.anims[a]["len"] * 20))

        # ---- attaques
        for ac, s in F.get("attaques", {}).items():
            if ac not in m.anims:
                raise SystemExit(f"{mob} : l'attaque « {ac} » n'a pas d'animation du même nom")
            N = ticks(ac)
            for lo, hi in [(0, s.get("vise", 0))] + s.get("revise", []):
                for t in range(lo, hi, 2):
                    ajouter(ac, t, "execute on vehicle at @s run function moteur:deplacement/viser")
            for t, l in sorted(((int(k), v) for k, v in s["coups"].items())):
                if t >= N:
                    raise SystemExit(f"{mob}, attaque « {ac} » : le tick {t} dépasse la fin de l'animation ({N})")
                ici(f"coup/{ac}_{t}", effets(l, mob), f"Action « {ac} », tick {t}.")
                ajouter(ac, t, CORPS_ + f"function {ESP}{mob}/coup/{ac}_{t}")
            ajouter(ac, N, f"function {ESP}{mob}/fin_action")
            ici(f"action/{ac}", ["scoreboard players set @s moteur.action 1", f"execute store result score @s moteur.recharge run random value {N + s['repos'][0]}..{N + s['repos'][1]}",
                                 "scoreboard players operation @s moteur.recharge += #t moteur.var"]
                + ([f"scoreboard players set @s moteur.recharge2 {s['pause_pouvoir']}", "scoreboard players operation @s moteur.recharge2 += #t moteur.var"] if "pause_pouvoir" in s else [])
                + ["execute on vehicle at @s run function moteur:deplacement/figer", f"function {ESP}{mob}/anim/{ac}"], f"Commence l'action « {ac} ».")
        if saut:
            for a in ("pounce_prepare", "pounce_air", "pounce_land"):
                if a not in m.anims:
                    raise SystemExit(f"{mob} : un saut demande l'animation « {a} »")
            for t in range(0, 8, 2):
                ajouter("pounce_prepare", t, "execute on vehicle at @s run function moteur:deplacement/viser")
                ajouter("pounce_land", t, "execute on vehicle at @s run function moteur:deplacement/viser")
            ajouter("pounce_prepare", ticks("pounce_prepare"), f"function {ESP}{mob}/saut/elan")
            ajouter("pounce_land", ticks("pounce_land"), f"function {ESP}{mob}/fin_action")
            for t in range(1, ticks("pounce_air") + 1):
                ajouter("pounce_air", t, f"function {ESP}{mob}/saut/air")
            ici("action/pounce", ["scoreboard players set @s moteur.action 1", "scoreboard players set @s moteur.recharge2 90", "scoreboard players operation @s moteur.recharge2 += #t moteur.var", "scoreboard players set @s moteur.recharge 45",
                                  "scoreboard players operation @s moteur.recharge += #t moteur.var", "execute on vehicle at @s run function moteur:deplacement/figer", "execute on vehicle at @s run " + son(*saut["cri"]), f"function {ESP}{mob}/anim/pounce_prepare"], "Commence l'action « pounce ».")
            ici("saut/elan", ["scoreboard players set @s moteur.saut 0", f"tag @s remove {ET}touche", "execute on vehicle at @s run function moteur:deplacement/bondir", f"function {ESP}{mob}/anim/pounce_air"], "Quitte le sol.")
            ici("saut/air", ["scoreboard players add @s moteur.saut 1", f"execute unless entity @s[tag={ET}touche] on vehicle at @s rotated ~ 0 positioned ^ ^.6 ^1.1 if entity @e[type=#moteur:cibles,distance=..1.9] on passengers run function {ESP}{mob}/saut/touche",
                             "scoreboard players set #sol moteur.var 0", "execute on vehicle if predicate moteur:au_sol run scoreboard players set #sol moteur.var 1",
                             SI + f"saut matches 4.. if score #sol moteur.var matches 1 run return run function {ESP}{mob}/saut/atterrir", SI + f"saut matches 45.. run function {ESP}{mob}/saut/atterrir"], "À chaque tick en l'air.")
            ici("saut/touche", [f"tag @s add {ET}touche", CORPS_ + f"function {ESP}{mob}/saut/mordre"], "Touche une cible en plein vol.")
            ici("saut/mordre", effets(saut["morsure"], mob), "Morsure en vol.")
            ici("saut/atterrir", [CORPS_ + f"function {ESP}{mob}/saut/choc", f"function {ESP}{mob}/anim/pounce_land"], "Retombe.")
            ici("saut/choc", effets(saut["choc"], mob), "Choc au sol.")
        ND = ticks("death")
        for t in range(0, ND, 2):
            ajouter("death", t, f"execute if block ~ ~-{rn(haut + .3, 3)} ~ #{I}:transparent run tp @s ~ ~-0.5 ~")
        ajouter("death", ND + 16, "function moteur:monstre/disparaitre")

        # ---- poses : chaque pièce a ses propres instants clés, le jeu glisse de l'un à l'autre
        compte, volume = 0, 0
        for a in sorted(anims):
            an = m.anims[a]
            N, boucle, avant, PO, Bf = ticks(a), an["loop"] == "loop", None, [], fondu(a)
            for t in range(N + 1):
                avant = placer(m, P, a, (t * .05) % an["len"] if boucle and t == N else min(t * .05, an["len"]), -haut, avant)
                PO.append(avant)
            KJ = [cles(PO, j, demi[j], PAS_MAX.get(a, 8), (.16 if a in base else .25) if P[j]["fx"] else (.06 if a == "idle" else .08), Bf) for j in range(len(P))]
            K = {x for k in KJ for x in k}
            tt = sorted(K | set(ev[a]) | {Bf})
            if boucle:
                tt = [t for t in tt if t < N]
            n, iB, dernier = len(tt), tt.index(Bf), {}
            # numéros : l'entrée d'abord, puis l'ordre de lecture (une boucle reprend après le fondu)
            ordre = ["entree"] + list(range(iB, n)) + list(range(iB)) if boucle else list(range(n))
            num = {k: compte + i + 1 for i, k in enumerate(ordre)}
            rang = {k: i + 1 for i, k in enumerate(ordre)}
            compte += len(ordre)

            def fixe_(j):
                r = PO[0][j]
                return boucle and all((p[j][2].max() == 0 and r[2].max() == 0) or max(np.abs(p[j][0] - r[0]).max(), min(np.abs(p[j][1] - r[1]).max(), np.abs(p[j][1] + r[1]).max()), np.abs(p[j][2] - r[2]).max()) < 4e-4 for p in PO)
            fixe = [fixe_(j) for j in range(len(P))]

            def une_pose(cle, i, tout):
                nonlocal volume
                t, suiv = tt[i], tt[i + 1] if i + 1 < n else (N if boucle else None)
                if tout and boucle:
                    L = [f"scoreboard players set @s moteur.pose {num[iB]}", f"scoreboard players add @s moteur.suite {Bf}"]
                elif suiv is not None:
                    L = [f"scoreboard players set @s moteur.pose {num[i + 1 if i + 1 < n else 0]}", f"scoreboard players add @s moteur.suite {suiv - t}"]
                else:                                       # fin : le saut attend le sol, les autres attendent un ordre
                    L = [f"scoreboard players add @s moteur.suite {1 if a == 'pounce_air' else 100000}"]
                if t in K and t < N and (tout or boucle or t >= Bf):
                    for j in range(len(P)):
                        if tout:
                            x, dur = PO[Bf][j], Bf
                        else:
                            if fixe[j] or t not in KJ[j]:
                                continue
                            b = KJ[j][KJ[j].index(t) + 1]
                            x, dur = PO[b][j], b - t
                            if boucle or b < N:
                                e_ = extrapoler(PO[t][j], x, (dur + 1) / dur)
                                if e_ is not None:
                                    x, dur = e_, dur + 1
                        cle_ = np.concatenate([x[0], x[1] * (1 if x[1] @ np.array([1, 1.01, 1.02, 1.03]) >= 0 else -1), x[2]])
                        cache = x[2].max() == 0
                        if not tout and j in dernier and ((cache and dernier[j][1]) or np.abs(cle_ - dernier[j][0]).max() < 4e-4):
                            continue
                        dernier[j] = (cle_, cache)
                        # un écart invisible rend chaque pose différente : sans lui, le jeu ignore une pose identique et l'animation saute
                        y = (np.round(np.asarray(x[0], float), 4) + np.array([0, (num[cle] % 89 + 1) * 1e-5, 0]), x[1], x[2])
                        L.append(f"execute on passengers if entity @s[tag=moteur.os{j}] run data merge entity @s {{start_interpolation:0,interpolation_duration:{dur},transformation:{{{snbt(y)}}}}}")
                        volume += not tout
                fn(f"{mob}/poses/{num[cle]}", [f"# {NOM}, animation « {a} », pose {rang[cle]}", *L, *ev[a].get(t, [])])
            if boucle:
                une_pose("entree", 0, True)
                dernier.clear()                             # la boucle peut commencer après le fondu
                for i in range(1, n):
                    une_pose(i, i, False)
                une_pose(0, 0, False)
            else:
                for i in range(n):
                    une_pose(i, i, i == 0)
            ici(f"anim/{a}", [f"scoreboard players set @s moteur.anim {ID[a]}", "scoreboard players operation @s moteur.suite = #t moteur.var", f"function {ESP}{mob}/poses/{num[ordre[0]]}"], f"Lance l'animation « {a} ».")
        bilan[mob] = (len(P), compte, round(volume / sum(ticks(a) for a in anims), 1))
        fn(f"{mob}/jouer_pose", f"# Argument : pose (numéro)\n$function {ESP}{mob}/poses/$(pose)")

        # ---- naissance
        repos = placer(m, P, "idle", 0, -haut, None)
        if F.get("statue"):                                 # endormi, rien ne le distingue d'une vraie statue : ni symbole, ni souffle
            montrer = lambda v: f"execute on passengers if entity @s[tag=affinites.symbole] run data merge entity @s {{view_range:{v}f}}"
            ici("figer", ["scoreboard players set @s moteur.anim -2", "scoreboard players operation @s moteur.suite = #t moteur.var", "scoreboard players add @s moteur.suite 100000", montrer(0),
                          *[f"execute on passengers if entity @s[tag=moteur.os{j}] run data merge entity @s {{start_interpolation:0,interpolation_duration:8,transformation:{{{snbt(x)}}}}}" for j, x in enumerate(repos)]],
                "Endormi : il se fige comme une statue et cache son symbole.")
            ici("defiger", [montrer(0.35), f"function {ESP}{mob}/anim/idle"], "Il se réveille : son symbole apparaît.")
            ici("statue", [f'summon minecraft:item_display ~ ~{rn(haut)} ~ {{Tags:["{I}.statue","{I}.statue.neuve"],view_range:2f,item:{{id:"minecraft:paper",count:1,components:{{"minecraft:item_model":"{ESP}{mob}/statue"}}}},transformation:{{{snbt(figee(m, TX, I, mob, -haut))}}}}}',
                           f"execute positioned ~ ~{rn(haut)} ~ as @e[type=minecraft:item_display,tag={I}.statue.neuve,distance=..1] run rotate @s ~ 0", f"tag @e[type=minecraft:item_display,tag={I}.statue.neuve,distance=..4] remove {I}.statue.neuve",
                           "setblock ~ ~ ~ minecraft:barrier", "setblock ~ ~1 ~ minecraft:barrier"], "Pose ici une fausse Gargouffre, tournée dans la direction d'exécution : une seule pièce, jamais animée.".replace("Gargouffre", NOM))
        os_ = ",".join(f'{{id:"minecraft:item_display",Tags:["moteur.os","moteur.os{j}"],teleport_duration:{LISSAGE},interpolation_duration:2,view_range:2f,' + ("brightness:{sky:15,block:15}," if b["fx"] else "")
                       + f'item:{{id:"minecraft:paper",count:1,components:{{"minecraft:item_model":"{ESP}{mob}/{b["name"]}"}}}},transformation:{{{snbt(x)}}}}}' for j, (b, x) in enumerate(zip(P, repos)))
        if AFF:                                             # son symbole flotte au-dessus de lui
            haut_modele = max(float((x[0] + appliquer(x[1], c * d * x[2]))[1]) for x, d in zip(repos, demi) for c in COINS)
            symboles = ",".join(f'{{text:"{SYMBOLE[e]}",font:"affinites:icones",color:"white"}}' for e in sorted(AFF, key=AFF.get, reverse=True))
            taille = 1.7 if chef else 1.1
            os_ += (f',{{id:"minecraft:text_display",Tags:["affinites.symbole"],billboard:"center",background:0,view_range:{0 if F.get("statue") else 0.35}f,brightness:{{sky:15,block:15}},teleport_duration:3,text:["",{symboles}],'
                    f'transformation:{{translation:[0f,{rn(haut_modele + .25, 3)}f,0f],left_rotation:[0f,0f,0f,1f],scale:[{taille}f,{taille}f,{taille}f],right_rotation:[0f,0f,0f,1f]}}}}')
        at = [("max_health", F["vie"]), ("movement_speed", F["vitesse"]), ("attack_damage", 0), ("attack_knockback", 0), ("armor", 0), ("follow_range", F["vue"]), ("knockback_resistance", F["stabilite"]), ("scale", F["echelle"]), ("step_height", 1.1), ("safe_fall_distance", 12)]
        if F["corps"] == "husk":
            at.append(("spawn_reinforcements", 0))
        attributs = ",".join(f'{{id:"minecraft:{k}",base:{float(v)}d}}' for k, v in at)
        feu = ',{id:"minecraft:fire_resistance",amplifier:0,duration:-1,show_particles:0b,show_icon:0b}' if F.get("craint_pas_le_feu") else ""
        ici("creer", [f'summon minecraft:{F["corps"]} ~ ~ ~ {{Tags:["moteur.monstre","{ET}{mob}","moteur.neuf"],CustomName:"{NOM}",Silent:1b,PersistenceRequired:1b,CanPickUpLoot:0b,{C["extra"]}DeathLootTable:"{ESP}{mob}",Health:{F["vie"]}f,'
                      f'active_effects:[{{id:"minecraft:invisibility",amplifier:0,duration:-1,show_particles:0b,show_icon:0b}}{feu}],attributes:[{attributs}],Passengers:[{{id:"minecraft:item_display",Tags:["moteur.racine","{ET}racine.{mob}","moteur.neuf"],teleport_duration:2,Passengers:[{os_}]}}]}}'],
            "Fait apparaître le corps invisible, la racine et toutes les pièces du modèle.")
        ici("init", [f"scoreboard players set @s moteur.{o} 0" for o in ("action", "mort", "arret", "rouge", "allure", "loin", "dort", "rentre", "depart")] + [f"scoreboard players set @s moteur.vie {F['vie'] * 100}", "execute store result score @s moteur.phase run random value 0..3"]
            + futur("recharge", 10, 30) + (futur("recharge2", 0, 30) if saut else futur("recharge2", 60, 160)) + futur("bruit", 40, 160) + (["tag @s add moteur.permanent"] if chef else []) + ["function affinites:monstre/neuf", f"scoreboard players set @s affinites.armure {F['armure']}"] + [f"scoreboard players set @s affinites.{e} {n}" for e, n in AFF.items()], "Valeurs de départ des compteurs.")
        fn(f"invoquer/{mob}", f"""
# Fait apparaître un {NOM} éveillé, ici.   /function {ESP}invoquer/{mob}
function {ESP}{mob}/creer
execute store result storage moteur:tmp yaw float 1 run random value -180..180
execute as @e[tag=moteur.monstre,tag=moteur.neuf,distance=..4] run data modify entity @s Rotation[0] set from storage moteur:tmp yaw
execute as @e[type=minecraft:item_display,tag=moteur.racine,tag=moteur.neuf,distance=..8] at @s run function {ESP}{mob}/init
execute as @e[type=minecraft:item_display,tag=moteur.racine,tag=moteur.neuf,distance=..8] at @s run function {ESP}{mob}/{'action/spawn' if 'spawn' in F.get('attaques', {}) else 'anim/idle'}
tag @e[tag=moteur.neuf,distance=..8] remove moteur.neuf""")

        # ---- réflexion
        ici("reflechir", ["scoreboard players set #o moteur.var 0", "execute on vehicle run scoreboard players set #o moteur.var 1", f"execute if score #o moteur.var matches 0 run return run function {ESP}{mob}/mourir",
                          "execute if score #q20 moteur.var matches 0..3 run function moteur:monstre/lire_vie", SI + "mort matches 1 run return 0", SI + "rouge matches 1 if score @s moteur.rouge_fin <= #t moteur.var run function moteur:monstre/palir",
                          SI + f"bruit <= #t moteur.var run function {ESP}{mob}/bruit"] + ([f"function {ESP}{mob}/barre_de_vie"] if chef else []) + [SI + f"action matches 0 run function {ESP}{mob}/choisir"], "Appelée tous les 4 ticks par le moteur, tant que le monstre est éveillé.")
        L = [SI + f"rentre matches 1 run return run function {ESP}{mob}/marcher", "scoreboard players set #g moteur.var 0"] + (proie("24", "scoreboard players set #g moteur.var 2") if F.get("accelere") else [])
        L += proie(D["arret"], "scoreboard players set #g moteur.var 1") + [l.replace("execute ", "execute if score @s moteur.allure matches 1 ", 1) for l in proie(rn(min(D["arret"] + 1.1, D["proche"] - .05), 2), "scoreboard players set #g moteur.var 1")]
        ici("choisir", L + ["execute unless score @s moteur.allure = #g moteur.var run function moteur:deplacement/allure", SI + f"recharge <= #t moteur.var run function {ESP}{mob}/attaquer", SI + "action matches 1 run return 0", f"function {ESP}{mob}/marcher"],
            "Hors action : se place face à la proie, attaque si possible, sinon marche.")
        L = ["scoreboard players set #a moteur.var 0", "execute on vehicle if predicate moteur:bouge run scoreboard players set #a moteur.var 1"] + ([f"execute on vehicle if predicate moteur:court_{F['corps']} run scoreboard players set #a moteur.var 2"] if "run" in ID else [])
        L += ["execute if score #a moteur.var = @s moteur.anim run return run scoreboard players set @s moteur.arret 0", SI + "anim matches 1..2 if score @s moteur.depart > #t moteur.var run return 0",
              "execute if score #a moteur.var matches 0 if score @s moteur.anim matches 1..2 if score @s moteur.arret matches 0 run return run scoreboard players set @s moteur.arret 1", "scoreboard players set @s moteur.arret 0", "scoreboard players set @s moteur.depart 10", "scoreboard players operation @s moteur.depart += #t moteur.var"]
        ici("marcher", L + [f"execute if score #a moteur.var matches {i} run return run function {ESP}{mob}/anim/{a}" for i, a in reversed(list(enumerate(base)))], "Choisit entre repos, marche et course selon la vitesse réelle.")
        L = [f"scoreboard players set #p{i} moteur.var 0" for i in (1, 2, 3)] + proie(D["loin"], "scoreboard players set #p3 moteur.var 1") + ["execute if score #p3 moteur.var matches 0 run return 0"] + proie(D["moyen"], "scoreboard players set #p2 moteur.var 1") + proie(D["proche"], "scoreboard players set #p1 moteur.var 1")
        L.append("execute store result score #h moteur.var run random value 1..100")
        for c in F["choix"]:
            q = {"proche": "if score #p1 moteur.var matches 1 ", "moyen": "if score #p2 moteur.var matches 1 ", "loin": "if score #p3 moteur.var matches 1 ",
                 "saut": "if score #p2 moteur.var matches 0 if score @s moteur.recharge2 <= #t moteur.var ", "pouvoir": f"if score @s moteur.recharge2 <= #t moteur.var if score @s moteur.vie matches ..{c.get('vie_max', F['vie']) * 100} "}[c["quand"]]
            if c.get("chance", 100) < 100:
                q += f"if score #h moteur.var matches ..{c['chance']} "
            if c["action"] != "pounce" and c["action"] not in F["attaques"]:
                raise SystemExit(f"{mob} : le choix « {c['action']} » n'est pas une attaque de sa fiche")
            L.append(f"execute {q}run return run function {ESP}{mob}/action/{c['action']}")
        ici("attaquer", L, "Choisit une attaque selon la distance (#p1 proche, #p2 moyenne, #p3 loin) et le hasard (#h).")
        ici("fin_action", ["scoreboard players set @s moteur.action 0", "execute on vehicle run attribute @s minecraft:movement_speed modifier remove moteur:fige", "scoreboard players set @s moteur.anim -1", f"function {ESP}{mob}/marcher"], "Fin d'une attaque : le monstre peut de nouveau bouger.")
        ici("mourir", ["scoreboard players set @s moteur.mort 1", "scoreboard players set @s moteur.action 1", "scoreboard players set @s moteur.dort 0", "scoreboard players set @s moteur.rentre 0", "tag @s remove moteur.sommeil", "function #moteur:mort",
                       f"execute on vehicle at @s positioned ~ ~{rn(haut, 3)} ~ on passengers if entity @s[tag=moteur.racine] run function moteur:monstre/detacher", "ride @s dismount", SI + "rouge matches 1 run function moteur:monstre/palir", son(*F["sons"]["mort"])]
            + ([f"bossbar set {ESP}{mob} players"] if chef else []) + [f"function {ESP}{mob}/anim/death"], "Quitte son corps invisible et joue l'animation de mort.")
        ici("bruit", ["execute store result score @s moteur.bruit run random value 120..280", "scoreboard players operation @s moteur.bruit += #t moteur.var", son(*F["sons"]["repos"])], "Grognement au repos, puis tirage du prochain.")
        ici("blesse", [son(*F["sons"]["blesse"])], "Cri quand il est touché.")
        if chef:
            barres.append(mob)
            ici("barre_de_vie", ["scoreboard players operation #b moteur.var = @s moteur.vie", "scoreboard players set #100 moteur.var 100", "scoreboard players operation #b moteur.var /= #100 moteur.var", f"execute store result bossbar {ESP}{mob} value run scoreboard players get #b moteur.var",
                                 f"bossbar set {ESP}{mob} players @a[distance=..60]"], "Met à jour la barre en haut de l'écran.")
            ici("quitter_combat", [f"bossbar set {ESP}{mob} players", f"execute as @e[type=minecraft:item_display,tag={ET}renfort] at @s run function moteur:monstre/effacer"], "Cache sa barre de vie et renvoie ses renforts.")

        # ---- butin et œuf
        def lot(p):
            return {"rolls": 1, **({"condition": {"type": "minecraft:random_chance", "chance": p["chance"]}} if "chance" in p else {}),
                    "entries": [{"type": "minecraft:item", "name": "minecraft:" + p["objet"], "modifier": {"type": "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": p["min"], "max": p["max"]}}}]}
        ecrire_json(DP / f"data/{I}/loot_table/monstres/{mob}.json", {"type": "minecraft:entity", "pools": [lot(p) for p in F.get("butin", [])]}, True)
        cadre = F.get("portrait")
        im = np.array(bb.dessiner(m, "idle", 0, cadre=(cadre["centre"], cadre["zoom"]) if cadre else None).resize((64, 64), Image.LANCZOS))
        im[..., 3] = np.where(im[..., 3] > 110, 255, 0)
        (TX / "textures/item/monstres/oeuf").mkdir(parents=True, exist_ok=True)
        Image.fromarray(im).save(TX / f"textures/item/monstres/oeuf/{mob}.png")
        ecrire_json(TX / f"models/item/monstres/oeuf/{mob}.json", {"parent": "minecraft:item/generated", "textures": {"layer0": f"{I}:item/monstres/oeuf/{mob}"}})
        ecrire_json(TX / f"items/monstres/oeuf/{mob}.json", {"model": {"type": "minecraft:model", "model": f"{I}:item/monstres/oeuf/{mob}"}})

    # ------------------------------------------------------------------ ce qui relie les monstres au socle
    REPONSES = {"reflechir": "reflechir", "mourir": "mourir", "crier": "blesse", "bruit": "bruit", "attente": "anim/idle", "pose": "jouer_pose with storage moteur:tmp"}
    FIGES = [x for x, F in MOBS.items() if F.get("statue")]
    for e, f in REPONSES.items():
        fn("evenement/" + e, [f"# Le moteur demande « {e} » : on répond avec la fonction du bon monstre."] + [f"execute if entity @s[tag={ET}racine.{x}] if score @s moteur.dort matches 1 run return run function {ESP}{x}/figer" for x in FIGES if e in ("attente", "pose")] + [f"execute if entity @s[tag={ET}racine.{x}] run return run function {ESP}{x}/{f}" for x in MOBS])
        etiquette("moteur", e, [f"{ESP}evenement/{e}"])
    G = {x: F["garde"] for x, F in MOBS.items() if "garde" in F}
    fn("garde/approche", ["# Un garde demande si une proie est assez proche pour le réveiller ou le retenir. Une ligne par monstre."] + [f"execute if entity @s[tag={ET}racine.{x}] if entity @a[tag=moteur.proie,distance=..{g['reveil']}] run scoreboard players set #proche moteur.var 1" for x, g in G.items()])
    fn("garde/pas", ["# Longueur d'un pas quand un garde rentre chez lui, en blocs par tick."] + [f'execute if entity @s[tag={ET}{x}] positioned 0.0 0.0 0.0 run summon minecraft:marker ^ ^ ^{str(g["pas"]).lstrip("0")} {{Tags:["moteur.vecteur"]}}' for x, g in G.items()])
    fn("garde/fin_combat", ["# Un garde abandonne le combat."] + [f"execute if entity @s[tag={ET}racine.{x}] run function {ESP}{x}/quitter_combat" for x in barres])
    for e in ("approche", "pas", "fin_combat"):
        etiquette("gardes", e, [f"{ESP}garde/{e}"])
    if FIGES:
        fn("garde/reveil", ["# Une fausse statue se réveille."] + [f"execute if entity @s[tag={ET}racine.{x}] run function {ESP}{x}/defiger" for x in FIGES])
        etiquette("gardes", "reveil", [f"{ESP}garde/reveil"])
    cacher = [f"execute unless entity @e[type=minecraft:item_display,tag={ET}racine.{x}] run bossbar set {ESP}{x} players" for x in barres]
    fn("charger", ["# Au chargement : les barres de vie des chefs, et les compteurs des pouvoirs."] + fiche.get("charger", []) + [l for x in barres for l in (
        f'bossbar add {ESP}{x} {{text:"{MOBS[x]["nom"]}",color:"gold",bold:true}}',
        f'bossbar set {ESP}{x} name ["",{{text:"{MOBS[x]["nom"]}",color:"gold",bold:true}}' + "".join(f',{{text:" {SYMBOLE[e]}",font:"affinites:icones",color:"white"}}' for e in MOBS[x].get("affinites", {})) + "]",
        f"bossbar set {ESP}{x} color red", f"bossbar set {ESP}{x} style notched_10", f"bossbar set {ESP}{x} max {MOBS[x]['vie']}", f"bossbar set {ESP}{x} players")])
    fn("tick", ["# À chaque tick : œufs qui viennent d'être posés, puis les pouvoirs en cours.", f"execute as @e[type=minecraft:wolf,tag={ET}oeuf] at @s run function {ESP}oeufs/eclore"] + fiche.get("tick", []))
    fn("entretien", ["# Toutes les 5 secondes.", *cacher])
    etiquette("minecraft", "load", [f"{ESP}charger"])
    etiquette("moteur", "tick", [f"{ESP}tick"])
    etiquette("moteur", "entretien", [f"{ESP}entretien"])
    etiquette(I, "menu", [f"{ESP}menu"])
    fn("oeufs/eclore", [f"execute if entity @s[tag={ET}oeuf.{x}] run function {ESP}invoquer/{x}" for x in MOBS] + [f"tag @s remove {ET}oeuf", "tp @s ~ -400 ~", "kill @s"])
    de = lambda nom: ("d'" if nom[0].lower() in "aeiouyéèêàâîôûœh" else "de ") + nom
    fn("oeufs/recevoir", [f"# Donne les œufs de tous les monstres.   /function {ESP}oeufs/recevoir"] + [
        f'give @s minecraft:wolf_spawn_egg[minecraft:item_model="{ESP}oeuf/{x}",minecraft:item_name={{text:"Œuf {de(F["nom"])}",color:"{F.get("couleur", "white")}"}},minecraft:entity_data={{id:"minecraft:wolf",Tags:["{ET}oeuf","{ET}oeuf.{x}"],Silent:1b,NoAI:1b,DeathLootTable:"moteur:vide"}}] 1' for x, F in MOBS.items()])
    fn("retirer", ["# Efface tous les monstres qui ne gardent pas une île (ceux des œufs, par exemple).", "execute as @e[type=minecraft:item_display,tag=moteur.racine,tag=!gardes.poste] at @s run function moteur:monstre/effacer"] + [f"bossbar set {ESP}{x} players" for x in barres])
    fn("menu", f'tellraw @s ["",{{text:"  Monstres  ",color:"gray"}},{{text:"[Œufs]",color:"aqua",click_event:{{action:"run_command",command:"/function {ESP}oeufs/recevoir"}}}}," ",{{text:"[Retirer ceux des œufs]",color:"gray",click_event:{{action:"run_command",command:"/function {ESP}retirer"}}}}]')
    for dossier_, texte, mini in ((DP, f"{NOM_ILE} : les monstres", 107), (RP, f"{NOM_ILE} : modèles et textures des monstres et des armes", 88)):
        if not (dossier_ / "pack.mcmeta").exists():
            ecrire_json(dossier_ / "pack.mcmeta", {"pack": {"description": texte, "min_format": mini, "max_format": 9999}}, True)

    print(f"{'monstre':14} pièces  poses  pièces déplacées par tick")
    for x, (a, b, c) in bilan.items():
        print(f"{x:14} {a:6} {b:6}  {c}")
    lourds = [x for x, v in bilan.items() if v[0] > 40]
    if lourds:
        print("À surveiller (plus de 40 pièces) :", ", ".join(lourds))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    fabriquer(sys.argv[1])
