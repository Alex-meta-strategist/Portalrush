#!/usr/bin/env python3
"""Fabrique l'hôtel des ventes : le datapack portalrush-hdv et ses textures.

    python fabriquer.py [dossier de sortie]

Tout part de reglages.json (monnaie, commission, gains des monstres...), donnees/ (objets, icônes, polices),
dessin.py (les images), pages.py (l'interface) et de ce fichier (les règles).
"""
import json, re, sys, zipfile
from pathlib import Path
from PIL import Image
import dessin as D
from lettres import Polices, sp
from pages import BRUN, BRUN_C, CREME, MESSAGES, OR_T, PALE, PRIX, Pages

ICI = Path(__file__).resolve().parent
SORTIE = Path(sys.argv[1]) if len(sys.argv) > 1 else ICI / "sortie"
R = json.load(open(ICI / "reglages.json", encoding="utf-8")); OBJ = json.load(open(ICI / "donnees/objets.json", encoding="utf-8")); ICO = json.load(open(ICI / "donnees/icones.json"))
R["categories"] = OBJ["categories"]; LOTS = R["lots"]; MONNAIE = R["monnaie"]
P = Polices(str(ICI / "donnees/cabin-condensed.ttf"))
F, AV = {}, {}                                                                          # fonctions, progrès
NOM_L, PLACE = 112, 108                                                                # place d'un nom dans une liste


def f(n, lignes): F[n] = lignes
def nbt(x): return json.dumps(x, ensure_ascii=False, separators=(",", ":"))
def S_(n): return f"{n} hdv.var"                                                       # un nombre de travail


# ------------------------------------------------------------------------------------------ les objets
TEINTES = [(r"leaves$|^vine$|fern$|^(short|tall)_grass$|^bush$|^lily_pad$", "#7CBD4A"), (r"^leather_", "#B4713F")]
POTION = {"healing": "#F85048", "regeneration": "#F078C0", "strength": "#F8A030", "swiftness": "#60D8F8", "fire_resistance": "#F8A840", "poison": "#88B848", "weakness": "#909890", "slowness": "#90A8D8", "leaping": "#A0F860", "night_vision": "#C8F880", "invisibility": "#E0E0E0", "water_breathing": "#80B0E8", "harming": "#B05050", "slow_falling": "#F0D8B8", "turtle_master": "#A888C8", "luck": "#60C850"}


def objets():
    def ico(chemin, etages=1):
        perso = ICI / "donnees/icones" / (chemin.split(":")[-1].split("/")[-1] + ".png")
        if chemin.startswith("hdv:"): return P.icone(f"hdv:objet/{perso.name}", Image.open(perso))
        return P.icone(f"minecraft:{chemin}.png", TEXT[chemin], etages)
    O, W, Q = {}, {}, {}
    for i, x in OBJ["objets"].items():
        n = P.couper(x["n"], PLACE); e = {"n": n, "m": sp(NOM_L - P.largeur(n)), "i": ico(REMPLACE.get(i, x["img"]), 1 if i in REMPLACE else x["etages"]), "c": x["c"]}
        if i in ("potion", "splash_potion", "lingering_potion", "tipped_arrow"):
            dessus, dessous = ("item/potion_overlay", f"item/{i}") if i != "tipped_arrow" else ("item/tipped_arrow_head", "item/tipped_arrow_base")
            e["i"] = ico(dessus) + sp(-18) + ico(dessous)
        for motif, k in TEINTES:
            if re.search(motif, i): e["k"] = k
        O[f"minecraft:{i}"] = e
    for cle, n in OBJ["potions"].items():
        n = P.couper(n, PLACE); Q[cle] = {"n": n, "m": sp(NOM_L - P.largeur(n))}
        for mot, k in POTION.items():
            if mot in cle.split(":")[-1]: Q[cle]["k"] = k
    for m, fichier in ICO.items(): W[m] = {"i": P.icone(f"hdv:objet/{fichier}", Image.open(ICI / "donnees/icones" / fichier))}; P.fichiers[f"assets/hdv/textures/objet/{fichier}"] = (ICI / "donnees/icones" / fichier).read_bytes()
    return O, W, Q


# Les textures du jeu ne sont pas dans le pack : la police les prend chez le joueur. Ici on n'a besoin que de leur largeur.
LARG = json.load(open(ICI / "donnees/largeurs.json")) if (ICI / "donnees/largeurs.json").exists() else {}
class Texture(dict):
    def __missing__(self, c):
        im = Image.new("RGBA", (16, 16)); im.putpixel((LARG[c] - 1, 0), (0, 0, 0, 255)); return im
TEXT = Texture()
REMPLACE = {"chest": "hdv:coffre", "trapped_chest": "hdv:coffre", "ender_chest": "hdv:coffre_ender", "shield": "hdv:bouclier"}
for p in ("coffre", "coffre_ender", "bouclier"): P.fichiers[f"assets/hdv/textures/objet/{p}.png"] = (ICI / f"donnees/icones/{p}.png").read_bytes()
O, W, Q = objets()
R["icone_cat"] = [O[f"minecraft:{i}"]["i"] for i in ("iron_sword", "iron_chestplate", "iron_pickaxe", "apple", "diamond", "bricks")]
G = Pages(P, R)
C, HDR = G.C, "d.body[0].contents.extra"
D_ACHAT, D_VENTE, D_MIENNES, D_CONF, D_PRIX = G.achat(), G.vente(), G.miennes(), G.confirmer(), G.prix()
IB = G.i_bourse


def etiquette(segs, w): return nbt(G.base(G.seg(w, *segs)))
def dans(x, **k): return {"text": x, **k}


# ------------------------------------------------------------------------------------------ installation
f("hdv:charger", [
    "# Au démarrage du serveur et après chaque /reload.",
    f'scoreboard objectives add skycoins dummy "{MONNAIE}"', "scoreboard objectives add hdv trigger", *[f"scoreboard objectives add hdv.vendre{l} trigger" for l in LOTS],
    *[f"scoreboard objectives add hdv.{n} dummy" for n in ("var", "id", "cat", "page", "type", "lot", "offre", "accord", "prix", "gagne")], "scoreboard objectives add hdv.quitte minecraft.custom:minecraft.leave_game", *[f"scoreboard objectives add hdv.{n} dummy" for n in ("px", "py", "pz", "pr")],
    *[f"scoreboard players set #{n} hdv.var {n}" for n in (4, 6, 8, 9, 10, 11, 64, 100, 1000)],
    f"scoreboard players set #commission hdv.var {R['commission_pour_cent']}", f"scoreboard players set #maximum hdv.var {R['ventes_max_par_joueur']}", f"scoreboard players set #depart hdv.var {R['bourse_de_depart']}",
    "execute unless data storage hdv:marche types run data modify storage hdv:marche types set value []",
    "execute unless score #dernier_id hdv.id matches 0.. run scoreboard players set #dernier_id hdv.id 0",
    "function hdv:donnees/tout",
    "execute if score #discret hdv.var matches 1 run function hdv:discret/rendre",
    "execute unless data storage hdv:marche marchand run function hdv:marchand/premiere_fois"])
# Chaque bouton lance une commande /trigger, et le jeu l'annonce dans le chat du joueur et des opérateurs. On coupe cette annonce
# tant qu'une fenêtre est ouverte. Une fenêtre ouverte empêche de bouger : dès que le joueur bouge, c'est qu'il l'a fermée.
REGLE = "minecraft:send_command_feedback"
f("hdv:discret/couper", ["tag @s add hdv.ouvert", "function hdv:discret/ou", *[f"scoreboard players operation @s hdv.p{k} = #{k} hdv.var" for k in "xyzr"], "execute if score #discret hdv.var matches 1 run return 0", f"execute store result score #avant hdv.var run gamerule {REGLE}", "scoreboard players set #discret hdv.var 1", f"execute if score #avant hdv.var matches 1 run gamerule {REGLE} false"])
f("hdv:discret/ou", ["data modify storage hdv:tmp ou set from entity @s Pos", *[f"execute store result score #{k} hdv.var run data get storage hdv:tmp ou[{n}] 50" for n, k in enumerate("xyz")], "data modify storage hdv:tmp ou set from entity @s Rotation", "execute store result score #r hdv.var run data get storage hdv:tmp ou[0] 5"])
f("hdv:discret/veiller", ["execute as @a[tag=hdv.ouvert] run function hdv:discret/bouge", "execute unless entity @a[tag=hdv.ouvert] run function hdv:discret/rendre"])
f("hdv:discret/bouge", ["function hdv:discret/ou", f"scoreboard players set {S_('#d')} 0", *[f"execute unless score @s hdv.p{k} = #{k} hdv.var run scoreboard players set {S_('#d')} 1" for k in "xyzr"], f"execute if score {S_('#d')} matches 1 run return run tag @s remove hdv.ouvert", "function hdv:activer"])
f("hdv:discret/rendre", ["scoreboard players set #discret hdv.var 0", f"execute if score #avant hdv.var matches 1 run gamerule {REGLE} true"])
f("hdv:tick", [
    "execute as @a unless score @s hdv.id matches 1.. run function hdv:joueur/nouveau",
    "execute as @a[scores={hdv.quitte=1..}] run function hdv:joueur/retour",
    "execute as @e[type=minecraft:interaction,tag=hdv.comptoir] if data entity @s interaction at @s run function hdv:marchand/clic",
    "execute as @a[scores={hdv=1..}] at @s run function hdv:clic",
    *[f"execute as @a[scores={{hdv.vendre{l}=1..}}] at @s run function hdv:vente/essayer {{l:{l}}}" for l in LOTS],
    "scoreboard players add #horloge hdv.var 1",
    "execute if score #horloge hdv.var matches 5.. run function hdv:quart"])
