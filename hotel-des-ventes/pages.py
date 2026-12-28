"""Les pages de l'hôtel des ventes : des fenêtres de dialogue du jeu, entièrement redessinées."""
from pathlib import Path
from PIL import Image
import dessin as D
from dessin import S, W, H, Y0, PAS, XC, COLS
from lettres import sp

BRUN, BRUN_C, CREME, OR_T, PRIX, PALE = "#4A2838", "#8A6A58", "#F8E0E8", "#FFE8A0", "#8A4A10", "#B89868"
MESSAGES = {      # numéro : (texte, couleur)
    1: ("Achat effectué ! L'objet est dans ton inventaire.", "#C0F088"), 2: ("Objet mis en vente !", "#C0F088"), 3: ("Vente annulée, l'objet t'est rendu.", "#C0F088"),
    10: ("Tu n'as pas assez de Skycoins.", "#FFA8A0"), 11: ("Ton inventaire est plein : libère une case.", "#FFA8A0"), 12: ("Trop tard, quelqu'un vient de l'acheter.", "#FFA8A0"),
    13: ("C'est ta propre vente : annule-la dans Mes ventes.", "#FFA8A0"), 14: ("Tu as déjà le maximum de ventes en cours.", "#FFA8A0"), 15: ("Cet objet n'est plus à la même place.", "#FFA8A0"),
    16: ("Tu n'en as pas assez pour ce lot.", "#FFA8A0"), 17: ("Prix trop haut : 9 999 999 au maximum.", "#FFA8A0"), 18: ("Cette vente vient de se conclure !", "#FFE8A0")}


