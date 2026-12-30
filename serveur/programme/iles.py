"""Rend une île jouable en plusieurs copies à la fois.

Les datapacks d'une île sont écrits pour un monde où elle est seule. Ici, chaque copie est une dimension
« donjons:<ile>_<k> » ouverte dans le même serveur. On adapte donc les datapacks, sans toucher aux originaux :

* tout ce qui cherche des joueurs ou des monstres ne cherche plus que dans sa dimension ;
* ce que l'île note (monstres vaincus, tentes montées...) porte le numéro de la copie : #p0 devient #17.p0 ;
* les barres de vie des chefs aussi ;
* les attentes (« schedule ») sont comptées copie par copie ;
* les boucles sont lancées par le datapack des donjons, seulement dans les copies où il y a du monde.
"""
import json, re
from math import dist
from pathlib import Path

ICI = " with storage donjons:ici c"
SOCLE = ("portalrush-moteur", "portalrush-gardes")
AFFINITES = "portalrush-affinites"
# Les boucles qui se relançaient toutes seules : le datapack des donjons les appelle à leur rythme.
# Les seules fonctions du moteur qui servent à toutes les îles à la fois.
COMMUNES = {"moteur:joueur_frappe"}
BOUCLES = {"moteur:entretien/boucle", "moteur:entretien/orphelins", "gardes:boucle"}


def locaux(ligne):
    """Limite chaque sélecteur (@a, @e, @n, @p, @r) à la dimension où la commande s'exécute."""
    sortie, i, n = [], 0, len(ligne)
    while i < n:
        c = ligne[i]
        if c == "@" and i + 1 < n and ligne[i + 1] in "aenpr" and (i + 2 == n or not (ligne[i + 2].isalnum() or ligne[i + 2] == "_")):
            debut, i = ligne[i:i + 2], i + 2
            if i < n and ligne[i] == "[":
                fin, prof, texte = i, 0, None
                while True:
                    d = ligne[fin]
                    if texte:
                        if d == "\\": fin += 1
                        elif d == texte: texte = None
                    elif d in "\"'": texte = d
                    elif d in "[{": prof += 1
                    elif d in "]}":
                        prof -= 1
                        if not prof: break
                    fin += 1
                corps = ligne[i + 1:fin]
                haut = re.sub(r"\{.*?\}", "", corps)
                if not re.search(r"(^|,)\s*(distance|x|y|z|dx|dy|dz)\s*=", haut):
                    corps = "distance=0.." + ("," + corps if corps.strip() else "")
                sortie.append(f"{debut}[{corps}]")
                i = fin + 1
            else:
                sortie.append(debut + "[distance=0..]")
        else:
            sortie.append(c)
            i += 1
    return "".join(sortie)


def lire(chemin):
    return chemin.read_text(encoding="utf-8")


def autres_fichiers(pack):
    """{chemin: octets} des fichiers d'un datapack qui ne sont ni des fonctions ni leurs étiquettes."""
    r = {}
    for f in pack.glob("data/**/*"):
        p = f.relative_to(pack)
        if "function" not in p.parts[2:4] and f.is_file(): r[p.as_posix()] = f.read_bytes()
    return r


def fonctions(dossier):
    """{ "pierrame:habitants/boucle": [lignes] } pour un datapack."""
    r = {}
    for f in sorted(dossier.glob("data/*/function/**/*.mcfunction")):
        espace = f.relative_to(dossier / "data").parts[0]
        nom = f.relative_to(dossier / "data" / espace / "function").with_suffix("").as_posix()
        # une commande peut continuer à la ligne suivante après un \
        texte = re.sub(r"\\\n\s*", "", lire(f))
        r[f"{espace}:{nom}"] = [l.strip() for l in texte.splitlines() if l.strip() and not l.lstrip().startswith("#")]
    return r


