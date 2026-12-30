"""Rééquilibrage de Portalrush : équipements affaiblis, monstres plus longs à battre, coffres allégés.

    python equilibre.py <donjon/telechargements> <world/datapacks> [dossier de sortie]

Part des zips en place (socle.zip et <île>.zip) et fabrique portalrush-equilibre.zip.
Les fiches des objets de base du jeu sont lues dans objets-de-base.json, à côté de ce script.
Un zip déjà traité porte la marque equilibre.json : en version 1, seul son butin est épuré ; en version 2, il n'est plus touché.
"""
import json, re, sys, zipfile
from pathlib import Path

ICI = Path(__file__).resolve().parent
VERSION = 2          # 1 : équilibre ; 2 : plus d'armes ni d'armures de base dans le butin

# ------------------------------------------------------------------ objets de base du jeu : dégâts et armure
# dégâts affichés (le jeu ajoute 1 au chiffre du modificateur)
EPEE = {"wooden": 3, "stone": 3.5, "golden": 3, "copper": 3.5, "iron": 4.5, "diamond": 5, "netherite": 5.5}
HACHE = {"wooden": 4.5, "stone": 5.5, "golden": 4.5, "copper": 5.5, "iron": 6.5, "diamond": 6.5, "netherite": 7}
AUTRES = {"mace": 5, "trident": 6}
OUTILS = 0.75                                   # pioches, pelles, houes, lances
#            casque plastron jambières bottes
ARMURE = {"leather": (.5, 2, 1.5, .5), "golden": (1, 3, 2.5, 1), "copper": (1, 3, 2, 1), "chainmail": (1.5, 3.5, 2.5, 1),
          "iron": (1.5, 4, 3, 1.5), "diamond": (2, 4.5, 3, 2), "netherite": (2, 5, 3.5, 2), "turtle": (1.5, 0, 0, 0)}
ARMURE_ILE = (2, 4, 3, 2)                       # toutes les armures des îles : 11, contre 10 pour le fer
PIECES = ("helmet", "chestplate", "leggings", "boots")
PLACES = {"tete": 0, "torse": 1, "jambieres": 2, "pieds": 3}
FENTES = ("head", "chest", "legs", "feet")
ENCHANTEMENTS = {"sharpness": (.15, .15), "smite": (.4, .4), "bane_of_arthropods": (.4, .4), "power": (.25, .25)}
ARC = 7                                         # flèches et carreaux sur les monstres des îles : 7 dixièmes

# ------------------------------------------------------------------ armes des îles : dégâts affichés
# une épée en fer fait 4,5 x 1,6 = 7,2 par seconde ; ici de 7 à 8,4 selon la rareté et la vitesse
ARMES = {
    "croc_meute": 4, "epieu_chasse": 6, "hache_grisepeau": 7.5, "massue_briseos": 9, "faucille_orage": 5, "lame_orabraise": 5, "hache_tonnebraise": 7, "baton_cendrorage": 3,
    "griffe_crocaille": 4.5, "pique_menhir": 6, "poing_cognegres": 7.5, "lame_gravee": 5, "marteau_graveternel": 9.5, "baton_murmurant": 3,
    "fouet_ronce": 4.5, "labrys": 8, "harpe": 5, "arc_meduse": 3, "sceptre_seve": 3, "tete_meduse": 3,
    "epee_rongee": 5, "grande_ventouse": 9, "canne_a_colle": 3,
    "couvert": 6, "aiguillon": 4, "patte_gargouffre": 8.5, "tranchoir": 8.5, "eventail": 3,
    "crochet": 4, "patte_crachesoie": 6.5, "masse": 9, "dard": 5.5, "burin": 5,
}
# pouvoirs : (fichier, ancien chiffre) -> nouveau. Sur la cible frappée, le jeu ne compte que ce qui dépasse le coup.
POUVOIRS = {
    ("dard", 14): 5, ("dard", 30): 10, ("masse", 13): 5, ("canne/impact", 13): 6, ("golems-armes/baton/impact", 10): 6,
    ("marteau_graveternel/onde", 9): 4, ("marteau_graveternel/onde", 27): 13, ("lame_gravee/explosion", 10): 4, ("lame_gravee/explosion", 24): 8,
    ("griffe_crocaille/eclats", 4): 2, ("tranchoir", 18): 6, ("tranchoir", 36): 13, ("eventail", 8): 4, ("patte_gargouffre", 13): 5,
    ("pierrame-armes/baton/impact", 8): 5, ("faucille_orage/etincelle", 4): 2, ("hache_tonnebraise/foudre", 8): 4,
    ("harpe", 30): 10, ("labrys", 12): 5, ("labrys", 26): 11, ("tete_meduse/figer", 14): 6,
}