f("hdv:quart", ["# Quatre fois par seconde.", "scoreboard players set #horloge hdv.var 0", "function hdv:marchand/regarder", "execute if score #discret hdv.var matches 1 run function hdv:discret/veiller"])

# ------------------------------------------------------------------------------------------ les données
blocs = lambda d, n: [dict(list(d.items())[k:k + n]) for k in range(0, len(d), n)]
tout = ["data modify storage hdv:objets o set value {}"]
for k, b in enumerate(blocs(O, 150)): f(f"hdv:donnees/objets_{k + 1}", ["data merge storage hdv:objets " + nbt({"o": b})]); tout.append(f"function hdv:donnees/objets_{k + 1}")
lettres = {chr(c): round(P.largeur(chr(c)) * 8) for c in P.cm if chr(c) not in '"\\' and c >= 32}
f("hdv:donnees/divers", ["data modify storage hdv:objets w set value " + nbt(W), "data modify storage hdv:objets p set value " + nbt(Q), "data modify storage hdv:objets l set value " + nbt(lettres),
    "data modify storage hdv:objets e set value " + nbt([sp(n) for n in range(NOM_L + 1)]), "data modify storage hdv:objets h set value " + nbt([sp(n / 8) for n in range(8)])])
f("hdv:donnees/pages", [f"data modify storage hdv:modeles {n} set value {nbt(d)}" for n, d in (("achat", D_ACHAT), ("vente", D_VENTE), ("miennes", D_MIENNES), ("confirmer", D_CONF), ("prix", D_PRIX), ("vendre", [G.vendre(k) for k in range(len(LOTS))]))])
f("hdv:donnees/tout", tout + ["function hdv:donnees/divers", "function hdv:donnees/pages"])

# ------------------------------------------------------------------------------------------ les joueurs
f("hdv:joueur/nouveau", [
    "scoreboard players add #dernier_id hdv.id 1", "scoreboard players operation @s hdv.id = #dernier_id hdv.id", "scoreboard players set @s hdv.quitte 0",
    "execute unless score @s skycoins matches 0.. run scoreboard players operation @s skycoins = #depart hdv.var",
    *[f"scoreboard players set @s hdv.{n} 0" for n in ("cat", "page", "type", "lot", "offre", "accord", "gagne")], "scoreboard players set @s hdv.prix 100"])
f("hdv:joueur/retour", ["# Ce qui s'est vendu pendant son absence.", "scoreboard players set @s hdv.quitte 0", "tag @s remove hdv.ouvert", "execute store result storage hdv:tmp a.j int 1 run scoreboard players get @s hdv.id", "function hdv:joueur/toucher with storage hdv:tmp a"])
f("hdv:joueur/toucher", [
    "$execute unless data storage hdv:joueurs dus.j$(j) run return 0",
    "$execute store result score #g hdv.var run data get storage hdv:joueurs dus.j$(j).s", "$execute store result score #n hdv.var run data get storage hdv:joueurs dus.j$(j).n", "$data remove storage hdv:joueurs dus.j$(j)",
    "function hdv:bourse/ajouter", "scoreboard players operation @s hdv.gagne += #g hdv.var",
    f'tellraw @s ["",{{text:"Hôtel des ventes : ",color:"light_purple"}},{{text:"pendant ton absence, "}},{{score:{{name:"#n",objective:"hdv.var"}}}},{{text:" lot(s) vendu(s). "}},{{text:"+",color:"gold"}},{{score:{{name:"#g",objective:"hdv.var"}},color:"gold"}},{{text:" {MONNAIE}",color:"gold"}}]'])
f("hdv:joueur/nommer", ["# Le pseudo se lit sur un texte affiché : le jeu y écrit le nom du joueur désigné.",
    "tag @s add hdv.nomme", 'summon minecraft:text_display ~ ~ ~ {Tags:["hdv.nom"],view_range:0f,text:{selector:"@a[tag=hdv.nomme,limit=1]"}}',
    'data modify storage hdv:tmp a.n set value "un joueur"', "data modify storage hdv:tmp a.n set from entity @n[type=minecraft:text_display,tag=hdv.nom,distance=..3] text.insertion", "kill @e[type=minecraft:text_display,tag=hdv.nom,distance=..3]", "tag @s remove hdv.nomme"])
f("hdv:bourse/ajouter", ["# Ajoute #g à la bourse du joueur, sans jamais dépasser deux milliards.", "scoreboard players operation @s skycoins += #g hdv.var", "execute if score @s skycoins matches ..-1 run scoreboard players set @s skycoins 2000000000", "execute if score @s skycoins matches 2000000000.. run scoreboard players set @s skycoins 2000000000"])

# ------------------------------------------------------------------------------------------ le marchand
m = R["marchand"]
f("hdv:marchand/premiere_fois", ["data modify storage hdv:marche marchand set value 1", "function hdv:marchand/ville"])
f("hdv:marchand/ville", ["# Pose le marchand sur l'estrade de l'hôtel des ventes. /function hdv:marchand/ville", f"execute in minecraft:overworld run forceload add {int(m['x'])} {int(m['z'])}", "schedule function hdv:marchand/ville_suite 5s"])
f("hdv:marchand/ville_suite", [f"execute in minecraft:overworld positioned {m['x']} {m['y']} {m['z']} rotated {m['orientation']} 0 run function hdv:marchand/poser", f"execute in minecraft:overworld run forceload remove {int(m['x'])} {int(m['z'])}"])
f("hdv:marchand/ici", ["# Déplace le marchand là où tu es, tourné comme toi. /function hdv:marchand/ici", "function hdv:marchand/poser"])
f("hdv:marchand/poser", ["function hdv:marchand/retirer",
    f'summon minecraft:mannequin ~ ~ ~ {{Tags:["hdv.marchand","hdv.corps"],Invulnerable:1b,immovable:1b,Silent:1b,hide_description:1b,profile:{{texture:"hdv:entity/marchand",model:"wide"}},pose:"standing"}}',
    'summon minecraft:interaction ~ ~-1 ~ {Tags:["hdv.marchand","hdv.comptoir"],width:3.4f,height:3.4f,response:1b}',
    f'summon minecraft:text_display ~ ~2.35 ~ {{Tags:["hdv.marchand"],billboard:"center",view_range:.5f,background:0,shadow:1b,line_width:240,text:[{{text:"{m["nom"]}\\n",color:"#FFC4DA",bold:true}},{{text:"Clic droit : hôtel des ventes",color:"#FFE8A0"}}],transformation:{{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[.8f,.8f,.8f],right_rotation:[0f,0f,0f,1f]}}}}',
    "execute rotated ~ 0 as @e[type=minecraft:mannequin,tag=hdv.corps,distance=..1] run tp @s ~ ~ ~ ~ 0", "data modify storage hdv:marche marchand set value 1"])
f("hdv:marchand/retirer", ["# Retire tous les marchands chargés. Les ventes ne bougent pas.", "kill @e[tag=hdv.marchand]"])
f("hdv:marchand/regarder", ["execute as @e[type=minecraft:mannequin,tag=hdv.corps] at @s if entity @p[distance=..7,gamemode=!spectator] run rotate @s facing entity @p eyes"])
f("hdv:marchand/clic", ["data modify storage hdv:tmp u set from entity @s interaction.player", "data remove entity @s interaction", "execute as @a[distance=..12] at @s run function hdv:marchand/est_ce_lui"])
f("hdv:marchand/est_ce_lui", ["data modify storage hdv:tmp v set from storage hdv:tmp u", f"execute store success score {S_('#d')} run data modify storage hdv:tmp v set from entity @s UUID", f"execute if score {S_('#d')} matches 0 run function hdv:ouvrir"])

# ------------------------------------------------------------------------------------------ ouvrir, naviguer
f("hdv:activer", ["scoreboard players enable @s hdv", *[f"scoreboard players enable @s hdv.vendre{l}" for l in LOTS]])
f("hdv:ouvrir", ["execute unless score @s hdv.id matches 1.. run function hdv:joueur/nouveau", *[f"scoreboard players set @s {n} 0" for n in ("hdv", "hdv.cat", "hdv.page", "hdv.type", *[f"hdv.vendre{l}" for l in LOTS])],
    "scoreboard players set #m hdv.var 0", "function hdv:activer", "function hdv:discret/couper", "playsound minecraft:item.book.page_turn master @s ~ ~ ~ .7 1", "function hdv:page/achat"])
f("hdv:clic", ["# Un bouton de la fenêtre vient d'être pressé. Il faut être devant le marchand : la commande /trigger ne suffit pas.",
    f"scoreboard players operation {S_('#c')} = @s hdv", "scoreboard players set @s hdv 0", "scoreboard players set #m hdv.var 0",
    f"execute unless entity @e[type=minecraft:interaction,tag=hdv.comptoir,distance=..{R['distance_du_comptoir']}] run return run function hdv:trop_loin", "function hdv:activer", "function hdv:discret/couper",
    *[f"execute if score {S_('#c')} matches {n} run return run {a}" for n, a in (
        (1, "function hdv:page/achat_accueil"), (2, "function hdv:page/vente"), (3, "function hdv:page/miennes_accueil"), (4, "function hdv:page/achat_suite"), (5, "function hdv:page/miennes_suite"), (9, "function hdv:fermer"),
        (21, f"function hdv:achat/choisir {{l:{LOTS[0]}}}"), (22, f"function hdv:achat/choisir {{l:{LOTS[1]}}}"), (23, f"function hdv:achat/choisir {{l:{LOTS[2]}}}"), (30, "function hdv:achat/conclure"))],
    f"execute if score {S_('#c')} matches 10..16 run return run function hdv:page/categorie", f"execute if score {S_('#c')} matches 100..135 run return run function hdv:vente/choisir",
    f"execute if score {S_('#c')} matches 1000000..499999999 run return run function hdv:page/type", f"execute if score {S_('#c')} matches 500000000.. run function hdv:retrait/demander"])