class Ile:
    """Adapte les datapacks d'une île. Résultat dans .fonctions, .etiquettes et .autres."""

    def __init__(self, id, dossier, vue=56):
        self.id, self.dossier, self.vue = id, Path(dossier), vue      # vue : distance où les monstres apparaissent
        self.fiche = json.loads(lire(self.dossier / "ile.json"))
        self.f, self.sources, self.a_dire = {}, [], []
        self.partagees = {}                       # étiquettes de fonctions valables pour tout le serveur
        for pack in sorted((self.dossier / "datapacks").iterdir()):
            if (pack / "data").is_dir():
                self.sources.append(pack)
                self.f.update(fonctions(pack))
        self.boucles = {f"{id}:habitants/boucle", f"{id}:trou/gargouillis"}
        self.retards, self.noms = {}, set()      # fonctions différées, compteurs propres à une copie
        self.barres = {}
        self.adapter()

    # -- les morceaux de ligne qui dépendent de la copie
    def par_copie(self, l):
        i = re.escape(self.id)

        def compteur(m):
            nom = m.group(1)
            if "$(" not in nom: self.noms.add((nom, m.group(2)))
            return f"#$(k).{nom} {m.group(2)}"
        l = re.sub(rf"#([\w.$()\-]+) ({i}\.(?!armes\.|monstres\.)[\w.]+)", compteur, l)
        return re.sub(rf"(bossbar (?:add|set|get|remove) |store (?:result|success) bossbar )({i}:[\w/.\-]+)", r"\1\2_$(k)", l)

    def adapter(self):
        i = self.id
        for nom in list(self.f):
            if re.search(r"(^|/)menu$", nom) or nom == f"{i}:reinitialiser": del self.f[nom]
        charge = {n: self.f.pop(n) for n in list(self.f) if n.endswith("/charger")}
        self.f.pop(f"{i}:terrain/verifier", None)
        # Au chargement du serveur : seulement ce qui sert à toutes les copies.
        self.charger = [l for ls in charge.values() for l in ls
                        if l.startswith("scoreboard objectives add ") or
                        re.match(r"scoreboard players (add|set) #\S+ (moteur|gardes|%s\.armes|%s\.monstres)\." % (i, i), l)]
        # La barre de vie du chef est créée avec la copie.
        for l in (l for ls in charge.values() for l in ls if l.startswith("bossbar ")):
            self.barres.setdefault(re.search(rf"({i}:[\w/.\-]+)", l).group(1), []).append(l)

        for nom, lignes in self.f.items():
            r = []
            for l in lignes:
                if re.match(r"(setworldspawn|gamerule)\b", l) or re.search(rf"function {i}:depart\b", l): continue
                m = re.search(r"schedule function (\S+) (\d+)([ts]?)(?: (?:replace|append))?$", l)
                if m:
                    cible, duree = m.group(1), int(m.group(2)) * (20 if m.group(3) == "s" else 1)
                    if cible == nom and nom in self.boucles and l.startswith("schedule"): continue
                    n = self.retards.setdefault(cible, len(self.retards))
                    l = l[:m.start()] + f"function donjons:retard/{i}/r{n}_{duree}"
                r.append(self.par_copie(locaux(l)))
            self.f[nom] = r
        if f"{i}:butin/remplir" in self.f:
            self.f[f"{i}:butin/remplir"].append(f"scoreboard players set #$(k).coffres {i}.var 1")
        self.noms.add(("coffres", f"{i}.var"))
        self.vols()
        self.attentes()
        self.apparitions()
        self.appels()

    def vols(self):
        """Projectiles et effets : au lieu de les chercher à chaque tick, on note jusqu'à quand il peut y en avoir."""
        i = self.id
        for nom, ls in self.f.items():      # l'horloge des armes est celle du moteur : elle n'avance qu'une fois par tick
            self.f[nom] = [l.replace(f"#t {i}.armes.var", "#t moteur.var") for l in ls if l != f"scoreboard players add #t {i}.armes.var 1"]
        self.charger = [l for l in self.charger if f"#t {i}.armes.var" not in l]
        portes, tick, oeufs, clics = {"#eph moteur.var"}, [], [], []
        for quoi in ("armes", "monstres"):
            garde = []
            for l in self.f.pop(f"{i}:{quoi}/tick"):
                m = re.match(r"execute if score (#\w+ [\w.]+) >= #t moteur\.var ", l)
                if m: portes.add(m.group(1)); garde.append(l)
                elif ".monstres.oeuf" in l: oeufs.append(l)
                elif f"{i}.armes.clic" in l: clics.append(l)
                elif "rosepine.monstres.libre" in l: garde.append(l)      # suit #eph, voir pierre_prendre
                else: tick.append(l)
            self.f[f"{i}:{quoi}/en_vol"] = garde
        self.f[f"{i}:armes/clics"] = clics
        self.f[f"{i}:monstres/oeufs/eclore_tous"] = oeufs
        self.f[f"{i}:monstres/tick"] = tick
        for nom, ls in self.f.items():
            r = []
            for l in ls:
                r.append(l)
                m = re.match(r"scoreboard players (?:add|operation) (#\w+ [\w.]+) (?:\d+$|> )", l)
                if m and m.group(1) in portes: r.append(f"scoreboard players operation #vol donjons.var > {m.group(1)}")
            self.f[nom] = r

    def attentes(self):
        """Fonctions donjons:retard/... : « lance ça dans tant de ticks, dans cette copie »."""
        i = self.id
        demandes = {m for ls in self.f.values() for l in ls for m in re.findall(rf"donjons:retard/{i}/(r\d+_\d+)", l)}
        for d in demandes:
            n, t = d[1:].split("_")
            self.f[f"donjons:retard/{i}/{d}"] = [
                f"scoreboard players operation #{i}_$(k).r{n} donjons.retard = #t moteur.var",
                f"scoreboard players add #{i}_$(k).r{n} donjons.retard {t}",
                f"scoreboard players operation #retard donjons.var > #{i}_$(k).r{n} donjons.retard"]
        self.f[f"donjons:retard/{i}/verifier"] = [
            f"execute if score #{i}_$(k).r{n} donjons.retard = #t moteur.var run function {cible}"
            for cible, n in self.retards.items()] or ["return 0"]

    def apparitions(self):
        """Les postes des monstres, regroupés par coins de l'île : on ne regarde un poste que si un joueur est près du coin."""
        i, ou = self.id, {}
        proches, loin = [], []
        for l in self.f[f"{i}:habitants/apparitions"]:
            m = re.match(rf"execute if score #\$\(k\)\.budget {i}\.var matches 1\.\. if score #\$\(k\)\.p(\d+) {i}\.etat matches 0 "
                         r"positioned (\S+) (\S+) (\S+) if entity @a\[gamemode=!spectator,distance=\.\.(\d+)\] ", l)
            if not m: raise ValueError(f"{i}:habitants/apparitions : ligne inconnue\n{l}")
            n, r = int(m.group(1)), int(m.group(5))
            ou[n] = tuple(float(v) for v in m.group(2, 3, 4))
            if r > 40:
                r, l = self.vue, l.replace(f"distance=..{r}]", f"distance=..{self.vue}]")
                loin.append((n, r, l))
            else: proches.append((n, r, l))
        compter = self.f.pop(f"{i}:habitants/absents/compter")
        constater, reste = [], []
        for l in self.f[f"{i}:habitants/absents/constater"]:
            m = re.search(rf"#\$\(k\)\.p(\d+) {i}\.absent matches", l)
            if m: constater.append((int(m.group(1)), 40, l))
            else: reste.append(l)
        compter = [(int(re.search(r"#\$\(k\)\.p(\d+) ", l).group(1)), 40, l) for l in compter]
        self.f[f"{i}:habitants/apparitions"] = self.coins("proches", proches, ou)
        self.f[f"{i}:habitants/apparitions_loin"] = [f"execute if score #$(k).difficulte {i}.var matches 0 run return 0"] + self.coins("loin", loin, ou)
        self.f[f"{i}:habitants/absents/compter"] = self.coins("compter", compter, ou)
        self.f[f"{i}:habitants/absents/constater"] = reste + self.coins("constater", constater, ou)
        # le chemin du retour : une fonction par poste au lieu d'une longue liste
        ch, tete = f"{i}:habitants/chemin", []
        for l in self.f[ch]:
            m = re.match(r"execute if score @s gardes\.poste matches (\d+) (positioned .* run) return run (function \S+)$", l)
            if m: self.f[f"{ch}s/{m.group(1)}"] = [f"execute {m.group(2)} {m.group(3)}"]
            else: tete.append(l)
        self.f[ch] = tete + [f"execute store result storage {i}:tmp n int 1 run scoreboard players get @s gardes.poste",
                             f"function {i}:habitants/chemin_ici with storage {i}:tmp"]
        self.f[f"{ch}_ici"] = [f"function {ch}s/$(n)"]

    def coins(self, nom, lignes, ou, large=40):
        """Range des lignes (poste, rayon, commande) par coins ; rend une ligne par coin."""
        r, restent = [], list(lignes)
        while restent:
            c = ou[restent[0][0]]
            for _ in range(3):
                pris = [x for x in restent if dist(ou[x[0]], c) <= large] or restent[:1]
                c = tuple(sum(ou[x[0]][a] for x in pris) / len(pris) for a in range(3))
            pris = [x for x in restent if dist(ou[x[0]], c) <= large] or restent[:1]
            porte = max(dist(ou[x[0]], c) + x[1] for x in pris)
            f = f"{self.id}:habitants/coins/{nom}_{len(r)}"
            self.f[f] = [re.sub(r"if score (#\$\(k\)\.p\d+ \S+\.etat) matches 0 ", r"unless score \1 matches 1.. ", x[2]) for x in pris]
            r.append("execute positioned %.1f %.1f %.1f if entity @a[gamemode=!spectator,distance=..%d] run function %s" % (*c, porte + 1, f))
            restent = [x for x in restent if x not in pris]
        return r

    def appels(self):
        """Une fonction qui parle de $(k) doit recevoir la copie en cours."""
        self.macros = {n for n, ls in self.f.items() if any("$(k)" in l for l in ls)}
        change = True
        while change:                       # une fonction appelée par une étiquette passe par un relais
            change = False
        for nom, ls in self.f.items():
            r = []
            for l in ls:
                m = re.search(r"\bfunction ([\w.\-]+:[\w/.\-]+)(.*)$", l)
                if m and m.group(1) in self.macros:
                    if not m.group(2): l += ICI
                    elif m.group(2).startswith(" {") and "$(k)" in l: l = l[:m.start(2)] + " {k:$(k)," + m.group(2)[2:]
                    elif m.group(2) != f" with storage {self.id}:tmp":
                        raise ValueError(f"{nom} : appel à régler à la main\n{l}")
                r.append(("$" if "$(" in l else "") + l.lstrip("$"))
            self.f[nom] = r

    def etiquettes(self):
        """Étiquettes de fonctions des autres espaces (#gardes:..., #moteur:...), avec un relais si besoin."""
        r, relais = {}, {}
        for pack in self.sources:
            for f in pack.glob("data/*/tags/function/**/*.json"):
                espace = f.relative_to(pack / "data").parts[0]
                nom = f.relative_to(pack / "data" / espace / "tags" / "function").with_suffix("").as_posix()
                if espace in ("minecraft", "portalrush") or nom in ("menu",) or (espace, nom) == ("moteur", "tick"): continue
                for v in json.loads(lire(f))["values"]:
                    if v in self.macros:
                        rl = v.replace(":", ":relais/", 1)
                        relais[rl] = [f"function {v}{ICI}"]
                        v = rl
                    if v in self.f or v in relais: r.setdefault(f"{espace}:{nom}", []).append(v)
        self.f.update(relais)
        return r

    def moteur(self, socle_f, socle_e):
        """Un moteur de monstres rien que pour cette île : ses étiquettes n'appellent plus les fonctions des autres îles."""
        i, e = self.id, {n: list(v) for n, v in socle_e.items()}
        for n, v in self.etiquettes().items():
            if n.split(":")[0] in ("moteur", "gardes"): e.setdefault(n, []).extend(v)
            elif n.startswith("affinites:"): self.partagees[n] = v
        ici = lambda n: f"{i}:{n.replace(':', '/')}" if n.split(":")[0] in ("moteur", "gardes") else n
        self.f.update({ici(n): list(ls) for n, ls in socle_f.items() if n not in COMMUNES and n != "moteur:horloge"})

        def etiquette(n):
            v = [ici(x) for x in e.get(n, [])]
            if len(v) == 1: return v[0]
            f = f"{i}:etiquettes/{n.replace(':', '/')}"
            self.f[f] = [f"function {x}" for x in v] or ["return 0"]
            return f
        for nom in list(self.f):
            r = []
            for l in self.f[nom]:
                l = re.sub(r"function #((?:moteur|gardes):[\w/.\-]+)", lambda m: "function " + etiquette(m.group(1)), l)
                r.append(re.sub(r"function ((?:moteur|gardes):[\w/.\-]+)", lambda m: "function " + (m.group(1) if m.group(1) in COMMUNES else ici(m.group(1))), l))
            self.f[nom] = r
        self.alleger(etiquette)

    def alleger(self, etiquette):
        """Les passages du moteur qui coûtent le plus, réécrits. Si le moteur a changé entre-temps, on garde le sien."""
        i = self.id
        m = f"{i}:moteur/"; g = f"{i}:gardes/"
        def remplacer(nom, morceaux):
            ls = self.f.get(nom, [])
            if all(sum(a in l for l in ls) == 1 for a, _ in morceaux):
                for a, nouveau in morceaux: ls = [x for l in ls for x in ((nouveau if isinstance(nouveau, list) else [l.replace(a, nouveau)]) if a in l else [l])]
                self.f[nom] = ls
            else: self.a_dire.append(f"{nom} a changé : il marche, mais il n'est pas allégé.")
        portee = max([int(x) for l in self.f.get(f"{i}:monstres/garde/approche", []) for x in re.findall(r"distance=\.\.(\d+)", l)] or [48])
        dort = "@e[distance=0..,type=minecraft:item_display,tag=moteur.racine,tag=moteur.sommeil"
        # dormeurs : on ne guette que ceux qui ont un joueur à portée, et ils ne respirent que vus de près
        remplacer(g + "tick", [
            ("if score @s moteur.phase matches 0..1 run", [f"execute if score #q moteur.var matches 0 run function {g}sommeil/tour_0"]),
            ("if score @s moteur.phase matches 2..3 run", [f"execute if score #q moteur.var matches 2 run function {g}sommeil/tour_2"]),
            ("#q moteur.var matches 0 as @e[distance=0..,type=minecraft:item_display,tag=moteur.racine,tag=moteur.sommeil] if score @s moteur.suite", []),
            ("#q moteur.var matches 2 as @e[distance=0..,type=minecraft:item_display,tag=moteur.racine,tag=moteur.sommeil] if score @s moteur.suite", [])])
        for t, ph in ((0, "0..1"), (2, "2..3")):
            self.f[f"{g}sommeil/tour_{t}"] = [
                f"execute as {dort},scores={{moteur.phase={ph}}}] at @s if entity @a[tag=moteur.proie,distance=..{portee}] run function {g}sommeil/surveiller",
                f"execute as {dort}] if score @s moteur.suite <= #t moteur.var at @s run function {g}sommeil/respirer"]
        remplacer(m + "animation/avancer", [("if score @s moteur.suite < #t moteur.var run", [])])      # chaque pose repart de l'heure exacte
        remplacer(g + "sommeil/respirer", [("distance=..44]", "distance=..28]")])
        self.f[g + "sommeil/corps"] = [
            "# Tué dans son sommeil : l'affichage n'est plus porté par son corps.",
            f"tag {dort},scores={{moteur.mort=0}}] add donjons.seul",
            "execute as @e[distance=0..,tag=moteur.monstre] on passengers run tag @s remove donjons.seul",
            f"execute as @e[distance=0..,type=minecraft:item_display,tag=donjons.seul] at @s run function {g}sommeil/corps_perdu"]
        self.f[g + "sommeil/corps_perdu"] = ["tag @s remove donjons.seul", f"function {etiquette('moteur:mourir')}"]
        # un monstre sans joueur autour disparaît : plus tôt s'il dort
        q = self.f.get(g + "boucle", [])
        for n, l in enumerate(q):
            if "unless entity @a[gamemode=!spectator,distance=..92]" in l:
                q[n] = l.replace("distance=..92]", f"distance=..{self.vue + 16}]")
        # tick : les proies sont notées deux fois par seconde, et un coup ne regarde que les monstres touchés
        self.f[m + "proies"] = [l for l in self.f[m + "tick"] if "moteur.proie" in l and l.startswith("tag ")]
        self.f[m + "tick"] = [l for l in self.f[m + "tick"] if l not in self.f[m + "proies"]]
        remplacer(m + "tick", [
            (f"run function {m}monstre/lire_vie", [f"execute if score #frappe moteur.var matches 1 run function {m}frappe"]),
            (f"function {g}tick", self.f[g + "tick"])])
        self.f[m + "frappe"] = [
            f"execute as @e[distance=0..,tag=moteur.monstre,nbt=!{{HurtTime:0s}}] on passengers if score @s moteur.mort matches 0 at @s run function {m}monstre/lire_vie",
            f"function {g}sommeil/corps"]
        eph = [l for l in self.f[m + "tick"] if l.startswith("execute if score #eph moteur.var >= #t moteur.var ")]
        self.f[m + "tick"] = [l for l in self.f[m + "tick"] if l not in eph]
        self.f[f"{i}:monstres/en_vol"] += eph


    def reste(self):
        """Le reste des datapacks (tables de butin, modèles, structures...) : {chemin: octets}."""
        return {n: b for pack in self.sources for n, b in autres_fichiers(pack).items()}