# ------------------------------------------------------------------ monstres : vie (les chefs gardent la leur)
VIE = {
    "crocfauve": 62, "grisepeau": 66, "cendrorage": 80, "crocaille": 70, "cognegres": 75, "murmuroche": 80,
    "dryade": 65, "ronce": 72, "minotaure": 90, "collegoutte": 70, "crachecolle": 80, "digerouille": 75,
    "chauvesombre": 65, "saignoble": 70, "gargouffre": 88, "crachesoie": 90, "filoche": 65,
    "rouleroc": 20, "orabraise": 42, "convive": 36,
}
RENFORTS = {"collegoutte": 14, "filoche": 22, "crachesoie": 50, "ronce": 40}      # ceux qu'un chef appelle restent courts à battre
# chaque combat dure plus longtemps, donc chaque coup reçu fait moins mal : part gardée des dégâts d'avant.
# Mesuré en jeu avec une épée et une armure en fer : un monstre seul prend environ la moitié de la vie d'un joueur qui ne l'esquive jamais.
DEGATS = {"crocfauve": .33, "grisepeau": .35, "cendrorage": .5, "crocaille": .28, "cognegres": .33, "murmuroche": .38, "dryade": .35, "ronce": .38, "minotaure": .18,
          "collegoutte": .35, "crachecolle": .24, "digerouille": .26, "chauvesombre": .36, "saignoble": .25, "gargouffre": .18, "crachesoie": .35, "filoche": .42,
          "rouleroc": .42, "orabraise": .42, "convive": .42}
DEGATS_CHEF = {"tonnebraise": .45, "graveternel": .36, "meduse": .36, "gluargantua": .4, "videfer": .4, "arachnoire": .4}
CHEFS = {"tonnebraise", "graveternel", "meduse", "gluargantua", "videfer", "arachnoire"}
SANS_CHANGEMENT = {"guettepierre"}              # les statues se cassent à la pioche, en douze coups

# ------------------------------------------------------------------ coffres
CHANCE_ARME, CHANCE_ARMURE = .4, .3             # coffres ordinaires ; ceux des chefs gardent leur arme et leur armure
MAX = {"diamond": (1, 2), "emerald": (1, 4), "gold_ingot": (1, 4), "iron_ingot": (1, 4), "raw_iron": (1, 3), "golden_apple": (1, 1), "experience_bottle": (2, 5),
       "golden_carrot": (1, 3), "arrow": (4, 12), "ender_pearl": (1, 1), "lapis_lazuli": (2, 6), "amethyst_shard": (1, 4), "blaze_powder": (1, 3), "glowstone_dust": (2, 5)}
REMPLACE = {"gold_block": "gold_ingot", "iron_block": "iron_ingot", "diamond_block": "diamond", "emerald_block": "emerald", "netherite_ingot": "diamond", "netherite_scrap": "diamond",
            "enchanted_golden_apple": "golden_apple", "netherite_upgrade_smithing_template": "golden_apple"}