f("hdv:fermer", ["dialog clear @s", "tag @s remove hdv.ouvert"])
f("hdv:trop_loin", ["function hdv:fermer", 'tellraw @s {text:"Il faut être devant le marchand de l\'hôtel des ventes.",color:"gray"}'])
f("hdv:montrer", ["$dialog show @s $(d)"])
f("hdv:bruit/oui", ["playsound minecraft:entity.experience_orb.pickup master @s ~ ~ ~ .6 1.1", "playsound minecraft:block.amethyst_block.chime master @s ~ ~ ~ .8 1.3"])
f("hdv:bruit/non", ["playsound minecraft:block.note_block.bass master @s ~ ~ ~ .7 .7"])

# L'en-tête : le message (#m) et la bourse.
place_msg = lambda t: t + sp(300 - P.largeur(t))
f("hdv:page/entete", [f"scoreboard players operation {S_('#p')} = @s skycoins", "function hdv:texte/nombre", f"data modify storage hdv:tmp {HDR}[{IB}].text set from storage hdv:tmp z.gp",
    *[f"execute if score #m hdv.var matches {n} run data modify storage hdv:tmp {HDR}[1] set value {nbt({'text': place_msg(t), 'color': c})}" for n, (t, c) in MESSAGES.items()]])
f("hdv:page/petite_entete", [f"scoreboard players operation {S_('#p')} = @s skycoins", "function hdv:texte/nombre", "function hdv:page/petite_bourse with storage hdv:tmp z",
    *[f"execute if score #m hdv.var matches {n} run data modify storage hdv:tmp {HDR}[3] set value {nbt({'text': t, 'color': c})}" for n, (t, c) in MESSAGES.items()]])
f("hdv:page/petite_bourse", [f"$data modify storage hdv:tmp {HDR}[3] set value " + nbt(dans("Ta bourse : $(p) " + MONNAIE, color=OR_T))])