class Pages:
    def __init__(self, P, r):
        self.P, self.r = P, r; self.L = r["lots"]
        g = self.g = D.grande().image()
        self.pa, self.pv = self.petite(D.ACHAT, D.Y_ACHAT, 2), self.petite(D.VENTE, D.Y_VENTE, 3)
        self.fond, self.fond_a, self.fond_v = self.tuiles(g), self.tuiles(self.pa), self.tuiles(self.pv)
        self.enseigne = P.image(D.enseigne(str(Path(__file__).resolve().parent / "donnees/berkshire-swash.ttf")), -8)
        self.onglets = [[P.image(D.onglet(a).image(), 12) for a in (False, True)] for _ in range(3)]
        t = D.Toile(10, 10); D.coin(t, 5, 5, 4.6); self.piece = P.image(t.image(), -1)
        c = lambda x, w, p, r=0, **k: P.image(D.couvrir(g, x, Y0 + PAS * r, w, p, **k), -6)
        a, b, d = XC; blanc = "#FFFFFF"
        clair, choisi = (D.PARCHEMIN, "#EBD5A8", blanc), (D.ROSE_C, "#F28DB4", blanc)
        self.C = {
            "cat": c(a, 80, D.rempli(80, *clair), bouton=True), "cat_s": c(a, 80, D.rempli(80, *choisi), bouton=True),
            "ligne": c(b, 196, D.rempli(196, *clair), bouton=True), "ligne_s": c(b, 196, D.rempli(196, *choisi), bouton=True), "ligne_v": c(b, 196, D.creux(196)),
            "lot": c(d, 80, D.rempli(80, D.VERT_C, D.VERT, "#F0FFD8"), bouton=True), "lot_v": c(d, 80, D.creux(80)), "retirer": c(d, 80, D.rempli(80, D.ROSE_C, D.ROSE, blanc), bouton=True),
            "plaque_g": c(a, 80, D.plaque(80)), "plaque_d": c(d, 80, D.plaque(80)), "plaque_m": c(b, 196, D.plaque(196)),
            "nu_g": c(a, 80, None), "nu_d": c(d, 80, None), "nu_m": c(b, 196, None),
            "pied_g": c(a, 80, D.pied(80), 6), "pied_d": c(d, 80, D.pied(80), 6), "pied_m": c(b, 196, D.pied(196, True, True), 6), "pied_mv": c(b, 196, D.pied(196, False), 6),
            "case": c(b, 20, D.case(), bouton=True), "case_b": c(b, 20, D.case(barre=True), bouton=True), "case_v": c(b, 20, D.case(vide=True)), "nu_c": c(b, 20, None),
            "pied_c": [P.image(D.couvrir(g, b + 22 * k, Y0 + PAS * 6, 20), -6) for k in range(9)]}
        # les boutons des petites fenêtres
        q = lambda im, x, y, w, p, **k: P.image(D.couvrir(im, x, y, w, p, **k), -6)
        self.B = {"oui": q(self.pa, 126, 90, 116, D.rempli(116, D.VERT_C, D.VERT, "#F0FFD8"), bouton=True), "non": q(self.pa, 8, 90, 116, D.rempli(116, *clair), bouton=True),
                  "bas_a": [q(self.pa, x, 112, 116, None) for x in (8, 126)]}
        for k, x in enumerate((6, 92, 178)):
            self.B[f"v{k}"] = q(self.pv, x, 142, 84, D.rempli(84, D.VERT_C, D.VERT, "#F0FFD8"), bouton=True); self.B[f"n{k}"] = q(self.pv, x, 142, 84, D.creux(84))
            self.B[f"p{k}"] = q(self.pv, x, 164, 84, D.pied(84) if k == 1 else None)

    def petite(self, taille, y, graine):
        w, h = taille; t = D.cadre(w, h, 36, h - 57, graine)
        t.c.save(); t.c.translate(13, (52 if h < 150 else 57)); D.case()(t); t.c.restore()
        return t.image()

    def tuiles(self, im):
        """Le fond de la fenêtre : une rangée de tuiles sous l'autre, dessinées depuis la première ligne de texte."""
        r = ""; w = im.width / S
        for y in range(0, im.height, 64 * S):
            m = im.crop((0, y, im.width, min(im.height, y + 64 * S))); r += self.P.image(m, y // S - 4) + sp(-w)
        return r

    # -------------------------------------------------------------------------------- petites briques
    def seg(self, total, *segs, debut=4):
        """Pose des morceaux (x, texte ou composant, largeur) à leur place, puis termine toujours au même endroit."""
        r, x = [], debut
        def met(t):
            if not t: return
            if r and isinstance(r[-1], str): r[-1] += t
            else: r.append(t)
        for sx, c, l in segs:
            met(sp(sx - x)); met(c) if isinstance(c, str) else r.append(c); x = sx + l
        met(sp(total - 4 - x)); return r

    def t(self, texte, coul=BRUN, **k): return {"text": texte, "color": coul, **k}

    def lg(self, texte): return self.P.largeur(texte)

    def milieu(self, w, texte, coul=BRUN, x=0): l = self.lg(texte); return (x + (w - l) / 2, self.t(texte, coul), l)

    def bas(self, w, texte): l = self.lg(texte); return ((w - l) / 2, self.t(texte, CREME, font="hdv:pied"), l)

    def base(self, extra): return {"text": "", "font": "hdv:ui", "color": "white", "shadow_color": 0, "extra": extra}

    def bouton(self, w, segs, action=None, bulle=None):
        b = {"label": self.base(self.seg(w, *segs)), "width": w}
        if bulle: b["tooltip"] = bulle
        if action is not None: b["action"] = {"type": "minecraft:run_command", "command": f"trigger hdv set {action}"}
        return b

    def fenetre(self, corps, boutons, colonnes, entrees=None):
        d = {"type": "minecraft:multi_action", "title": {"text": self.enseigne, "font": "hdv:ui", "color": "white", "shadow_color": 0}, "external_title": "Hôtel des ventes", "body": corps, "actions": boutons, "columns": colonnes,
             "can_close_with_escape": True, "pause": False, "after_action": "none"}
        if entrees: d["inputs"] = entrees
        return d

    # -------------------------------------------------------------------------------- l'en-tête de la grande fenêtre
    def entete(self, actif):
        noms, xs = ("Acheter", "Vendre", "Mes ventes"), (8, 94, 180)
        bulles = ("Voir ce que les autres joueurs vendent", "Mettre en vente un objet de ton inventaire", "Suivre ou annuler tes ventes")
        clic = lambda k: {"click_event": {"action": "run_command", "command": f"trigger hdv set {k + 1}"}, "hover_event": {"action": "show_text", "value": bulles[k]}}
        # première ligne : le fond, les onglets, puis le message
        ligne, x = sp(-4) + self.fond, 0
        for k in range(3): ligne += sp(xs[k] - x) + self.onglets[k][k == actif]; x = xs[k] + 84
        extra = [ligne + sp(12 - x), {"text": sp(300)}, sp(W - 4 - 312) + "\n"]
        # les deux lignes suivantes : les onglets, sur lesquels on clique
        x = 4
        for k in range(3): extra += [sp(xs[k] - x), {"text": sp(84), **clic(k)}]; x = xs[k] + 84
        extra.append(sp(W - 4 - x) + "\n"); x = 4
        for k in range(3):
            l = self.lg(noms[k]); g = (84 - l) / 2
            extra += [sp(xs[k] - x), {"text": sp(g) + noms[k] + sp(84 - round(g * 8) / 8 - l), "color": BRUN if k == actif else CREME, "font": "hdv:onglet", **clic(k)}]; x = xs[k] + 84
        self.i_bourse = len(extra) + 1
        extra += [sp(298 - x), {"text": sp(60), "color": OR_T}, sp(W - 4 - 358)]
        return {"type": "minecraft:plain_message", "contents": self.base(extra), "width": W + 8}

    def categories(self, choisie=None):
        noms = self.r["categories"][1:]; r = []
        for k, n in enumerate(noms): r.append([self.bouton(80, [(0, self.C["cat"], 80), (3, {"text": self.r["icone_cat"][k], "font": "hdv:icones"}, 18), (21, self.t(n, font="hdv:fin"), self.P.largeur(n, 9))], 11 + k, f"Montrer seulement : {n}"), self.C["cat_s"]])
        return r

    def grille(self, lignes): return [c for l in lignes for c in l]

    def achat(self):
        cats = [c[0] for c in self.categories()]; vide_m = lambda: self.bouton(196, [(0, self.C["ligne_v"], 196)])
        R = [[cats[k], vide_m(), self.bouton(80, [(0, self.C["nu_d"], 80)])] for k in range(6)]
        R[0][2] = self.bouton(80, [(0, self.C["plaque_d"], 80), self.milieu(80, "Lots", OR_T)])
        R[1][2] = self.bouton(80, [(0, self.C["nu_d"], 80), self.milieu(80, "Choisis un objet", BRUN_C)]); R[2][2] = self.bouton(80, [(0, self.C["nu_d"], 80), self.milieu(80, "pour voir ses prix", BRUN_C)])
        R.append([self.bouton(80, [(0, self.C["pied_g"], 80), self.bas(80, "Tout voir")], 10, "Montrer toutes les catégories"), self.bouton(196, [(0, self.C["pied_mv"], 196)]),
                  self.bouton(80, [(0, self.C["pied_d"], 80), self.bas(80, "Fermer")], 9)])
        return self.fenetre([self.entete(0)], self.grille(R), 3)

    def vente(self):
        nu = lambda: self.bouton(20, [(0, self.C["nu_c"], 20)]); n = lambda t, c=BRUN: self.bouton(80, [(0, self.C["nu_g"], 80), self.milieu(80, t, c)])
        gauche = [self.bouton(80, [(0, self.C["plaque_g"], 80), self.milieu(80, "Ton inventaire", OR_T)]), n("Choisis l'objet"), n("à vendre, puis"), n("fixe ton prix."), n("Ta barre rapide :", BRUN_C), n("")]
        droite = [self.bouton(80, [(0, self.C["plaque_d"], 80), self.milieu(80, "Commission", OR_T)]), n(f"{self.r['commission_pour_cent']} % du prix"), n("une fois vendu", BRUN_C), self.bouton(80, [(0, self.C["plaque_d"], 80), self.milieu(80, "Tes ventes", OR_T)]), n(""), n("")]
        R = []
        for r in range(6): R.append([gauche[r], *[self.bouton(20, [(0, self.C["case_v"], 20)]) if 1 <= r <= 4 else nu() for _ in range(9)], droite[r]])
        texte = "Clique sur l'objet que tu veux vendre"
        l = self.lg(texte); R[0][9] = self.bouton(20, [(0, self.C["nu_c"], 20), (20 - 98 - l / 2, self.t(texte, BRUN_C), l)])
        R.append([self.bouton(80, [(0, self.C["pied_g"], 80), self.bas(80, "Actualiser")], 2), *[self.bouton(20, [(0, self.C["pied_c"][k], 20)]) for k in range(9)], self.bouton(80, [(0, self.C["pied_d"], 80), self.bas(80, "Fermer")], 9)])
        return self.fenetre([self.entete(1)], self.grille(R), 11)

    def miennes(self):
        n = lambda t, c=BRUN: self.bouton(80, [(0, self.C["nu_g"], 80), self.milieu(80, t, c)])
        gauche = [self.bouton(80, [(0, self.C["plaque_g"], 80), self.milieu(80, "En cours", OR_T)]), n(""), self.bouton(80, [(0, self.C["plaque_g"], 80), self.milieu(80, "Déjà gagné", OR_T)]), n(""), n("L'argent arrive", BRUN_C), n("tout seul.", BRUN_C)]
        R = [[gauche[k], self.bouton(196, [(0, self.C["ligne_v"], 196)]), self.bouton(80, [(0, self.C["nu_d"], 80)])] for k in range(6)]
        R.append([self.bouton(80, [(0, self.C["pied_g"], 80), self.bas(80, "Actualiser")], 3), self.bouton(196, [(0, self.C["pied_mv"], 196)]), self.bouton(80, [(0, self.C["pied_d"], 80), self.bas(80, "Fermer")], 9)])
        return self.fenetre([self.entete(2)], self.grille(R), 3)

    # -------------------------------------------------------------------------------- les petites fenêtres
    def tete_petite(self, fond, w, titre):
        """La deuxième ligne porte le titre ; la troisième, un message ou la bourse, centrés tout seuls."""
        return {"type": "minecraft:plain_message", "contents": self.base([sp(-4) + fond + sp(w - 4) + "\n", self.t(titre, "#FFF0D0"), "\n", {"text": ""}]), "width": w + 8}

    def confirmer(self):
        w = D.ACHAT[0]
        corps = [self.tete_petite(self.fond_a, w, "Acheter ce lot ?"), {"type": "minecraft:item", "item": {"id": "minecraft:stone", "count": 1}, "show_decorations": True, "show_tooltip": True, "description": {"contents": self.base([""]), "width": 200}}]
        R = [self.bouton(116, [(0, self.B["non"], 116), self.milieu(116, "Retour")], 1), self.bouton(116, [(0, self.B["oui"], 116), self.milieu(116, "Acheter", "#1E3A0C")], 30)]
        return self.fenetre(corps, R + [self.bouton(116, [(0, x, 116)]) for x in self.B["bas_a"]], 2)

    def prix(self):
        w = D.VENTE[0]
        corps = [self.tete_petite(self.fond_v, w, "Mettre en vente"), {"type": "minecraft:item", "item": {"id": "minecraft:stone", "count": 1}, "show_decorations": True, "show_tooltip": True, "description": {"contents": self.base([""]), "width": 220}}]
        R = []
        for k, l in enumerate(self.L):
            R.append(self.bouton(84, [(0, self.B[f"n{k}"], 84), self.milieu(84, f"Lot de {l}", PALE)]))
        R += [self.bouton(84, [(0, self.B[f"p{k}"], 84), *([self.bas(84, "Retour")] if k == 1 else [])], 2 if k == 1 else None) for k in range(3)]
        e = [{"type": "minecraft:text", "key": "prix", "width": 140, "label": self.base([self.t("Prix du lot, en Skycoins :")]), "initial": "100", "max_length": 7}]
        return self.fenetre(corps, R, 3, e)

    def vendre(self, k):
        """Un bouton « vendre un lot » en état de marche : il lit le prix écrit dans la case."""
        l = self.L[k]; b = self.bouton(84, [(0, self.B[f"v{k}"], 84), self.milieu(84, f"Vendre {l}" if l > 1 else "Vendre 1", "#1E3A0C")])
        b["action"] = {"type": "minecraft:dynamic/run_command", "template": f"trigger hdv.vendre{l} set $(prix)"}; b["tooltip"] = f"Mettre en vente un lot de {l} à ce prix"
        return b