TOTEM = .1                                      # au plus une chance sur dix, seulement chez un chef
NIVEAUX = (5, 12)                               # enchantements des objets trouvés, 40 au plus avant
COFFRES_DE_CHEF = {"chef", "tresor", "grande_pierre", "meduse", "meduse_arc", "cour_visage", "cour", "fond", "sortie", "videfer", "arachnoire", "oriel"}

J = lambda d: json.dumps(d, ensure_ascii=False, separators=(",", ":")).encode()
nb = lambda v: f"{v:g}"


# les monstres qui se soignent rendaient 14 et 16 points : trop, face à des armes plus faibles
SOINS = {"pouvoir/boire": 6, "pouvoir/seve_soigner": 6}


def remplacer(t, motif, neuf, n, ou):
    t, k = re.subn(motif, neuf, t)
    if k != n: raise SystemExit(f"{ou} : {k} endroit(s) au lieu de {n} pour {motif}. Le fichier a changé, à régler à la main.")
    return t


def modificateurs_armure(p, valeur):
    return [{"type": "minecraft:armor", "amount": valeur, "operation": "add_value", "id": f"minecraft:armor.{PIECES[p]}", "slot": FENTES[p]}]


def composants(d):
    """Les composants posés par une table : l'arme ou l'armure toute seule."""
    return d["pools"][0]["entries"][0]["modifier"]["components"]


def regler_arme(c, nom):
    for a in c["minecraft:attribute_modifiers"]:
        if a["type"] == "minecraft:attack_damage": a["amount"] = ARMES[nom] - 1


# ------------------------------------------------------------------ les tables des coffres et des chefs
def fourchette(n, bas, haut): return {"type": "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": bas, "max": haut}} if haut > bas else {"type": "minecraft:set_count", "count": bas}


def alleger(d, chef, cle=lambda n: n.replace("minecraft:", "")):
    pools = []
    for p in d["pools"]:
        entrees = []
        for e in p["entries"]:
            if e["type"] != "minecraft:item": entrees.append(e); continue
            n = cle(e["name"])
            if n == "totem_of_undying" and not chef: continue
            m = e.get("modifier"); m = m if isinstance(m, list) else [m] if m else []
            if n in REMPLACE: n = REMPLACE[n]; m = [x for x in m if "enchant" not in x["type"]]
            g = re.fullmatch(r"(diamond|netherite)_(helmet|chestplate|leggings|boots|sword|pickaxe|axe)", n)
            if g and g[2] != "pickaxe": n = "iron_" + g[2]            # plus de diamant tout fait : du fer enchanté
            if g and g[2] == "pickaxe": n = "iron_pickaxe"
            m2 = []
            for x in m:
                if "enchant" in x["type"] and isinstance(x.get("levels"), dict): x = {**x, "levels": {"type": "minecraft:uniform", "min": NIVEAUX[0], "max": NIVEAUX[1]}}
                if x["type"] == "minecraft:set_potion": x = {**x, "id": x["id"].replace("strong_", "")}
                if x["type"] == "minecraft:set_count" and n in MAX: continue
                m2.append(x)
            if n in MAX: m2.append(fourchette(n, *MAX[n]))
            e = {**e, "name": "minecraft:" + n}; e.pop("modifier", None)
            if m2: e["modifier"] = m2 if len(m2) > 1 else m2[0]
            # une même ligne deux fois (le bloc et le lingot) : une seule, au poids additionné
            jumeau = next((x for x in entrees if x.get("name") == e["name"] and x.get("modifier") == e.get("modifier")), None)
            if jumeau: jumeau["weight"] = max(jumeau.get("weight", 1), e.get("weight", 1))
            else: entrees.append(e)
        if not entrees: continue
        p = {**p, "entries": entrees}
        noms = [str(e.get("value") or e.get("name")) for e in entrees]
        c = p.get("condition")
        if not chef and all(":armes/" in n or ":armures/" in n for n in noms):
            k = CHANCE_ARME if ":armes/" in noms[0] else CHANCE_ARMURE
            avant = c["chance"] if c else 1
            p["condition"] = {"type": "minecraft:random_chance", "chance": round(avant * k, 2)}
        if noms == ["minecraft:golden_apple"]: p["condition"] = {"type": "minecraft:random_chance", "chance": round((c["chance"] if c else 1) * .5, 2)}
        for e in entrees:                       # et une pomme dorée ne sort plus aussi souvent qu'un lingot
            if e.get("name") == "minecraft:golden_apple": e.pop("weight", None)
        if noms == ["minecraft:totem_of_undying"]: p["condition"] = {"type": "minecraft:random_chance", "chance": TOTEM}
        r = p["rolls"]
        if isinstance(r, dict) and r["max"] >= 4 and len(entrees) > 1: p["rolls"] = {**r, "min": max(2, r["min"] - 2), "max": r["max"] - 2}
        pools.append(p)
    # plus aucun diamant dans les donjons (demande du créateur, 2026-12-29)
    for p in pools: p["entries"] = [e for e in p["entries"] if "diamond" not in str(e.get("name"))]
    pools = [p for p in pools if p["entries"]]
    for p in pools:
        if p.get("condition", {}).get("chance") == 1.0: p.pop("condition")
    return {**d, "pools": pools}