# ------------------------------------------------------------------------------------------ écrire un nombre : 1250000 -> « 1 250 000 »
chiffre = P.largeur("0"); largeur_nb = lambda n: chiffre * n + 2 * ((n - 1) // 3)
f("hdv:texte/nombre", ["# Entrée : #p. Sortie dans hdv:tmp z : p (le nombre), g (de quoi l'aligner à droite sur 60), gp (les deux).",
    f"scoreboard players operation {S_('#t0')} = {S_('#p')}", "data modify storage hdv:tmp z set value {a:0,b:0,c:0,e:0,yb:\"\",yc:\"\",ye:\"\",p:\"0\",g:\"\"}",
    *[l for k, n in enumerate("ecba") for l in (f"scoreboard players operation {S_('#t1')} = {S_('#t0')}", f"scoreboard players operation {S_('#t1')} %= #1000 hdv.var", f"execute store result storage hdv:tmp z.{n} int 1 run scoreboard players get {S_('#t1')}",
        *([f'execute if score {S_("#t1")} matches ..9 run data modify storage hdv:tmp z.y{n} set value "00"', f'execute if score {S_("#t1")} matches 10..99 run data modify storage hdv:tmp z.y{n} set value "0"'] if n != "a" else []), f"scoreboard players operation {S_('#t0')} /= #1000 hdv.var")],
    f"execute if score {S_('#p')} matches ..999 run function hdv:texte/nombre_1 with storage hdv:tmp z", f"execute if score {S_('#p')} matches 1000..999999 run function hdv:texte/nombre_2 with storage hdv:tmp z",
    f"execute if score {S_('#p')} matches 1000000..999999999 run function hdv:texte/nombre_3 with storage hdv:tmp z", f"execute if score {S_('#p')} matches 1000000000.. run function hdv:texte/nombre_4 with storage hdv:tmp z",
    *[f"execute if score {S_('#p')} matches {10 ** (n - 1) if n > 1 else 0}..{10 ** n - 1 if n < 10 else ''} run data modify storage hdv:tmp z.g set value {nbt(sp(60 - largeur_nb(n)))}" for n in range(1, 11)], "function hdv:texte/coller with storage hdv:tmp z"])
f("hdv:texte/nombre_1", ['$data modify storage hdv:tmp z.p set value "$(e)"']); f("hdv:texte/nombre_2", ['$data modify storage hdv:tmp z.p set value "$(c) $(ye)$(e)"'])
f("hdv:texte/nombre_3", ['$data modify storage hdv:tmp z.p set value "$(b) $(yc)$(c) $(ye)$(e)"']); f("hdv:texte/nombre_4", ['$data modify storage hdv:tmp z.p set value "$(a) $(yb)$(b) $(yc)$(c) $(ye)$(e)"'])
f("hdv:texte/coller", ['$data modify storage hdv:tmp z.gp set value "$(g)$(p)"'])

# ------------------------------------------------------------------------------------------ la fiche d'un objet : nom, icône, catégorie
f("hdv:objet/fiche", ["# Entrée : hdv:tmp c.objet {id,components}. Sortie : hdv:tmp f {n,m,i,k,q,c}.", "data remove storage hdv:tmp f", "function hdv:objet/fiche_id with storage hdv:tmp c.objet",
    "execute unless data storage hdv:tmp f.n run data modify storage hdv:tmp f set value " + nbt({"n": "Objet inconnu", "m": sp(NOM_L - P.largeur("Objet inconnu")), "i": sp(18), "c": 5}),
    'execute unless data storage hdv:tmp f.k run data modify storage hdv:tmp f.k set value "white"', f'data modify storage hdv:tmp f.q set value "{BRUN}"',
    'execute unless data storage hdv:tmp c.objet.components run return 0',
    'execute if data storage hdv:tmp c.objet.components."minecraft:enchantments" run data modify storage hdv:tmp f.q set value "#8038A8"',
    'execute if data storage hdv:tmp c.objet.components."minecraft:potion_contents".potion run function hdv:objet/potion', 'execute if data storage hdv:tmp c.objet.components."minecraft:item_model" run function hdv:objet/modele',
    "data remove storage hdv:tmp s", *[f'data modify storage hdv:tmp s set string storage hdv:tmp c.objet.components."minecraft:{k}"{s}' for k in ("item_name", "custom_name") for s in ("", ".text")],
    "execute if data storage hdv:tmp s run function hdv:objet/nom_libre"])
f("hdv:objet/fiche_id", ['$data modify storage hdv:tmp f set from storage hdv:objets o."$(id)"'])
f("hdv:objet/potion", ["data modify storage hdv:tmp z set value {}", "data modify storage hdv:tmp z.a set from storage hdv:tmp c.objet.id", 'data modify storage hdv:tmp z.b set from storage hdv:tmp c.objet.components."minecraft:potion_contents".potion', "function hdv:objet/potion_cle with storage hdv:tmp z"])
f("hdv:objet/potion_cle", ['$data modify storage hdv:tmp f merge from storage hdv:objets p."$(a)$(b)"'])
f("hdv:objet/modele", ["data modify storage hdv:tmp z set value {}", 'data modify storage hdv:tmp z.a set from storage hdv:tmp c.objet.components."minecraft:item_model"', "function hdv:objet/modele_cle with storage hdv:tmp z"])
f("hdv:objet/modele_cle", ['$execute unless data storage hdv:objets w."$(a)" run return 0', '$data modify storage hdv:tmp f.i set from storage hdv:objets w."$(a)".i', 'data modify storage hdv:tmp f.k set value "white"', "data modify storage hdv:tmp f.c set value 1", 'data modify storage hdv:tmp f.q set value "#A83868"'])
f("hdv:objet/nom_libre", ["# Un nom écrit à la main : on mesure ses lettres une à une pour l'aligner, et on le coupe s'il est trop long.", 'data modify storage hdv:tmp z set value {r:""}', f"scoreboard players set {S_('#w')} 0", f"execute store result score {S_('#n')} run data get storage hdv:tmp s", "function hdv:objet/lettre",
    f"execute if score {S_('#w')} matches ..0 run return 0", f"scoreboard players set {S_('#r')} {NOM_L * 8}", f"scoreboard players operation {S_('#r')} -= {S_('#w')}", f"scoreboard players operation {S_('#x')} = {S_('#r')}", f"scoreboard players operation {S_('#x')} %= #8 hdv.var", f"scoreboard players operation {S_('#r')} /= #8 hdv.var",
    f"execute store result storage hdv:tmp z.a int 1 run scoreboard players get {S_('#r')}", f"execute store result storage hdv:tmp z.b int 1 run scoreboard players get {S_('#x')}", "function hdv:objet/marge with storage hdv:tmp z", "function hdv:objet/marge_coller with storage hdv:tmp z", "data modify storage hdv:tmp f.n set from storage hdv:tmp z.r"])
f("hdv:objet/lettre", [f"execute if score {S_('#n')} matches ..0 run return 0", f"execute if score {S_('#w')} matches {(PLACE - 9) * 8}.. run return run function hdv:objet/points with storage hdv:tmp z",
    "data modify storage hdv:tmp z.c set string storage hdv:tmp s 0 1", "data modify storage hdv:tmp s set string storage hdv:tmp s 1", f"scoreboard players remove {S_('#n')} 1", f"scoreboard players set {S_('#x')} 0",
    "function hdv:objet/mesurer with storage hdv:tmp z", f"execute if score {S_('#x')} matches 1.. run function hdv:objet/ajouter with storage hdv:tmp z", f"scoreboard players operation {S_('#w')} += {S_('#x')}", "function hdv:objet/lettre"])
f("hdv:objet/mesurer", [f'$execute if data storage hdv:objets l."$(c)" store result score {S_("#x")} run data get storage hdv:objets l."$(c)"'])
f("hdv:objet/ajouter", ['$data modify storage hdv:tmp z.r set value "$(r)$(c)"']); f("hdv:objet/points", ['$data modify storage hdv:tmp z.r set value "$(r)…"', f"scoreboard players add {S_('#w')} {lettres['…']}"])
f("hdv:objet/marge", ["$data modify storage hdv:tmp z.d set from storage hdv:objets e[$(a)]", "$data modify storage hdv:tmp z.e set from storage hdv:objets h[$(b)]"]); f("hdv:objet/marge_coller", ['$data modify storage hdv:tmp f.m set value "$(d)$(e)"'])
f("hdv:objet/place", ["# Renvoie 1 s'il reste une case libre dans l'inventaire.", *[f"execute unless items entity @s container.{k} * run return 1" for k in range(36)], "return 0"])
f("hdv:objet/donner", ["# Range l'objet de hdv:tmp don dans la première case libre.", 'summon minecraft:item_display ~ ~ ~ {Tags:["hdv.main"],view_range:0f}', "data modify entity @n[type=minecraft:item_display,tag=hdv.main] item set from storage hdv:tmp don", "function hdv:objet/ranger", "kill @e[type=minecraft:item_display,tag=hdv.main]"])
f("hdv:objet/ranger", [f"execute unless items entity @s container.{k} * run return run item replace entity @s container.{k} from entity @n[type=minecraft:item_display,tag=hdv.main] contents" for k in range(36)])

# ------------------------------------------------------------------------------------------ page « Acheter »
f("hdv:page/achat_accueil", ["scoreboard players set @s hdv.page 0", "function hdv:page/achat"])
f("hdv:page/achat_suite", ["scoreboard players add @s hdv.page 1", "function hdv:page/achat"])
f("hdv:page/categorie", ["# Cliquer sur la catégorie déjà choisie la retire.", f"scoreboard players remove {S_('#c')} 10", "scoreboard players set @s hdv.page 0", f"execute if score {S_('#c')} = @s hdv.cat run scoreboard players set {S_('#c')} 0", f"scoreboard players operation @s hdv.cat = {S_('#c')}", "function hdv:page/achat"])
f("hdv:page/type", [f"scoreboard players remove {S_('#c')} 1000000", f"scoreboard players operation @s hdv.type = {S_('#c')}", "function hdv:page/achat"])
f("hdv:page/achat", ["data modify storage hdv:tmp d set from storage hdv:modeles achat", "function hdv:page/entete",
    *[f"execute if score @s hdv.cat matches {k + 1} run data modify storage hdv:tmp d.actions[{3 * k}].label.extra[0] set value {nbt(sp(-4) + C['cat_s'] + sp(3 - 80))}" for k in range(6)],
    "data modify storage hdv:tmp l set value []", "execute if score @s hdv.cat matches 0 run data modify storage hdv:tmp l set from storage hdv:marche types",
    *[f"execute if score @s hdv.cat matches {k} run data modify storage hdv:tmp l append from storage hdv:marche types[{{c:{k}}}]" for k in range(1, 7)],
    f"execute store result score {S_('#n')} run data get storage hdv:tmp l", "function hdv:page/feuilleter",
    *[f"execute if score {S_('#pages')} matches 2.. run function hdv:page/achat_pied with storage hdv:tmp a"],
    *[l for r in range(6) for l in (f"execute store result storage hdv:tmp a.n int 1 run scoreboard players get {S_('#i')}", f"data modify storage hdv:tmp a.b set value {3 * r + 1}", "function hdv:page/achat_ligne with storage hdv:tmp a", f"scoreboard players add {S_('#i')} 1")],
    f"execute if score {S_('#n')} matches 0 run data modify storage hdv:tmp d.actions[1].label set value {etiquette([(0, C['ligne_v'], 196), G.milieu(196, 'Rien à vendre ici pour le moment.', BRUN_C)], 196)}",
    "execute if score @s hdv.type matches 1.. run function hdv:page/lots", "function hdv:montrer with storage hdv:tmp"])
f("hdv:page/feuilleter", ["# #n lignes en tout : calcule #pages, corrige la page du joueur, et met dans #i la première ligne à montrer.",
    f"scoreboard players operation {S_('#pages')} = {S_('#n')}", f"scoreboard players add {S_('#pages')} 5", f"scoreboard players operation {S_('#pages')} /= #6 hdv.var", f"execute if score {S_('#pages')} matches ..0 run scoreboard players set {S_('#pages')} 1",
    f"execute if score @s hdv.page >= {S_('#pages')} run scoreboard players set @s hdv.page 0", f"scoreboard players operation {S_('#i')} = @s hdv.page", f"scoreboard players operation {S_('#i')} *= #6 hdv.var",
    "data modify storage hdv:tmp a set value {}", f"execute store result storage hdv:tmp a.y int 1 run scoreboard players get {S_('#pages')}", f"scoreboard players operation {S_('#x')} = @s hdv.page", f"scoreboard players add {S_('#x')} 1", f"execute store result storage hdv:tmp a.x int 1 run scoreboard players get {S_('#x')}"])


def pied_page(code):        # « Page 2 / 5 » : largeur inconnue, donc écrit après le dessin et suivi d'une correction moyenne
    l = P.largeur("Page 1 / 3")
    return nbt({"label": G.base(G.seg(196, (0, C["pied_m"], 196), ((196 - l) / 2, {"text": "Page $(x) / $(y)", "color": CREME, "font": "hdv:pied"}, l))), "width": 196, "tooltip": "Page suivante", "action": {"type": "minecraft:run_command", "command": f"trigger hdv set {code}"}})


f("hdv:page/achat_pied", ["$data modify storage hdv:tmp d.actions[19] set value " + pied_page(4)])


def remplir(segs, w):
    """Comme seg, mais les morceaux $(…) avancent d'une largeur connue seulement une fois mis bout à bout : le nom avec sa marge, le prix avec la sienne."""
    return G.base(G.seg(w, *segs))


f("hdv:page/achat_ligne", ["$execute unless data storage hdv:tmp l[$(n)] run return 0", "$data modify storage hdv:tmp x set from storage hdv:tmp l[$(n)]", "$data modify storage hdv:tmp x.b set value $(b)",
    f"execute store result score {S_('#p')} run data get storage hdv:tmp x.u", "function hdv:texte/nombre", "data modify storage hdv:tmp x.p set from storage hdv:tmp z.p", "data modify storage hdv:tmp x.g set from storage hdv:tmp z.g",
    f"execute store result score {S_('#x')} run data get storage hdv:tmp x.t", f"execute if score {S_('#x')} = @s hdv.type run return run function hdv:page/achat_ligne_choisie with storage hdv:tmp x", "function hdv:page/achat_ligne_simple with storage hdv:tmp x"])
for n, c in (("simple", "ligne"), ("choisie", "ligne_s")):
    segs = [(0, C[c], 196), (3, {"text": "$(i)", "font": "hdv:icones", "color": "$(k)"}, 18), (24, {"text": "$(n)", "color": "$(q)"}, 0), (24, "$(m)", NOM_L), (120, "$(g)", 0), (120, {"text": "$(p)", "color": PRIX}, 60), (183, G.piece, 10)]
    f(f"hdv:page/achat_ligne_{n}", ["$data modify storage hdv:tmp d.actions[$(b)] set value " + nbt({"label": remplir(segs, 196), "width": 196, "tooltip": "Prix le plus bas à l'unité. Clique pour voir les lots.", "action": {"type": "minecraft:run_command", "command": "trigger hdv set $(v)"}})])

# la colonne de droite : les lots de l'objet choisi
f("hdv:page/lots", ["execute store result storage hdv:tmp a.t int 1 run scoreboard players get @s hdv.type", "data remove storage hdv:tmp y", "function hdv:page/lots_lire with storage hdv:tmp a", "execute unless data storage hdv:tmp y run return 0",
    *[l for k, q in enumerate(LOTS) for l in (f"data modify storage hdv:tmp d.actions[{3 * (k + 1) + 2}] set value {nbt(G.bouton(80, [(0, C['lot_v'], 80), (7, G.t(f'×{q}', PALE), G.lg(f'×{q}')), (68 - G.lg('—'), G.t('—', PALE), G.lg('—'))]))}",
        f"execute if data storage hdv:tmp y.p{q}[0] run function hdv:page/lot_{q}")],
    f"execute if data storage hdv:tmp y.cours run function hdv:page/cours"])
f("hdv:page/lots_lire", ["$data modify storage hdv:tmp y set from storage hdv:marche types[{t:$(t)}]", "execute unless data storage hdv:tmp y.objet.components run function hdv:page/lire_cours with storage hdv:tmp y.objet"])
f("hdv:page/lire_cours", ['$data modify storage hdv:tmp y.cours set from storage hdv:marche cours."$(id)"'])
for k, q in enumerate(LOTS):
    f(f"hdv:page/lot_{q}", [f"execute store result score {S_('#p')} run data get storage hdv:tmp y.p{q}[0].p", "function hdv:texte/nombre", f"function hdv:page/lot_{q}_poser with storage hdv:tmp z"])
    segs = [(0, C["lot"], 80), (7, G.t(f"×{q}", "#1E3A0C"), G.lg(f"×{q}")), (7, "$(g)", 0), (7, {"text": "$(p)", "color": "#1E3A0C"}, 60), (68, G.piece, 10)]
    f(f"hdv:page/lot_{q}_poser", [f"$data modify storage hdv:tmp d.actions[{3 * (k + 1) + 2}] set value " + nbt({"label": remplir(segs, 80), "width": 80, "tooltip": f"Acheter un lot de {q}", "action": {"type": "minecraft:run_command", "command": f"trigger hdv set {21 + k}"}})])
f("hdv:page/cours", [f"execute store result score {S_('#p')} run data get storage hdv:tmp y.cours", "function hdv:texte/nombre", f"data modify storage hdv:tmp d.actions[14] set value {nbt(G.bouton(80, [(0, C['nu_d'], 80), G.milieu(80, 'Prix moyen ×1 :', BRUN_C)]))}", "function hdv:page/cours_poser with storage hdv:tmp z"])
f("hdv:page/cours_poser", ["$data modify storage hdv:tmp d.actions[17] set value " + nbt({"label": remplir([(0, C["nu_d"], 80), (-8, "$(g)", 0), (-8, {"text": "$(p)", "color": PRIX}, 60), (55, G.piece, 10)], 80), "width": 80})])

# ------------------------------------------------------------------------------------------ acheter
f("hdv:achat/choisir", ["$scoreboard players set @s hdv.lot $(l)", "function hdv:achat/viser", "execute unless data storage hdv:tmp o run return run function hdv:achat/rate", f"execute store result score @s hdv.offre run data get storage hdv:tmp o.o", "execute store result score @s hdv.accord run data get storage hdv:tmp o.p", "function hdv:page/confirmer"])
f("hdv:achat/viser", ["# hdv:tmp o : l'offre la moins chère de ce lot. hdv:tmp y : l'objet.", "data remove storage hdv:tmp o", "data remove storage hdv:tmp y", "data modify storage hdv:tmp a set value {}", "execute store result storage hdv:tmp a.t int 1 run scoreboard players get @s hdv.type", "execute store result storage hdv:tmp a.l int 1 run scoreboard players get @s hdv.lot", "function hdv:achat/viser_lire with storage hdv:tmp a"])
f("hdv:achat/viser_lire", ["$data modify storage hdv:tmp y set from storage hdv:marche types[{t:$(t)}]", "$data modify storage hdv:tmp o set from storage hdv:tmp y.p$(l)[0]"])
f("hdv:achat/rate", ["scoreboard players set #m hdv.var 12", "function hdv:bruit/non", "function hdv:page/achat"])
f("hdv:page/confirmer", ["data modify storage hdv:tmp d set from storage hdv:modeles confirmer", "function hdv:page/petite_entete", "data modify storage hdv:tmp d.body[1].item set from storage hdv:tmp y.objet", "data modify storage hdv:tmp d.body[1].item.count set from storage hdv:tmp a.l",
    f"scoreboard players operation {S_('#p')} = @s hdv.accord", "function hdv:texte/nombre", "data modify storage hdv:tmp y.p set from storage hdv:tmp z.p", "data modify storage hdv:tmp y.l set from storage hdv:tmp a.l", "data modify storage hdv:tmp y.v set from storage hdv:tmp o.n", "function hdv:page/confirmer_texte with storage hdv:tmp y", "function hdv:montrer with storage hdv:tmp"])
f("hdv:page/confirmer_texte", ["$data modify storage hdv:tmp d.body[1].description.contents.extra set value " + nbt([dans("$(n)", color="$(q)"), dans("  ×$(l)", color=BRUN), dans("\nVendu par $(v)", color=BRUN_C), dans("\n$(p) ", color=PRIX), G.piece])])
f("hdv:achat/conclure", ["execute unless score @s hdv.offre matches 1.. run return run function hdv:page/achat", "data modify storage hdv:tmp a set value {}", "execute store result storage hdv:tmp a.t int 1 run scoreboard players get @s hdv.type", "execute store result storage hdv:tmp a.l int 1 run scoreboard players get @s hdv.lot", "execute store result storage hdv:tmp a.o int 1 run scoreboard players get @s hdv.offre", "scoreboard players set @s hdv.offre 0",
    "data remove storage hdv:tmp o", "data remove storage hdv:tmp y", "function hdv:achat/relire with storage hdv:tmp a", "execute unless data storage hdv:tmp o run return run function hdv:achat/rate",
    f"execute store result score {S_('#prix')} run data get storage hdv:tmp o.p", f"execute store result score {S_('#vendeur')} run data get storage hdv:tmp o.v", f"execute unless score {S_('#prix')} = @s hdv.accord run return run function hdv:achat/rate",
    f"execute if score {S_('#vendeur')} = @s hdv.id run return run function hdv:achat/refus {{m:13}}", f"execute if score @s skycoins < {S_('#prix')} run return run function hdv:achat/refus {{m:10}}", f"execute store result score {S_('#libre')} run function hdv:objet/place", f"execute if score {S_('#libre')} matches 0 run return run function hdv:achat/refus {{m:11}}",
    "# Tout est bon : l'offre disparaît, l'argent change de main, l'objet aussi, dans le même instant.", "execute store result storage hdv:tmp a.v int 1 run scoreboard players get #vendeur hdv.var", "function hdv:marche/effacer with storage hdv:tmp a", f"scoreboard players operation @s skycoins -= {S_('#prix')}",
    "data modify storage hdv:tmp don set from storage hdv:tmp y.objet", "data modify storage hdv:tmp don.count set from storage hdv:tmp a.l", "function hdv:objet/donner", "function hdv:achat/payer", "function hdv:marche/cours", "function hdv:marche/noter", "scoreboard players set #m hdv.var 1", "function hdv:bruit/oui", "function hdv:page/achat"])
f("hdv:achat/relire", ["$data modify storage hdv:tmp y set from storage hdv:marche types[{t:$(t)}]", "$data modify storage hdv:tmp o set from storage hdv:tmp y.p$(l)[{o:$(o)}]"])
f("hdv:achat/refus", ["$scoreboard players set #m hdv.var $(m)", "function hdv:bruit/non", "function hdv:page/achat"])
f("hdv:achat/payer", ["# Le vendeur reçoit le prix moins la commission, tout de suite s'il est là, sinon à son retour.", f"scoreboard players operation {S_('#g')} = {S_('#prix')}", f"scoreboard players operation {S_('#g')} *= #commission hdv.var", f"scoreboard players operation {S_('#g')} /= #100 hdv.var", f"scoreboard players operation {S_('#x')} = {S_('#prix')}", f"scoreboard players operation {S_('#x')} -= {S_('#g')}", f"scoreboard players operation {S_('#g')} = {S_('#x')}",
    f"scoreboard players set {S_('#fait')} 0", "tag @s add hdv.acheteur", f"execute as @a if score @s hdv.id = {S_('#vendeur')} run function hdv:achat/payer_present with storage hdv:tmp y", "tag @s remove hdv.acheteur", f"execute if score {S_('#fait')} matches 0 run function hdv:achat/payer_absent with storage hdv:tmp a"])
f("hdv:achat/payer_present", [f"scoreboard players set {S_('#fait')} 1", "function hdv:bourse/ajouter", "scoreboard players operation @s hdv.gagne += #g hdv.var",
    f'$tellraw @s ["",{{text:"Hôtel des ventes : ",color:"light_purple"}},{{selector:"@a[tag=hdv.acheteur,limit=1]"}},{{text:" t\'a acheté $(n) ×"}},{{nbt:"a.l",storage:"hdv:tmp"}},{{text:". "}},{{text:"+",color:"gold"}},{{score:{{name:"#g",objective:"hdv.var"}},color:"gold"}},{{text:" {MONNAIE}",color:"gold"}}]', "execute at @s run playsound minecraft:entity.experience_orb.pickup master @s ~ ~ ~ .5 1.4"])
f("hdv:achat/payer_absent", [f"$execute store result score {S_('#x')} run data get storage hdv:joueurs dus.j$(v).s", f"scoreboard players operation {S_('#x')} += {S_('#g')}", f"$execute store result storage hdv:joueurs dus.j$(v).s int 1 run scoreboard players get {S_('#x')}", f"$execute store result score {S_('#x')} run data get storage hdv:joueurs dus.j$(v).n", f"scoreboard players add {S_('#x')} 1", f"$execute store result storage hdv:joueurs dus.j$(v).n int 1 run scoreboard players get {S_('#x')}"])

# ------------------------------------------------------------------------------------------ le marché : la liste des offres
f("hdv:marche/effacer", ["# Retire l'offre a {t,l,o,v} partout où elle est notée.", "$data remove storage hdv:marche types[{t:$(t)}].p$(l)[{o:$(o)}]", "$data remove storage hdv:marche ventes.j$(v)[{o:$(o)}]", "function hdv:marche/compter with storage hdv:tmp a"])
f("hdv:marche/compter", ["# Le prix le plus bas à l'unité, et le ménage quand il n'y a plus rien.", "$data modify storage hdv:tmp w set from storage hdv:marche types[{t:$(t)}]", f"scoreboard players set {S_('#u')} 2000000000",
    *[l for q in LOTS for l in (f"scoreboard players set {S_('#x')} 2000000000", f"execute if data storage hdv:tmp w.p{q}[0] store result score {S_('#x')} run data get storage hdv:tmp w.p{q}[0].p", *([f"execute if data storage hdv:tmp w.p{q}[0] run scoreboard players add {S_('#x')} {q - 1}", f"execute if data storage hdv:tmp w.p{q}[0] run scoreboard players operation {S_('#x')} /= #{q} hdv.var"] if q > 1 else []), f"execute if score {S_('#x')} < {S_('#u')} run scoreboard players operation {S_('#u')} = {S_('#x')}")],
    f"$execute if score {S_('#u')} matches 2000000000 run return run data remove storage hdv:marche types[{{t:$(t)}}]", f"$execute store result storage hdv:marche types[{{t:$(t)}}].u int 1 run scoreboard players get {S_('#u')}"])
f("hdv:marche/cours", ["# Le prix moyen à la pièce, pour les objets ordinaires seulement.", "execute if data storage hdv:tmp y.objet.components run return 0", f"scoreboard players operation {S_('#u')} = {S_('#prix')}", "scoreboard players operation #u hdv.var /= @s hdv.lot", f"execute if score {S_('#u')} matches ..0 run scoreboard players set {S_('#u')} 1", "function hdv:marche/cours_ecrire with storage hdv:tmp y.objet"])
f("hdv:marche/cours_ecrire", [f"scoreboard players set {S_('#x')} 0", f'$execute store result score {S_("#x")} run data get storage hdv:marche cours."$(id)"', f"execute if score {S_('#x')} matches 1.. run function hdv:marche/moyenne", f'$execute store result storage hdv:marche cours."$(id)" int 1 run scoreboard players get {S_("#u")}'])
f("hdv:marche/moyenne", [f"scoreboard players operation {S_('#u')} += {S_('#x')}", f"scoreboard players operation {S_('#u')} += {S_('#x')}", f"scoreboard players operation {S_('#u')} += {S_('#x')}", f"scoreboard players add {S_('#u')} 2", f"scoreboard players operation {S_('#u')} /= #4 hdv.var"])
f("hdv:marche/noter", ["# Le journal des 100 dernières ventes, pour départager une dispute : /data get storage hdv:journal ventes", "data modify storage hdv:tmp b set value {}", "function hdv:joueur/nommer", "data modify storage hdv:tmp b.acheteur set from storage hdv:tmp a.n", "data modify storage hdv:tmp b.vendeur set from storage hdv:tmp o.n", "data modify storage hdv:tmp b.objet set from storage hdv:tmp y.n", "data modify storage hdv:tmp b.lot set from storage hdv:tmp a.l", "data modify storage hdv:tmp b.prix set from storage hdv:tmp o.p",
    "execute unless data storage hdv:journal ventes run data modify storage hdv:journal ventes set value []", "data modify storage hdv:journal ventes prepend from storage hdv:tmp b", "data remove storage hdv:journal ventes[100]"])
f("hdv:marche/type", ["# Cherche l'objet c.objet dans le marché, exactement le même (enchantements, usure, nom). Le crée s'il est nouveau. Sortie : #t.", f"scoreboard players set {S_('#t')} 0", "data modify storage hdv:tmp k set value []", "function hdv:marche/meme_id with storage hdv:tmp c.objet", "function hdv:marche/comparer", f"execute if score {S_('#t')} matches 0 run function hdv:marche/nouveau_type"])
f("hdv:marche/meme_id", ['$data modify storage hdv:tmp k append from storage hdv:marche types[{objet:{id:"$(id)"}}]'])
f("hdv:marche/comparer", ["execute unless data storage hdv:tmp k[0] run return 0", "data modify storage hdv:tmp e set from storage hdv:tmp k[0].objet", f"execute store success score {S_('#d')} run data modify storage hdv:tmp e set from storage hdv:tmp c.objet", f"execute if score {S_('#d')} matches 0 run return run execute store result score {S_('#t')} run data get storage hdv:tmp k[0].t", "data remove storage hdv:tmp k[0]", "function hdv:marche/comparer"])
f("hdv:marche/nouveau_type", ["function hdv:objet/fiche", "scoreboard players add #types hdv.id 1", f"scoreboard players operation {S_('#t')} = #types hdv.id", "data modify storage hdv:tmp f.objet set from storage hdv:tmp c.objet", f"execute store result storage hdv:tmp f.t int 1 run scoreboard players get {S_('#t')}", f"scoreboard players operation {S_('#x')} = {S_('#t')}", f"scoreboard players add {S_('#x')} 1000000", f"execute store result storage hdv:tmp f.v int 1 run scoreboard players get {S_('#x')}", *[f"data modify storage hdv:tmp f.p{q} set value []" for q in LOTS], "data modify storage hdv:marche types prepend from storage hdv:tmp f"])

# ------------------------------------------------------------------------------------------ page « Vendre »
f("hdv:page/vente", ["data modify storage hdv:tmp d set from storage hdv:modeles vente", "function hdv:page/entete", "function hdv:page/nb_ventes", "function hdv:page/vente_nb", "data modify storage hdv:tmp l set value []", "data modify storage hdv:tmp l set from entity @s Inventory", "function hdv:page/vente_case", "function hdv:montrer with storage hdv:tmp"])
f("hdv:page/nb_ventes", ["data modify storage hdv:tmp a set value {n:0}", "execute store result storage hdv:tmp a.j int 1 run scoreboard players get @s hdv.id", "execute store result storage hdv:tmp a.x int 1 run scoreboard players get #maximum hdv.var", "function hdv:page/nb_ventes_lire with storage hdv:tmp a", f"execute store result storage hdv:tmp a.n int 1 run scoreboard players get {S_('#v')}"])
f("hdv:page/nb_ventes_lire", [f"scoreboard players set {S_('#v')} 0", f"$execute if data storage hdv:marche ventes.j$(j) store result score {S_('#v')} run data get storage hdv:marche ventes.j$(j)"])
def compteur(page, case, couv):
    """« 3 / 20 », centré : la place dépend du nombre de chiffres."""
    f(f"hdv:page/{page}_nb", [f"execute if score {S_('#v')} matches ..9 run return run function hdv:page/{page}_nb_1 with storage hdv:tmp a", f"function hdv:page/{page}_nb_2 with storage hdv:tmp a"])
    for k, modele in ((1, "8"), (2, "88")):
        l = G.lg(f"{modele} / {R['ventes_max_par_joueur']}")
        f(f"hdv:page/{page}_nb_{k}", [f"$data modify storage hdv:tmp d.actions[{case}].label set value " + nbt(G.base(G.seg(80, (0, couv, 80), ((80 - l) / 2, G.t("$(n) / $(x)"), l))))])
compteur("vente", 54, C["nu_d"])
f("hdv:page/vente_case", ["# Une case après l'autre, jusqu'à la fin de l'inventaire.", "execute unless data storage hdv:tmp l[0] run return 0", f"scoreboard players set {S_('#s')} -1", f"execute store result score {S_('#s')} run data get storage hdv:tmp l[0].Slot", f"execute if score {S_('#s')} matches 0..35 run function hdv:page/vente_objet", "data remove storage hdv:tmp l[0]", "function hdv:page/vente_case"])
# La fiche des affinités (portalrush-affinites) occupe une case de l'inventaire : elle ne se vend pas.
FICHE = 'components."minecraft:custom_data"{affinites_fiche:1b}'
MAROTTE = FICHE.replace('affinites_fiche', 'carnaval_marotte')   # l'objet lié du carnaval ne se vend pas non plus
POCHE = FICHE.replace('affinites_fiche', 'iles_poche')   # l'Île de poche (îles personnelles) non plus
f("hdv:page/vente_objet", [f"execute if data storage hdv:tmp l[0].{FICHE} run return 0", f"execute if data storage hdv:tmp l[0].{MAROTTE} run return 0", f"execute if data storage hdv:tmp l[0].{POCHE} run return 0", "data modify storage hdv:tmp c set value {}", "data modify storage hdv:tmp c.objet set from storage hdv:tmp l[0]", "data remove storage hdv:tmp c.objet.Slot", "data remove storage hdv:tmp c.objet.count", "function hdv:objet/fiche", f"execute store result score {S_('#n')} run data get storage hdv:tmp l[0].count", f"execute store result storage hdv:tmp f.a int 1 run scoreboard players get {S_('#n')}",
    f"scoreboard players operation {S_('#x')} = {S_('#s')}", f"scoreboard players add {S_('#x')} 100", f"execute store result storage hdv:tmp f.v int 1 run scoreboard players get {S_('#x')}",
    f"execute if score {S_('#s')} matches 0..8 run scoreboard players add {S_('#s')} 45", f"execute if score {S_('#s')} matches 9..17 run scoreboard players add {S_('#s')} 203", f"execute if score {S_('#s')} matches 18..26 run scoreboard players add {S_('#s')} 205", f"execute if score {S_('#s')} matches 27..35 run scoreboard players add {S_('#s')} 207", f"execute if score {S_('#s')} matches 200.. run scoreboard players remove {S_('#s')} 200",
    f"execute store result storage hdv:tmp f.b int 1 run scoreboard players get {S_('#s')}", *[f"execute if score {S_('#n')} matches {a} run return run function hdv:page/vente_poser_{b} with storage hdv:tmp f" for a, b in (("1", 1), ("2..9", 2), ("10..", 3))]])
for k in (1, 2, 3):
    l = 5 * (k - 1); segs = [(0, C["case"], 20), (2, {"text": "$(i)", "font": "hdv:icones", "color": "$(k)"}, 18)]
    if k > 1: segs.append((20 - l, {"text": "$(a)", "font": "hdv:compte"}, l))
    f(f"hdv:page/vente_poser_{k}", ["$data modify storage hdv:tmp d.actions[$(b)] set value " + nbt({"label": G.base(G.seg(20, *segs)), "width": 20, "tooltip": {"text": "$(n)"}, "action": {"type": "minecraft:run_command", "command": "trigger hdv set $(v)"}})])

# ------------------------------------------------------------------------------------------ vendre : choisir le prix
f("hdv:vente/choisir", [f"scoreboard players remove {S_('#c')} 100", "data modify storage hdv:tmp a set value {}", f"execute store result storage hdv:tmp a.s int 1 run scoreboard players get {S_('#c')}", "execute store result storage hdv:tmp a.j int 1 run scoreboard players get @s hdv.id", "function hdv:vente/lire with storage hdv:tmp a", "execute unless data storage hdv:tmp b run return run function hdv:vente/refus {m:15}",
    "data modify storage hdv:tmp c set value {}", "data modify storage hdv:tmp c.objet set from storage hdv:tmp b", "data remove storage hdv:tmp c.objet.Slot", "data remove storage hdv:tmp c.objet.count", "data modify storage hdv:tmp c.s set from storage hdv:tmp a.s", "function hdv:vente/retenir with storage hdv:tmp a", "function hdv:page/prix"])
f("hdv:vente/lire", ["data remove storage hdv:tmp b", "$data modify storage hdv:tmp b set from entity @s Inventory[{Slot:$(s)b}]", f"execute if data storage hdv:tmp b.{FICHE} run data remove storage hdv:tmp b", f"execute if data storage hdv:tmp b.{MAROTTE} run data remove storage hdv:tmp b", f"execute if data storage hdv:tmp b.{POCHE} run data remove storage hdv:tmp b"]); f("hdv:vente/retenir", ["$data modify storage hdv:joueurs choix.j$(j) set from storage hdv:tmp c"])
f("hdv:vente/refus", ["$scoreboard players set #m hdv.var $(m)", "function hdv:bruit/non", "function hdv:page/vente"])
f("hdv:page/prix", ["# Entrée : hdv:tmp b (la pile dans l'inventaire) et c.objet.", "function hdv:objet/fiche", "data modify storage hdv:tmp d set from storage hdv:modeles prix", "function hdv:page/petite_entete", "data modify storage hdv:tmp d.body[1].item set from storage hdv:tmp b", "data remove storage hdv:tmp d.body[1].item.Slot", f"execute store result score {S_('#n')} run data get storage hdv:tmp b.count",
    *[f"execute if score {S_('#n')} matches {q}.. run data modify storage hdv:tmp d.actions[{k}] set from storage hdv:modeles vendre[{k}]" for k, q in enumerate(LOTS)], "data modify storage hdv:tmp f.a set from storage hdv:tmp b.count", "data modify storage hdv:tmp f.x set value \"—\"",
    "# Ce que les autres demandent en ce moment.", f"scoreboard players set {S_('#t')} 0", "data modify storage hdv:tmp k set value []", "function hdv:marche/meme_id with storage hdv:tmp c.objet", "function hdv:marche/comparer", *[f'data modify storage hdv:tmp f.p{q} set value "—"' for q in LOTS], f"execute if score {S_('#t')} matches 1.. run function hdv:page/prix_actuels", "function hdv:page/prix_texte with storage hdv:tmp f",
    "execute store result storage hdv:tmp a.p int 1 run scoreboard players get @s hdv.prix", "function hdv:page/prix_depart with storage hdv:tmp a", "function hdv:montrer with storage hdv:tmp"])
f("hdv:page/prix_actuels", ["# comparer s'est arrêté sur le bon objet : k[0].", "data modify storage hdv:tmp y set from storage hdv:tmp k[0]", *[l for q in LOTS for l in (f"execute if data storage hdv:tmp y.p{q}[0] store result score {S_('#p')} run data get storage hdv:tmp y.p{q}[0].p", f"execute if data storage hdv:tmp y.p{q}[0] run function hdv:texte/nombre", f"execute if data storage hdv:tmp y.p{q}[0] run data modify storage hdv:tmp f.p{q} set from storage hdv:tmp z.p")]])
f("hdv:page/prix_texte", ["$data modify storage hdv:tmp d.body[1].description.contents.extra set value " + nbt([dans("$(n)", color="$(q)"), dans("  ×$(a)", color=BRUN), dans("\nLes moins chers en ce moment :\n", color=BRUN_C)] + [y for q in LOTS for y in (dans(("   " if q != LOTS[0] else "") + f"×{q}  ", color=BRUN), dans(f"$(p{q})", color=PRIX))] + [dans(f"\nCommission de {R['commission_pour_cent']} % une fois vendu", color=BRUN_C)])])
f("hdv:page/prix_depart", ['$data modify storage hdv:tmp d.inputs[0].initial set value "$(p)"'])
f("hdv:vente/essayer", ["# Le joueur a écrit un prix et choisi un lot.", f"$scoreboard players operation {S_('#prix')} = @s hdv.vendre$(l)", f"$scoreboard players set {S_('#lot')} $(l)", *[f"scoreboard players set @s hdv.vendre{l} 0" for l in LOTS], "scoreboard players set #m hdv.var 0",
    f"execute unless entity @e[type=minecraft:interaction,tag=hdv.comptoir,distance=..{R['distance_du_comptoir']}] run return run function hdv:trop_loin", "function hdv:activer", f"execute if score {S_('#prix')} matches 10000000.. run return run function hdv:vente/refus {{m:17}}", f"scoreboard players operation @s hdv.prix = {S_('#prix')}",
    "data modify storage hdv:tmp a set value {}", "execute store result storage hdv:tmp a.j int 1 run scoreboard players get @s hdv.id", "data remove storage hdv:tmp c", "function hdv:vente/rappeler with storage hdv:tmp a", "execute unless data storage hdv:tmp c.objet run return run function hdv:page/vente",
    "# La case contient-elle toujours exactement cet objet ?", "data modify storage hdv:tmp a.s set from storage hdv:tmp c.s", "function hdv:vente/lire with storage hdv:tmp a", "execute unless data storage hdv:tmp b run return run function hdv:vente/refus {m:15}", "data modify storage hdv:tmp e set from storage hdv:tmp b", "data remove storage hdv:tmp e.Slot", "data remove storage hdv:tmp e.count", f"execute store success score {S_('#d')} run data modify storage hdv:tmp e set from storage hdv:tmp c.objet", f"execute unless score {S_('#d')} matches 0 run return run function hdv:vente/refus {{m:15}}",
    f"execute store result score {S_('#n')} run data get storage hdv:tmp b.count", f"execute if score {S_('#n')} < {S_('#lot')} run return run function hdv:vente/refus {{m:16}}", "function hdv:page/nb_ventes_lire with storage hdv:tmp a", f"execute if score {S_('#v')} >= #maximum hdv.var run return run function hdv:vente/refus {{m:14}}", "function hdv:vente/conclure",
    "scoreboard players set #m hdv.var 2", "function hdv:bruit/oui", "function hdv:vente/lire with storage hdv:tmp a", "execute unless data storage hdv:tmp b run return run function hdv:page/vente", "data remove storage hdv:tmp e", "data modify storage hdv:tmp e set from storage hdv:tmp b", "data remove storage hdv:tmp e.Slot", "data remove storage hdv:tmp e.count", f"execute store success score {S_('#d')} run data modify storage hdv:tmp e set from storage hdv:tmp c.objet", f"execute unless score {S_('#d')} matches 0 run return run function hdv:page/vente", "function hdv:page/prix"])
f("hdv:vente/rappeler", ["$data modify storage hdv:tmp c set from storage hdv:joueurs choix.j$(j)"])
f("hdv:vente/conclure", ["function hdv:marche/type", "scoreboard players add #offres hdv.id 1", f"execute store result storage hdv:tmp a.t int 1 run scoreboard players get {S_('#t')}", f"execute store result storage hdv:tmp a.l int 1 run scoreboard players get {S_('#lot')}", f"execute store result storage hdv:tmp a.p int 1 run scoreboard players get {S_('#prix')}", "execute store result storage hdv:tmp a.o int 1 run scoreboard players get #offres hdv.id",
    f"scoreboard players operation {S_('#x')} = #offres hdv.id", f"scoreboard players add {S_('#x')} 500000000", f"execute store result storage hdv:tmp a.z int 1 run scoreboard players get {S_('#x')}", "function hdv:joueur/nommer", "# L'objet quitte l'inventaire avant d'entrer au marché.", "function hdv:vente/prendre with storage hdv:tmp a", f"execute if score {S_('#pris')} matches 0 run return 0", "function hdv:vente/ranger with storage hdv:tmp a"])
f("hdv:vente/prendre", [f"scoreboard players set {S_('#pris')} 0", f'$execute store success score {S_("#pris")} run item modify entity @s container.$(s) {{type:"minecraft:set_count",count:-$(l),add:true}}'])
f("hdv:vente/ranger", ["# Les offres d'un lot restent classées de la moins chère à la plus chère ; à prix égal, la plus ancienne passe devant.", "$data modify storage hdv:tmp q set from storage hdv:marche types[{t:$(t)}].p$(l)", f"scoreboard players set {S_('#i')} 0", "function hdv:vente/rang", f"execute store result storage hdv:tmp a.i int 1 run scoreboard players get {S_('#i')}", "function hdv:vente/inscrire with storage hdv:tmp a", "function hdv:marche/compter with storage hdv:tmp a"])
f("hdv:vente/rang", ["execute unless data storage hdv:tmp q[0] run return 0", f"execute store result score {S_('#x')} run data get storage hdv:tmp q[0].p", f"execute if score {S_('#x')} > {S_('#prix')} run return 0", f"scoreboard players add {S_('#i')} 1", "data remove storage hdv:tmp q[0]", "function hdv:vente/rang"])
f("hdv:vente/inscrire", ['$data modify storage hdv:marche types[{t:$(t)}].p$(l) insert $(i) value {o:$(o),v:$(j),n:"$(n)",p:$(p)}', "$data modify storage hdv:tmp g set from storage hdv:marche types[{t:$(t)}]", "data modify storage hdv:tmp h set value {}", *[f"data modify storage hdv:tmp h.{k} set from storage hdv:tmp g.{k}" for k in "nmikqt"], "$data modify storage hdv:tmp h merge value {o:$(o),l:$(l),p:$(p),z:$(z)}",
    "$execute unless data storage hdv:marche ventes.j$(j) run data modify storage hdv:marche ventes.j$(j) set value []", "$data modify storage hdv:marche ventes.j$(j) prepend from storage hdv:tmp h"])

# ------------------------------------------------------------------------------------------ page « Mes ventes »
f("hdv:page/miennes_accueil", ["scoreboard players set @s hdv.page 0", "function hdv:page/miennes"]); f("hdv:page/miennes_suite", ["scoreboard players add @s hdv.page 1", "function hdv:page/miennes"])
f("hdv:page/miennes", ["data modify storage hdv:tmp d set from storage hdv:modeles miennes", "function hdv:page/entete", "function hdv:page/nb_ventes", "function hdv:page/miennes_nb", f"scoreboard players operation {S_('#p')} = @s hdv.gagne", "function hdv:texte/nombre", "function hdv:page/miennes_gain with storage hdv:tmp z", "data modify storage hdv:tmp l set value []", "function hdv:page/miennes_lire with storage hdv:tmp a",
    f"execute store result score {S_('#n')} run data get storage hdv:tmp l", "function hdv:page/feuilleter", f"execute if score {S_('#pages')} matches 2.. run function hdv:page/miennes_pied with storage hdv:tmp a",
    *[l for r in range(6) for l in (f"execute store result storage hdv:tmp a.n int 1 run scoreboard players get {S_('#i')}", f"data modify storage hdv:tmp a.b set value {3 * r + 1}", f"data modify storage hdv:tmp a.d set value {3 * r + 2}", "function hdv:page/miennes_ligne with storage hdv:tmp a", f"scoreboard players add {S_('#i')} 1")],
    f"execute if score {S_('#n')} matches 0 run data modify storage hdv:tmp d.actions[1].label set value {etiquette([(0, C['ligne_v'], 196), G.milieu(196, 'Tu ne vends rien pour le moment.', BRUN_C)], 196)}", "function hdv:montrer with storage hdv:tmp"])
compteur("miennes", 3, C["nu_g"])
f("hdv:page/miennes_gain", ["$data modify storage hdv:tmp d.actions[9].label set value " + nbt(remplir([(0, C["nu_g"], 80), (4, "$(g)", 0), (4, {"text": "$(p)", "color": PRIX}, 60), (66, G.piece, 10)], 80))])
f("hdv:page/miennes_lire", ["$data modify storage hdv:tmp l set from storage hdv:marche ventes.j$(j)"]); f("hdv:page/miennes_pied", ["$data modify storage hdv:tmp d.actions[19] set value " + pied_page(5)])
f("hdv:page/miennes_ligne", ["$execute unless data storage hdv:tmp l[$(n)] run return 0", "$data modify storage hdv:tmp x set from storage hdv:tmp l[$(n)]", "$data modify storage hdv:tmp x merge value {b:$(b),d:$(d)}", f"execute store result score {S_('#p')} run data get storage hdv:tmp x.p", "function hdv:texte/nombre", "data modify storage hdv:tmp x.p set from storage hdv:tmp z.p", "data modify storage hdv:tmp x.g set from storage hdv:tmp z.g",
    f"execute store result score {S_('#x')} run data get storage hdv:tmp x.l", f"execute if score {S_('#x')} matches 1 run function hdv:page/miennes_poser_1 with storage hdv:tmp x", f"execute if score {S_('#x')} matches 2.. run function hdv:page/miennes_poser_2 with storage hdv:tmp x"])
for k in (1, 2):
    l = 10; segs = [(0, C["ligne"], 196), (3, {"text": "$(i)", "font": "hdv:icones", "color": "$(k)"}, 18)]
    if k == 2: segs.append((21 - l, {"text": "$(l)", "font": "hdv:compte"}, l))
    segs += [(24, {"text": "$(n)", "color": "$(q)"}, 0), (24, "$(m)", NOM_L), (120, "$(g)", 0), (120, {"text": "$(p)", "color": PRIX}, 60), (183, G.piece, 10)]
    f(f"hdv:page/miennes_poser_{k}", ["$data modify storage hdv:tmp d.actions[$(b)] set value " + nbt({"label": remplir(segs, 196), "width": 196, "tooltip": "Lot de $(l), en vente"}),
        "$data modify storage hdv:tmp d.actions[$(d)] set value " + nbt({"label": G.base(G.seg(80, (0, C["retirer"], 80), G.milieu(80, "Annuler", "#5A1030"))), "width": 80, "tooltip": "Annuler cette vente et reprendre l'objet", "action": {"type": "minecraft:run_command", "command": "trigger hdv set $(z)"}})])
f("hdv:retrait/demander", [f"scoreboard players remove {S_('#c')} 500000000", "data modify storage hdv:tmp a set value {}", f"execute store result storage hdv:tmp a.o int 1 run scoreboard players get {S_('#c')}", "execute store result storage hdv:tmp a.v int 1 run scoreboard players get @s hdv.id", "data remove storage hdv:tmp h", "function hdv:retrait/lire with storage hdv:tmp a", "execute unless data storage hdv:tmp h run return run function hdv:retrait/refus {m:18}",
    f"execute store result score {S_('#libre')} run function hdv:objet/place", f"execute if score {S_('#libre')} matches 0 run return run function hdv:retrait/refus {{m:11}}", "data modify storage hdv:tmp a.t set from storage hdv:tmp h.t", "data modify storage hdv:tmp a.l set from storage hdv:tmp h.l", "data remove storage hdv:tmp don", "function hdv:retrait/objet with storage hdv:tmp a", "execute unless data storage hdv:tmp don run return run function hdv:retrait/refus {m:18}",
    "data modify storage hdv:tmp don.count set from storage hdv:tmp a.l", "function hdv:marche/effacer with storage hdv:tmp a", "function hdv:objet/donner", "scoreboard players set #m hdv.var 3", "function hdv:bruit/oui", "function hdv:page/miennes"])
f("hdv:retrait/lire", ["$data modify storage hdv:tmp h set from storage hdv:marche ventes.j$(v)[{o:$(o)}]"]); f("hdv:retrait/objet", ["$execute if data storage hdv:marche types[{t:$(t)}].p$(l)[{o:$(o)}] run data modify storage hdv:tmp don set from storage hdv:marche types[{t:$(t)}].objet"])
f("hdv:retrait/refus", ["$scoreboard players set #m hdv.var $(m)", "function hdv:bruit/non", "function hdv:page/miennes"])

# ------------------------------------------------------------------------------------------ les monstres donnent des Skycoins
for ile, ms in R["gains"].items():
    for nom, g in ms.items():
        AV[f"hdv:gain/{ile}_{nom}"] = {"criteria": {"vaincu": {"trigger": "minecraft:player_killed_entity", "conditions": {"entity": {"type": "minecraft:entity_properties", "entity": "this", "predicate": {"minecraft:nbt": f'{{Tags:["{ile}.monstres.{nom}"]}}'}}}}}, "rewards": {"function": f"hdv:gain/{ile}_{nom}"}}
        f(f"hdv:gain/{ile}_{nom}", [f"advancement revoke @s only hdv:gain/{ile}_{nom}", f"scoreboard players set #g hdv.var {g}", "function hdv:gain/partager"])
f("hdv:gain/partager", ["# Tous les joueurs proches touchent la somme entière : on ne se dispute pas le dernier coup.", f"execute at @s as @a[distance=..{R['distance_du_partage']},gamemode=!spectator] at @s run function hdv:gain/recevoir"])
f("hdv:gain/recevoir", ["function hdv:bourse/ajouter", f'title @s actionbar ["",{{text:"+",color:"gold"}},{{score:{{name:"#g",objective:"hdv.var"}},color:"gold"}},{{text:" {MONNAIE}",color:"gold"}},{{text:"   (bourse : ",color:"gray"}},{{score:{{name:"@s",objective:"skycoins"}},color:"gray"}},{{text:")",color:"gray"}}]', "playsound minecraft:block.amethyst_block.chime master @s ~ ~ ~ .6 1.6"])

# ------------------------------------------------------------------------------------------ pour les opérateurs
f("hdv:admin/donner", ['# /function hdv:admin/donner {joueur:"Pseudo",montant:500}   (un montant négatif retire)', "$scoreboard players add $(joueur) skycoins 0", "$scoreboard players set #g hdv.var $(montant)", "$execute if score #g hdv.var matches 0.. run scoreboard players operation $(joueur) skycoins += #g hdv.var", f"$execute if score #g hdv.var matches ..-1 run scoreboard players operation $(joueur) skycoins += #g hdv.var", "$execute if score $(joueur) skycoins matches ..-1 run scoreboard players set $(joueur) skycoins 0", f'$tellraw @s [{{text:"$(joueur) a maintenant "}},{{score:{{name:"$(joueur)",objective:"skycoins"}}}},{{text:" {MONNAIE}."}}]'])


# ------------------------------------------------------------------------------------------ écriture
def zipper(nom, fichiers):
    SORTIE.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(SORTIE / nom, "w", zipfile.ZIP_DEFLATED) as z:
        for n in sorted(fichiers): z.writestr(zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)), fichiers[n], zipfile.ZIP_DEFLATED)
    print(nom, f"{(SORTIE / nom).stat().st_size / 1000:.0f} ko,", len(fichiers), "fichiers")