def socle(dossier):
    """Le moteur et les gardes, limités à une dimension et sans leurs boucles."""
    f, etiquettes, charger = {}, {}, []
    for pack in SOCLE:
        base = Path(dossier) / "datapacks" / pack
        for nom, ls in fonctions(base).items():
            if nom.endswith(":charger"):
                charger += [l for l in ls if l.startswith("scoreboard ")]
                continue
            r = []
            for l in ls:
                m = re.match(r"schedule function (\S+)", l)
                if m:
                    if m.group(1) != nom or nom not in BOUCLES: raise ValueError(f"{nom} : attente inconnue\n{l}")
                    continue
                r.append(locaux(l))
            f[nom] = r
        for g in base.glob("data/*/tags/function/**/*.json"):
            espace = g.relative_to(base / "data").parts[0]
            nom = g.relative_to(base / "data" / espace / "tags" / "function").with_suffix("").as_posix()
            if espace != "minecraft": etiquettes.setdefault(f"{espace}:{nom}", []).extend(json.loads(lire(g))["values"])
    # L'horloge avance une seule fois par tick, quel que soit le nombre de copies ouvertes.
    tic = f["moteur:tick"]
    horloge = [l for l in tic if re.match(r"(execute if score #frappe moteur\.var matches 1\.\. run )?scoreboard players (add|operation|remove) #(t|q|q20|frappe) ", l)]
    if len(horloge) != 6: raise ValueError("moteur:tick a changé : horloge introuvable")
    f["moteur:tick"] = [l for l in tic if l not in horloge]
    f["moteur:horloge"] = horloge
    # « Y a-t-il d'autres proies que des joueurs ? » vaut pour toutes les copies réunies.
    b = f["moteur:entretien/boucle"]
    f["moteur:entretien/boucle"] = [re.sub(r"^execute store result score #autres moteur\.var if entity (\S+)$",
                                           r"execute if entity \1 run scoreboard players set #autres moteur.var 1", l) for l in b]
    return f, etiquettes, charger


def affinites(dossier):
    """Les affinités élémentaires : (fonctions, étiquettes). Vides si le socle ne les a pas.

    Elles appartiennent aux joueurs, pas à une île : une seule fois pour tout le serveur, ville comprise. Leurs
    sélecteurs restent donc comme ils sont : ils partent toujours d'un joueur ou d'un monstre, avec une distance.
    """
    base, etiquettes = Path(dossier) / "datapacks" / AFFINITES, {}
    if not base.is_dir(): return {}, {}
    for g in base.glob("data/*/tags/function/**/*.json"):
        espace = g.relative_to(base / "data").parts[0]
        nom = g.relative_to(base / "data" / espace / "tags" / "function").with_suffix("").as_posix()
        if espace != "portalrush": etiquettes[f"{espace}:{nom}"] = json.loads(lire(g))["values"]
    return fonctions(base), etiquettes