# ------------------------------------------------------------------ une île
def ile(z, racine, nom):
    r = {}
    for n in z.namelist():
        if not n.startswith(racine + "datapacks/") or n.endswith("/"): continue
        court = n[len(racine) + len("datapacks/"):]
        m = re.fullmatch(r"[\w-]+-armes/data/\w+/loot_table/armes/sans_bonus/(\w+)\.json", court)
        if m and m[1] in ARMES:
            d = json.loads(z.read(n)); regler_arme(composants(d), m[1]); r[n] = J(d); continue
        m = re.fullmatch(r"[\w-]+-armures/data/\w+/loot_table/armures/sans_bonus/\w+_(tete|torse|jambieres|pieds)\.json", court)
        if m:
            d = json.loads(z.read(n)); p = PLACES[m[1]]
            composants(d)["minecraft:attribute_modifiers"] = modificateurs_armure(p, ARMURE_ILE[p]); r[n] = J(d); continue
        m = re.fullmatch(r"[\w-]+-butin/data/\w+/loot_table/coffres/(\w+)\.json", court)
        if m: r[n] = J(alleger(json.loads(z.read(n)), m[1] in COFFRES_DE_CHEF)); continue
        m = re.fullmatch(r"[\w-]+-monstres/data/\w+/loot_table/monstres/(\w+)\.json", court)
        if m and m[1] in CHEFS:
            d = json.loads(z.read(n)); neuf = alleger(d, True)
            r[n] = J(neuf); continue
        if m:
            d = json.loads(z.read(n)); avant = json.dumps(d)
            for p in d.get("pools", []): p["entries"] = [e for e in p["entries"] if "diamond" not in str(e.get("name"))]
            d["pools"] = [p for p in d.get("pools", []) if p["entries"]]
            if json.dumps(d) != avant: r[n] = J(d)
            continue
        if "-armes/data/" in court and court.endswith(".mcfunction"):
            t = t0 = z.read(n).decode()
            for (f, avant), apres in POUVOIRS.items():
                if court.endswith("/" + f + ".mcfunction") or (f.startswith(nom + "-armes/") and court.startswith(nom + "-armes/") and court.endswith(f.split("-armes")[1] + ".mcfunction")):
                    t = remplacer(t, rf"(damage @s ){avant}( minecraft:)", rf"\g<1>{apres}\2", 1, court)
            if t != t0: r[n] = t.encode()
            continue
        m = re.fullmatch(r"[\w-]+-monstres/data/\w+/function/monstres/(\w+)/(.+)\.mcfunction", court)
        if m and "/poses/" not in court and m[1] not in SANS_CHANGEMENT:
            t = t0 = z.read(n).decode(); qui, f = m[1], m[2]
            if qui in VIE:
                v = VIE[qui]
                if f == "creer":
                    avant = float(re.search(r'max_health",base:([\d.]+)d', t)[1])
                    t = remplacer(t, r'(max_health",base:)[\d.]+d', rf"\g<1>{v}.0d", 1, court); t = remplacer(t, r"([,{]Health:)[\d.]+f", rf"\g<1>{v}f", 1, court)
                if f == "init": t = remplacer(t, r"(moteur\.vie )\d+", rf"\g<1>{v * 100}", 1, court)
                if f == "attaquer":
                    avant = float(re.search(r'max_health",base:([\d.]+)d', z.read(n.replace("/attaquer.", "/creer.")).decode())[1])
                    t = re.sub(r"(moteur\.vie matches \.\.)(\d+)", lambda k: k[1] + str(round(int(k[2]) * v / avant)), t)
                    # en groupe, ils se relaient : pas plus de (1 + nombre de joueurs proches) attaques en même temps
                    repere = "execute if score #p3 moteur.var matches 0 run return 0\n"
                    if t.count(repere) != 1: raise SystemExit(f"{court} : repère introuvable")
                    t = t.replace(repere, repere + "# en groupe, ils se relaient : au plus une attaque en cours, plus une par joueur proche\n"
                        "scoreboard players set #encours moteur.var -1\n"
                        "execute on vehicle at @s as @a[tag=moteur.proie,distance=..12] run scoreboard players remove #encours moteur.var 1\n"
                        "execute on vehicle at @s as @e[type=minecraft:item_display,tag=moteur.racine,scores={moteur.action=1,moteur.mort=0},distance=..10] run scoreboard players add #encours moteur.var 1\n"
                        "execute if score #encours moteur.var matches 0.. run return 0\n")
            if f in SOINS:
                t = remplacer(t, r"(scoreboard players add #pv moteur\.var )\d+", rf"\g<1>{SOINS[f]}", 1, court)
                t = re.sub(r"(récupère |\+)1[46]( points de vie)", rf"\g<1>{SOINS[f]}\2", t)
            k = DEGATS_CHEF[qui] if qui in CHEFS else DEGATS.get(qui, 1)
            t = re.sub(r"(\{degats:)([\d.]+)", lambda x: x[1] + nb(max(.3, round(float(x[2]) * k, 1))), t)
            if qui in CHEFS and "/pouvoir/" in court:
                g = re.search(r"function \w+:monstres/invoquer/(\w+)\n", t)
                if g and g[1] in RENFORTS:
                    t = t.replace(g[0], g[0] + f"# un renfort du chef a moins de vie que les gardes de l'île\n"
                        f"execute as @n[type=minecraft:item_display,tag={nom}.monstres.racine.{g[1]},tag=!{nom}.monstres.renfort,distance=..6] run scoreboard players set @s moteur.vie {RENFORTS[g[1]] * 100}\n"
                        f"execute as @n[type=minecraft:item_display,tag={nom}.monstres.racine.{g[1]},tag=!{nom}.monstres.renfort,distance=..6] on vehicle run data modify entity @s Health set value {RENFORTS[g[1]]}f\n", 1)
            if t != t0: r[n] = t.encode()
    return r