js = lambda d: json.dumps(d, ensure_ascii=False, separators=(",", ":")).encode()
dp = {"pack.mcmeta": js({"pack": {"description": "Portalrush : l'hôtel des ventes et les Skycoins", "min_format": 107, "max_format": 9999}}), "data/minecraft/tags/function/load.json": js({"values": ["hdv:charger"]}), "data/minecraft/tags/function/tick.json": js({"values": ["hdv:tick"]})}
for n, ls in F.items(): dp[f"data/{n.split(':')[0]}/function/{n.split(':')[1]}.mcfunction"] = ("\n".join(ls) + "\n").encode()
for n, a in AV.items(): dp[f"data/hdv/advancement/{n.split(':')[1]}.json"] = js(a)
tx = P.ecrire(); tx["assets/hdv/textures/entity/marchand.png"] = (ICI / "donnees/marchand.png").read_bytes()
zipper("portalrush-hdv.zip", dp); zipper("portalrush-hdv-textures.zip", {**tx, "pack.mcmeta": js({"pack": {"description": "Portalrush : l'hôtel des ventes", "min_format": 88, "max_format": 9999}})})
manque = {m for ls in F.values() for l in ls if not l.startswith("#") for m in re.findall(r"function (hdv:[a-z0-9_/]+)", l)} - set(F)
print(len(F), "fonctions,", len(P.images), "images,", len(P.icones), "icônes ;", "fonctions introuvables : " + ", ".join(sorted(manque)) if manque else "aucun nom cassé")