def socle(z, racine):
    n = racine + "datapacks/portalrush-affinites/data/affinites/function/coup/racine.mcfunction"
    t = z.read(n).decode(); repere = "scoreboard players operation #d affinites.var = #base affinites.var\n"
    if t.count(repere) != 1: raise SystemExit("coup/racine a changé : à régler à la main")
    t = t.replace(repere, repere + f"# un arc ou une arbalète frappe sans risque : {ARC} dixièmes de ses dégâts\n"
        "scoreboard players set #arc affinites.var 0\n"
        "execute as @p[tag=affinites.frappeur] if items entity @s weapon.mainhand minecraft:bow run scoreboard players set #arc affinites.var 1\n"
        "execute as @p[tag=affinites.frappeur] if items entity @s weapon.mainhand minecraft:crossbow run scoreboard players set #arc affinites.var 1\n"
        f"execute if score #arc affinites.var matches 1 run scoreboard players set #sur_dix affinites.var {ARC}\n"
        "execute if score #arc affinites.var matches 1 run scoreboard players operation #d affinites.var *= #sur_dix affinites.var\n"
        "execute if score #arc affinites.var matches 1 run scoreboard players operation #d affinites.var /= #10 affinites.var\n")
    return {n: t.encode()}


# ------------------------------------------------------------------ le datapack des objets : règle ce que les joueurs ont déjà ou fabriquent
def objets(armes, armures):
    base = json.loads((ICI / "objets-de-base.json").read_text(encoding="utf-8"))
    f, regles = {}, []                          # regles : (filtre, nom du modificateur)
    for o, mods in sorted(base.items()):
        mat, _, sorte = o.partition("_")
        if sorte in PIECES and mat in ARMURE:
            p = PIECES.index(sorte); v = ARMURE[mat][p]; neuf = modificateurs_armure(p, v) + [a for a in mods if a["type"] == "minecraft:knockback_resistance"]
            cle = {"attribute": "minecraft:armor", "amount": v}
        else:
            d = next((a["amount"] for a in mods if a["type"] == "minecraft:attack_damage"), None)
            if d is None: continue
            v = (EPEE[mat] if sorte == "sword" else HACHE[mat] if sorte == "axe" else AUTRES[o] if o in AUTRES else round((d + 1) * OUTILS * 2) / 2) - 1
            neuf = [{**a, "amount": v} if a["type"] == "minecraft:attack_damage" else a for a in mods]
            cle = {"attribute": "minecraft:attack_damage", "amount": v}
        f[f"data/equilibre/item_modifier/base/{o}.json"] = J({"type": "minecraft:set_components", "components": {"minecraft:attribute_modifiers": neuf}})
        regles.append((f"minecraft:{o}[!minecraft:custom_data,!minecraft:attribute_modifiers~" + J({"modifiers": {"contains": [cle]}}).decode() + "]", f"base/{o}", "armure" if sorte in PIECES else "main"))
    for (nom, arme), c in sorted(armes.items()):
        f[f"data/equilibre/item_modifier/iles/{nom}_{arme}.json"] = J({"type": "minecraft:set_components", "components": {"minecraft:attribute_modifiers": c["minecraft:attribute_modifiers"]}})
        regles.append((f'*[minecraft:custom_data~{{arme:"{nom}:{arme}"}},!minecraft:attribute_modifiers~' + J({"modifiers": {"contains": [{"attribute": "minecraft:attack_damage", "amount": ARMES[arme] - 1}]}}).decode() + "]", f"iles/{nom}_{arme}", "main"))
    for (nom, jeu, p, objet) in sorted(armures):
        f[f"data/equilibre/item_modifier/iles/armure_{PIECES[p]}.json"] = J({"type": "minecraft:set_components", "components": {"minecraft:attribute_modifiers": modificateurs_armure(p, ARMURE_ILE[p])}})
        regles.append((f'{objet}[minecraft:custom_data~{{armure:"{nom}:{jeu}"}},!minecraft:attribute_modifiers~' + J({"modifiers": {"contains": [{"attribute": "minecraft:armor", "amount": ARMURE_ILE[p]}]}}).decode() + "]", f"iles/armure_{PIECES[p]}", "armure"))
    lignes = ["# Un inventaire vient de changer : ce qui a encore ses anciennes valeurs reçoit les nouvelles. Le reste (enchantements, usure, affinités) ne bouge pas.",
              "advancement revoke @s only equilibre:inventaire"]
    for i, (filtre, mod, sorte) in enumerate(regles):
        a = f"run function equilibre:regle/{i}"
        lignes += [f"execute if items entity @s container.* {filtre} {a}"]
        if sorte == "armure": lignes += [f"execute if items entity @s armor.* {filtre} {a}"]
        lignes += [f"execute if items entity @s weapon.offhand {filtre} {a}"]
        places = [f"container.{k}" for k in range(36)] + ["weapon.offhand"] + ([f"armor.{x}" for x in FENTES] if sorte == "armure" else [])
        f[f"data/equilibre/function/regle/{i}.mcfunction"] = "".join(f"execute if items entity @s {x} {filtre} run item modify entity @s {x} equilibre:{mod}\n" for x in places).encode()
    f["data/equilibre/function/inventaire.mcfunction"] = ("\n".join(lignes) + "\n").encode()
    f["data/equilibre/function/charger.mcfunction"] = b"# Au chargement : tout le monde est relu une fois.\nexecute as @a run function equilibre:inventaire\n"
    f["data/equilibre/advancement/inventaire.json"] = J({"criteria": {"change": {"trigger": "minecraft:inventory_changed"}}, "rewards": {"function": "equilibre:inventaire"}})
    f["data/equilibre/advancement/arrivee.json"] = J({"criteria": {"la": {"trigger": "minecraft:tick"}}, "rewards": {"function": "equilibre:inventaire"}})
    # Méduse : l'île ne tourne que s'il y a du monde dedans ; un joueur pétrifié qui la quitte restait figé en ville
    f["data/equilibre/advancement/liberer.json"] = J({"criteria": {"ici": {"trigger": "minecraft:location"}}, "rewards": {"function": "equilibre:liberer"}})
    f["data/equilibre/function/liberer.mcfunction"] = b"""# une fois par seconde
advancement revoke @s only equilibre:liberer
execute unless score @s rosepine.monstres.libre matches 1.. run return 0
execute unless dimension minecraft:overworld run return 0
scoreboard players set @s rosepine.monstres.libre 0
attribute @s minecraft:movement_speed modifier remove rosepine:pierre
attribute @s minecraft:jump_strength modifier remove rosepine:pierre
"""
    f["data/minecraft/tags/function/load.json"] = J({"values": ["equilibre:charger"]})
    f["pack.mcmeta"] = J({"pack": {"description": "PortalRush : équilibre des équipements (fabriqué par equilibre.py)", "min_format": 107, "max_format": 9999}})
    for e, (un, plus) in ENCHANTEMENTS.items():
        d = json.loads((ICI / "enchantements-de-base" / f"{e}.json").read_text(encoding="utf-8"))
        d["effects"]["minecraft:damage"][0]["effect"]["value"] = {"type": "minecraft:linear", "base": un, "per_level_above_first": plus}
        f[f"data/minecraft/enchantment/{e}.json"] = J(d)
    return f


# ------------------------------------------------------------------ butin sans armes ni armures de base (demande du créateur, 2026-12-29)
BASE = re.compile(r"minecraft:(\w+_(sword|axe|spear|helmet|chestplate|leggings|boots)|bow|crossbow|trident|mace|elytra|shield)")
BOUCLIER = {"rosepine"}          # le bouclier y renvoie le regard de Méduse : il reste
# à Pierrâme, première île, on arrive sans rien : l'équipement de l'île y est plus fréquent pour compenser
CHANCES = {("pierrame", "loups"): {":armes/": 1, ":armures/": .3}, ("pierrame", "guerriers"): {":armures/": .3}}


def epurer(z, neufs, nom):
    r = {}
    for n in z.namelist():
        m = re.search(r"/loot_table/(coffres|monstres)/(?:.+/)?(\w+)\.json$", n)
        if not m: continue
        d = json.loads(neufs.get(n) or z.read(n)); avant = json.dumps(d); pools = []
        for p in d.get("pools", []):
            reste = [e for e in p["entries"] if not BASE.fullmatch(str(e.get("name"))) or (nom in BOUCLIER and e["name"] == "minecraft:shield")]
            if not reste: continue
            poids = lambda l: sum(e.get("weight", 1) for e in l)
            if len(reste) < len(p["entries"]):
                part = poids(reste) / poids(p["entries"]); r_ = p["rolls"]
                p = {**p, "entries": reste}
                if r_ == 1 or (isinstance(r_, dict) and r_["max"] <= 3 and len(reste) == 1):      # la ligne ne sort pas plus souvent qu'avant
                    p["condition"] = {"type": "minecraft:random_chance", "chance": round((p.get("condition") or {}).get("chance", 1) * part, 2)}
                    p["rolls"] = 1
            for sorte, chance in CHANCES.get((nom, m[2]), {}).items() if m[1] == "coffres" else ():
                if all(sorte in str(e.get("value")) for e in p["entries"]):
                    p = {k: v for k, v in p.items() if k != "condition"}
                    if chance < 1: p["condition"] = {"type": "minecraft:random_chance", "chance": chance}
            pools.append(p)
        d["pools"] = pools
        if json.dumps(d) != avant: r[n] = J(d)
    return r


def ecrire(cible, garder, neufs):
    tmp = cible.with_name(cible.name + ".neuf")
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as s:
        for i, b in garder:
            if i.filename not in neufs: s.writestr(i, b)
        for n, b in neufs.items(): s.writestr(zipfile.ZipInfo(n, (2026, 12, 29, 0, 0, 0)), b, zipfile.ZIP_DEFLATED)
    tmp.replace(cible)


def principal(entree, datapacks, sortie_z, sortie_d):
    sortie_z.mkdir(parents=True, exist_ok=True); sortie_d.mkdir(parents=True, exist_ok=True)
    armes, armures = {}, set()
    for f in sorted(entree.glob("*.zip")):
        with zipfile.ZipFile(f) as z:
            racine = z.namelist()[0].split("/")[0] + "/"; marque = racine + "equilibre.json"; deja = json.loads(z.read(marque))["version"] if marque in z.namelist() else 0
            fait = deja >= VERSION
            neufs = {} if deja else socle(z, racine) if f.stem == "socle" else ile(z, racine, f.stem)
            if not fait and f.stem != "socle": neufs.update(epurer(z, neufs, f.stem))
            lire = lambda n: neufs.get(n) or z.read(n)
            for n in z.namelist():
                m = re.search(r"/data/(\w+)/loot_table/armes/sans_bonus/(\w+)\.json$", n)
                if m and m[2] in ARMES: armes[m[1], m[2]] = composants(json.loads(lire(n)))
                m = re.search(r"/data/(\w+)/loot_table/armures/sans_bonus/(\w+)_(tete|torse|jambieres|pieds)\.json$", n)
                if m: armures.add((m[1], m[2], PLACES[m[3]], json.loads(lire(n))["pools"][0]["entries"][0]["name"]))
            if deja and f.stem == "socle": fait = True
            if fait: print(f"{f.name} : déjà à jour"); garder = None
            else: neufs[marque] = J({"version": VERSION}); garder = [(i, z.read(i)) for i in z.infolist()]
        if garder is not None: ecrire(sortie_z / f.name, garder, neufs); print(f"{f.name} : {len(neufs) - 1} fichiers changés")
    ecrire(sortie_d / "portalrush-equilibre.zip", [], o := objets(armes, armures))
    print(f"portalrush-equilibre.zip : {len(o)} fichiers, {len(armes)} armes et {len(armures)} pièces d'armure des îles")


if __name__ == "__main__":
    if len(sys.argv) < 3: raise SystemExit(__doc__)
    e, d = Path(sys.argv[1]), Path(sys.argv[2]); s = Path(sys.argv[3]) if len(sys.argv) > 3 else None
    principal(e, d, s / "telechargements" if s else e, s / "datapacks" if s else d)
