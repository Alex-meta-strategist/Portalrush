#!/usr/bin/env python3
"""Les îles personnelles.   python images.py, puis python fabriquer.py  ->  sortie/portalrush-iles.zip   (Python seul)

reglages.json : membres, taille, générateur, place du passeur. terrain_ile.py : l'île de départ. donnees/cristal.json : le cristal enlevé, pour « retirer ».
Les joueurs, leurs îles et leurs membres sont dans le stockage iles:base, écrit avec le monde. Une île supprimée garde sa place : elle peut être rendue.
"""
import hashlib, json, math, sys, zipfile
from pathlib import Path
from terrain_ile import construire
ICI = Path(__file__).resolve().parent; R = json.loads((ICI / "reglages.json").read_text(encoding="utf-8")); GL = json.loads((ICI / "donnees/glyphes.json").read_text())
F = {}; V = "iles.var"; sc = "scoreboard players"; OW = "execute in minecraft:overworld"; IC = "execute in iles:ciel"; T = "storage iles:tmp"; BASE = "storage iles:base"
js = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
n3 = lambda v: f"{v:.3f}".rstrip("0").rstrip(".")
P = R["passeur"]; PNJ = f"{n3(P['x'])} {P['y']}.0 {n3(P['z'])}"; NOM = P["nom"]; DEMI = R["demi_taille"]; Y0 = 100; PAS = 1024
def f(nom, *l):
    r = []
    for x in l: r += x if isinstance(x, list) else [x]
    F[nom] = [("$" if "$(" in x and x[0] not in "#$" else "") + x for x in r]

# ---------------------------------------------------------------- texte et boutons
LG = {**{c: 6 for c in "ABCDEFGHJKLMNOPQRSTUVWXYZabcdeghjmnopqrsuvwxyz0123456789_-?éèêàâùçôûÉÀ+/"}, "I": 4, "f": 5, "k": 5, "t": 4, "l": 3, "i": 2, "î": 4, "Î": 4, " ": 4, "'": 2, ".": 2, ",": 2, ":": 2, "!": 2, "(": 4, ")": 4, "«": 6, "»": 6}
larg = lambda t: sum(LG[c] for c in t)
def sp(n):
    s, n, base = "", int(n), 0xF000 if n >= 0 else 0xF010; n = abs(n)
    for i in range(8, -1, -1):
        while n >= 1 << i: s += chr(base + i); n -= 1 << i
    return s
ui = lambda t: {"text": t, "font": "iles:ui", "color": "white", "shadow_color": 0}
def etiquette(w, style, icone, segs):
    """Le dessin couvre le bouton du jeu ; le texte est posé dessus. Un pseudo est suivi de lui-même en largeur négative : la place totale ne change jamais."""
    g, gw = GL[f"{style}_{w}"]; r = [ui(sp(-5) + g + sp(-gw - 1 + 9) + (GL["i_" + icone][0] + sp(17 - GL["i_" + icone][1] - 1) if icone else ""))]; x = 4 + (17 if icone else 0); fin = []
    for s in segs:
        t, coul = s if isinstance(s, tuple) else (s, "#FFF6E0")
        r.append({"text": t, "color": coul})
        if "$(" in t: fin.append({"text": t, "font": "iles:recul"})
        else: x += larg(t)
    return {"text": "", "extra": [*r, *fin, ui(sp(w - 8 - x))]}
def bouton(w, style, icone, *segs, cmd=None, aide=None):
    b = {"label": etiquette(w, style, icone, segs), "width": w}
    if cmd is not None: b["action"] = {"type": "minecraft:run_command", "command": f"trigger iles set {cmd}"}
    if aide: b["tooltip"] = aide
    return b
def texte(*t): return {"type": "minecraft:plain_message", "contents": ["", *[x if isinstance(x, dict) else {"text": x, "color": "#E8EEF6"} for x in t]], "width": 310}
OR, VERT, ROUGE, GRIS = "#FFD76A", "#9BE070", "#FF9080", "#D2DAE6"
def page(titre, corps, actions, col):
    return {"type": "minecraft:multi_action", "title": {"text": titre, "color": OR, "bold": True}, "external_title": "Mon île", "body": [{"type": "minecraft:plain_message", "contents": ui(GL["jour"][0] + "\n" * 6), "width": 280}, *corps],
            "actions": actions, "columns": col, "can_close_with_escape": True, "pause": False, "after_action": "none"}
def poser_page(d): return f"data modify {T} d set value {js(d)}"
def ajoute(b): return f"data modify {T} d.actions append value {js(b)}"
def corps(b): return f"data modify {T} d.body append value {js(b)}"
def msg(coul, *t): return f"data modify {T} msg set value " + js(["", *[x if isinstance(x, dict) else {"text": x, "color": coul} for x in t]])
def dire(*t): return "tellraw @s " + js(["", {"text": f"{NOM} : ", "color": "#7CC8F0", "bold": True}, *[x if isinstance(x, dict) else {"text": x, "color": "#E8EEF6"} for x in t]])
barre = lambda t, c: "title @s actionbar " + js({"text": t, "color": c})
OUI, NON = "playsound minecraft:entity.experience_orb.pickup master @s ~ ~ ~ .6 1.2", "playsound minecraft:block.note_block.bass master @s ~ ~ ~ .7 .7"
creux = lambda w: bouton(w, "creux", None)

# ---------------------------------------------------------------- l'objet du 9e emplacement
comps = {"minecraft:item_model": "iles:ile_de_poche", "minecraft:max_stack_size": 1, "minecraft:custom_data": {"iles_poche": True}, "minecraft:rarity": "rare", "minecraft:custom_name": {"text": "Île de poche", "color": "#9BE070", "bold": True, "italic": False},
         "minecraft:lore": [{"text": "Clic droit : gérer mon île, y aller, revenir.", "color": "#D8DDE6", "italic": False}, {"text": "Liée à toi. Ne marche pas dans un donjon.", "color": "#9AA3B2", "italic": False}],
         "minecraft:enchantments": {"minecraft:vanishing_curse": 1}, "minecraft:enchantment_glint_override": False, "minecraft:unbreakable": {}, "minecraft:tooltip_display": {"hidden_components": ["minecraft:enchantments", "minecraft:unbreakable"]}}
OBJ = "minecraft:carrot_on_a_stick[" + ",".join(f"{k}={js(v)}" for k, v in comps.items()).replace('{"iles_poche":true}', "{iles_poche:1b}") + "]"
M = "minecraft:carrot_on_a_stick[minecraft:custom_data~{iles_poche:1b}]"
GENOBJ = 'minecraft:chest[minecraft:custom_name={text:"Générateur"}]'
f("iles:objet/suivre", "# Toujours une seule, toujours au 9e emplacement.", f"{sc} set @s iles.n 0", f"execute store result score @s iles.n run clear @s {M} 0",
  f"execute if score @s iles.n matches 1 if items entity @s hotbar.8 {M} run return 0", "execute if data entity @s {Health:0.0f} run return 0", f"execute if score @s iles.n matches 1.. run clear @s {M}",
  f"{sc} set #place {V} 1", "execute if items entity @s hotbar.8 * run function iles:objet/pousser",
  f"execute if score #place {V} matches 0 run return run " + barre("Libère une case : ton Île de poche attend sa place", "#FFD76A"), f"item replace entity @s hotbar.8 with {OBJ}")
f("iles:objet/pousser", "# Ce qui occupe le 9e emplacement va dans une case libre.", *[f"execute unless items entity @s container.{i} * run return run function iles:objet/pousser_vers {{i:{i}}}" for i in [*range(8), *range(9, 36)] if i != 17], f"{sc} set #place {V} 0")
f("iles:objet/pousser_vers", "item replace entity @s container.$(i) from entity @s hotbar.8", "item replace entity @s hotbar.8 with minecraft:air")
f("iles:objet/clic", f"{sc} set @s iles.clic 0", f"execute unless items entity @s weapon.* {M} run return 0", "function iles:donjon", f"execute if score #donjon {V} matches 1 run return run " + barre("Pas pendant un donjon", "#FF9080"),
  "function iles:couper", "playsound minecraft:item.book.page_turn master @s ~ ~ ~ .7 1.1", "function iles:page/accueil")
f("iles:donjon", "# #donjon = 1 si le joueur est dans un donjon.", f"{sc} set #donjon {V} 0", f"data modify {T} dim set from entity @s Dimension", f"data modify {T} ns set string {T} dim 0 8", f'execute if data {T} {{ns:"donjons:"}} run {sc} set #donjon {V} 1')
f("iles:couper", "# Chaque bouton lance /trigger, que le jeu annonce dans le chat. L'hôtel des ventes sait déjà couper cette annonce tant qu'une fenêtre est ouverte.", "function hdv:discret/couper")

# ---------------------------------------------------------------- l'île de départ
B, CASES, COFFRE, ARR = construire()
tard = lambda b: any(k in b for k in ("lantern", "chain", "short_grass", "lily", "azalea[", "poppy", "dandelion", "cornflower", "daisy", "bluet", "allium", "tulip", "vines", "dripstone[", "fence")) or b == "azalea"
bl = lambda p, b: f"setblock ~{p[0]} ~{p[1]} ~{p[2]} minecraft:{b}"
corps_ile = sorted((q for q in B.items() if not tard(q[1]) and q[1] != "water"), key=lambda q: (q[0][1], q[0]))
eau = [q for q in B.items() if q[1] == "water"]; reste = [q for q in B.items() if tard(q[1])]
pend = [q for q in reste if any(k in q[1] for k in ("chain", "vines", "dripstone[")) or "hanging=true" in q[1]]; debout = [q for q in reste if q not in pend]
# des lignes entières plutôt que bloc à bloc : trois fois moins de commandes
def lignes(L):
    r, D = [], dict(L); vu = set()
    for (x, y, z), b in L:
        if (x, y, z) in vu: continue
        k = x
        while D.get((k + 1, y, z)) == b and (k + 1, y, z) not in vu: k += 1
        for q in range(x, k + 1): vu.add((q, y, z))
        r.append(bl((x, y, z), b) if k == x else f"fill ~{x} ~{y} ~{z} ~{k} ~{y} ~{z} minecraft:{b}")
    return r
COFFREGEN = 'chest[facing=west,type=single,waterlogged=false]{CustomName:{text:"Générateur"}}'
def panneau(x, y, z): return f'summon minecraft:text_display ~{x:g} ~{y:g} ~{z:g} {{Tags:["iles.fixe","iles.panneau"],Rotation:[90f,0f],view_range:.25f,background:0,shadow:1b,line_width:300,brightness:{{sky:15,block:15}},text:{{text:"Générateur",color:"#FFD76A"}},transformation:{{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[.7f,.7f,.7f],right_rotation:[0f,0f,0f,1f]}}}}'
f("iles:ile/poser", "# Exécutée au centre de l'île neuve, au milieu du bloc : x et z des entités se comptent sans demi-bloc.", "kill @e[tag=iles.fixe,distance=..64]", lignes(corps_ile), lignes(eau), [bl(p, b) for p, b in sorted(debout, key=lambda q: q[0][1])], [bl(p, b) for p, b in sorted(pend, key=lambda q: -q[0][1])],
  bl(CASES[1], COFFREGEN), [bl(q, "polished_deepslate") for q in (CASES[0], CASES[2])], f'summon minecraft:marker ~{CASES[1][0]} ~{CASES[1][1] + .5} ~{CASES[1][2]} {{Tags:["iles.fixe","iles.generateur","iles.coffre"]}}',
  panneau(CASES[1][0] - 1.6, CASES[1][1] + 3.15, CASES[1][2]),
  "kill @e[type=minecraft:item,distance=..64]")
CADEAU = [("oak_sapling", 3), ("bread", 8), ("stone_pickaxe", 1), ("torch", 16), ("wheat_seeds", 6), ("sugar_cane", 3), ("melon_seeds", 2), ("bone_meal", 8), ("lava_bucket", 1), ("sweet_berries", 4)]
f("iles:ile/cadeau", "# Une seule fois par joueur : recréer une île ne redonne pas ce coffre.", *[f"item replace block ~{COFFRE[0]} ~{COFFRE[1]} ~{COFFRE[2]} container.{9 + i if i < 9 else 4} with minecraft:{o} {n}" for i, (o, n) in enumerate(CADEAU)])
# le générateur : un coffre qui reçoit un objet par seconde tant que quelqu'un est sur l'île ; plein, il attend
GEN = {k: v for k, v in R["generateur"].items() if k[0] != "_"}; ANCIENS = ["stone", "andesite", *[o + "_ore" for o in ("coal", "iron", "copper", "redstone", "gold", "lapis", "diamond", "emerald")]]
ecrit = lambda t, c: "execute positioned ~-1.6 ~2.65 ~ as @n[type=minecraft:text_display,tag=iles.panneau,distance=..1] run data modify entity @s text set value " + js({"text": t, "color": c})
f("iles:generateur/case", "execute if entity @s[tag=!iles.coffre] run return run function iles:generateur/convertir", "# Un coffre cassé revient. Un autre bloc posé à sa place reste, et rien ne se génère.",
  f"execute if block ~ ~ ~ #minecraft:air run setblock ~ ~ ~ minecraft:{COFFREGEN}", "execute unless block ~ ~ ~ minecraft:chest run return 0",
  f"execute store result score #a {V} run loot insert ~ ~ ~ loot iles:generateur",
  f"execute if score #a {V} matches 0 if entity @s[tag=!iles.plein] run function iles:generateur/plein", f"execute if score #a {V} matches 1.. if entity @s[tag=iles.plein] run function iles:generateur/reprend")
f("iles:generateur/plein", "tag @s add iles.plein", ecrit("Plein : vide le coffre", "#FF9080"))
f("iles:generateur/reprend", "tag @s remove iles.plein", ecrit("Générateur", "#FFD76A"))
f("iles:generateur/convertir", "# Ancienne version : trois cases à miner. Celle du milieu devient le coffre ; ce qu'un joueur y avait posé tombe au sol au lieu de disparaître.",
  f"execute store result score #a {V} if entity @e[type=minecraft:marker,tag=iles.generateur,tag=!iles.coffre,distance=..1.1]", f"execute unless score #a {V} matches 3 run return 0", "tag @s add iles.coffre",
  "execute as @e[type=minecraft:marker,tag=iles.generateur,tag=!iles.coffre,distance=..1.1] at @s run function iles:generateur/boucher", "execute if block ~ ~ ~ #iles:ancien_generateur run setblock ~ ~ ~ minecraft:air",
  f"setblock ~ ~ ~ minecraft:{COFFREGEN} destroy", "kill @e[type=minecraft:text_display,tag=iles.fixe,distance=..6]", panneau(-1.6, 2.65, 0))
f("iles:generateur/boucher", "execute if block ~ ~ ~ #iles:ancien_generateur run setblock ~ ~ ~ minecraft:polished_deepslate", "kill @s")

# ---------------------------------------------------------------- les joueurs. joueurs.j<id> = {nom, ile, b}   iles.i<n> = {n, j, nom, cx, cz, x, y, z, r, membres:[{j,nom,b}], dem:[{j,nom}]}
f("iles:joueur/suivre", "# Deux fois par seconde.", "execute unless score @s iles.id matches 1.. run function iles:joueur/nouveau", "execute if score @s iles.quitte matches 1.. run function iles:joueur/retour", f"{sc} enable @s iles", "function iles:objet/suivre", f"clear @s {GENOBJ}",
  "execute if entity @s[tag=iles.aventure] unless dimension iles:ciel run function iles:joueur/survie")
f("iles:joueur/survie", "tag @s remove iles.aventure", "execute if entity @s[gamemode=adventure] run gamemode survival @s")
f("iles:joueur/nouveau", f"{sc} add #dernier iles.id 1", f"{sc} operation @s iles.id = #dernier iles.id", f"{sc} set @s iles.quitte 0", *[f"{sc} set @s iles.{o} 0" for o in ("ile", "role", "b", "clic")], "function iles:joueur/nommer")
f("iles:joueur/retour", "# Son pseudo a pu changer, et on a pu l'exclure pendant son absence.", f"{sc} set @s iles.quitte 0", "function iles:joueur/nommer", "function iles:joueur/synchro")
f("iles:joueur/nommer", "tag @s add iles.nomme", 'summon minecraft:text_display ~ ~ ~ {Tags:["iles.nom"],view_range:0f,text:{selector:"@a[tag=iles.nomme,limit=1]"}}', f'data modify {T} w set value {{nom:"inconnu"}}',
  f"data modify {T} w.nom set from entity @n[type=minecraft:text_display,tag=iles.nom,distance=..3] text.insertion", "kill @e[type=minecraft:text_display,tag=iles.nom,distance=..3]", "tag @s remove iles.nomme", f"execute store result {T} w.j int 1 run {sc} get @s iles.id", f"function iles:joueur/inscrire with {T} w")
f("iles:joueur/inscrire", f"execute unless data {BASE} joueurs.j$(j) run data modify {BASE} joueurs.j$(j) set value {{ile:0,b:0b}}", f'data modify {BASE} joueurs.j$(j).nom set value "$(nom)"',
  f"execute store result {T} w.n int 1 run data get {BASE} joueurs.j$(j).ile", f"function iles:joueur/renommer with {T} w")
f("iles:joueur/renommer", f"execute if data {BASE} iles.i$(n){{j:$(j)}} run data modify {BASE} iles.i$(n).nom set value \"$(nom)\"", f"execute if data {BASE} iles.i$(n).membres[{{j:$(j)}}] run data modify {BASE} iles.i$(n).membres[{{j:$(j)}}].nom set value \"$(nom)\"")
f("iles:joueur/synchro", "# Recopie sur le joueur ce que dit le stockage, qui fait foi.", f"data modify {T} s set value {{n:0}}", f"execute store result {T} s.j int 1 run {sc} get @s iles.id", *[f"{sc} set @s iles.{o} 0" for o in ("ile", "role", "b")],
  f"function iles:joueur/synchro_lire with {T} s", f"execute store result {T} s.n int 1 run {sc} get @s iles.ile", f"execute if score @s iles.ile matches 1.. run function iles:joueur/synchro_ile with {T} s")
f("iles:joueur/synchro_lire", f"execute store result score @s iles.ile run data get {BASE} joueurs.j$(j).ile", f"execute store result score @s iles.b run data get {BASE} joueurs.j$(j).b")
f("iles:joueur/synchro_ile", f"execute unless data {BASE} iles.i$(n) run return run {sc} set @s iles.ile 0", f"{sc} set @s iles.role 1", f"execute if data {BASE} iles.i$(n){{j:$(j)}} run {sc} set @s iles.role 2", f"execute if score @s iles.role matches 2 run {sc} set @s iles.b 1",
  *[f"execute store result score @s iles.{c} run data get {BASE} iles.i$(n).{c}" for c in ("cx", "cz")])

# sur une île, deux fois par seconde
f("iles:joueur/sur_ile", f"execute if score #t moteur.var matches 0.. run {sc} operation @s donjons.vu = #t moteur.var", "execute if entity @s[gamemode=creative] run return 0", "execute if entity @s[gamemode=spectator] run return 0", "execute unless score @s iles.ile matches 1.. run return run function iles:joueur/expulse",
  *[f"execute store result score #{c} {V} run data get entity @s Pos[{i}]" for i, c in enumerate("xyz")], f"{sc} operation #x {V} -= @s iles.cx", f"{sc} operation #z {V} -= @s iles.cz",
  f"execute if score #y {V} matches ..-60 run return run function iles:joueur/ramener", f"execute unless score #x {V} matches -{DEMI}..{DEMI} run return run function iles:joueur/trop_loin", f"execute unless score #z {V} matches -{DEMI}..{DEMI} run return run function iles:joueur/trop_loin",
  "execute if score @s iles.b matches 0 if entity @s[gamemode=survival] run function iles:joueur/aventure", "execute if score @s iles.b matches 1 if entity @s[tag=iles.aventure] run function iles:joueur/survie")
f("iles:joueur/aventure", "tag @s add iles.aventure", "gamemode adventure @s", dire("Le propriétaire ne t'a pas encore laissé construire ici."))
f("iles:joueur/trop_loin", "function iles:joueur/ramener", barre("C'est la limite de ton île", "#FFD76A"))
f("iles:joueur/expulse", "function iles:ville", dire("Tu ne fais pas partie de cette île."))
f("iles:joueur/ramener", "function iles:aller/partir", "playsound minecraft:entity.phantom.flap player @s ~ ~ ~ .7 1.4")

# ---------------------------------------------------------------- aller et revenir
f("iles:aller", "function iles:joueur/synchro", "execute unless score @s iles.ile matches 1.. run return run function iles:page/accueil", "dialog clear @s", "ride @s dismount", "function iles:aller/partir", "function iles:aller/bienvenue with " + T + " p")
f("iles:aller/partir", f"data modify {T} p set value {{}}", f"execute store result {T} p.n int 1 run {sc} get @s iles.ile", f"function iles:aller/lire with {T} p", f"function iles:aller/tp with {T} p")
f("iles:aller/lire", f"data modify {T} p set from {BASE} iles.i$(n)")
f("iles:aller/tp", "effect give @s minecraft:resistance 4 4 true", "effect give @s minecraft:slow_falling 3 0 true", "execute in iles:ciel run tp @s $(x).5 $(y) $(z).5 $(r) 0", "execute in iles:ciel run spawnpoint @s $(x) $(y) $(z) $(r) 0",
  "# Si le sol de l'arrivée a disparu, une planche évite de tomber sans fin.", "execute in iles:ciel positioned $(x) $(y) $(z) if loaded ~ ~ ~ if block ~ ~-1 ~ #minecraft:air run setblock ~ ~-1 ~ minecraft:oak_planks")
f("iles:aller/bienvenue", "title @s times 5 35 10", 'title @s subtitle {text:"Clic droit sur l\'Île de poche pour la gérer",color:"#C8ECFA"}', 'title @s title {text:"Île de $(nom)",color:"#9BE070",bold:true}', "execute at @s run playsound minecraft:block.portal.travel player @s ~ ~ ~ .2 1.6")
r = R["retour_en_ville"]; a = R["apparition_de_la_map"]
f("iles:ville", "dialog clear @s", "ride @s dismount", "execute if entity @s[tag=iles.aventure] run function iles:joueur/survie", "effect give @s minecraft:resistance 4 4 true", f"{OW} run tp @s {r[0]} {r[1]} {r[2]} {r[3]} 0", f"{OW} run spawnpoint @s {a[0]} {a[1]} {a[2]}", "execute at @s run playsound minecraft:block.portal.travel player @s ~ ~ ~ .2 1.4")
f("iles:sortir", "# Il ne fait plus partie de l'île : s'il y est, il rentre en ville.", "function iles:joueur/synchro", "execute if dimension iles:ciel run function iles:ville")

# ---------------------------------------------------------------- créer
f("iles:creer", "function iles:joueur/synchro", "execute if score @s iles.ile matches 1.. run return run function iles:page/accueil",
  f"execute store result score #t {V} run time query gametime", f"execute if score @s iles.attente > #t {V} run function iles:creer/trop_tot", f"execute if score @s iles.attente > #t {V} run return run function iles:page/accueil",
  f"{sc} operation @s iles.attente = #t {V}", f"{sc} add @s iles.attente {R['minutes_entre_deux_creations'] * 1200}",
  f"{sc} add #derniere iles.ile 1", f"{sc} operation #cx {V} = #derniere iles.ile", f"{sc} operation #cz {V} = #derniere iles.ile", f"{sc} operation #cx {V} %= #1000 {V}", f"{sc} operation #cz {V} /= #1000 {V}", f"{sc} add #cx {V} 1", f"{sc} add #cz {V} 1",
  f"{sc} operation #cx {V} *= #pas {V}", f"{sc} operation #cz {V} *= #pas {V}", f"{sc} operation #ax {V} = #cx {V}", f"{sc} add #ax {V} {ARR[0]}", f"{sc} operation #az {V} = #cz {V}", f"{sc} add #az {V} {ARR[2]}",
  f"data modify {T} c set value {{y:{Y0 + ARR[1]},r:180,membres:[],dem:[]}}", f"execute store result {T} c.n int 1 run {sc} get #derniere iles.ile", f"execute store result {T} c.j int 1 run {sc} get @s iles.id",
  *[f"execute store result {T} c.{k} int 1 run {sc} get #{s} {V}" for k, s in (("cx", "cx"), ("cz", "cz"), ("x", "ax"), ("z", "az"))], f"function iles:creer/noter with {T} c",
  "dialog clear @s", 'title @s times 5 60 10', 'title @s subtitle {text:"Quelques secondes de patience",color:"#C8ECFA"}', 'title @s title {text:"Ton île prend forme...",color:"#9BE070",bold:true}', "playsound minecraft:block.beacon.activate player @s ~ ~ ~ .8 1.2", "schedule function iles:creer/chantier 5t replace")
f("iles:creer/trop_tot", f"{sc} operation #d {V} = @s iles.attente", f"{sc} operation #d {V} -= #t {V}", f"{sc} operation #d {V} /= #1200 {V}", f"{sc} add #d {V} 1", f"data modify {T} e set value {{}}", f"execute store result {T} e.d int 1 run {sc} get #d {V}", f"function iles:creer/trop_tot_dire with {T} e", NON)
f("iles:creer/trop_tot_dire", msg(ROUGE, "Tu viens de créer une île. Attends encore ", {"text": "$(d)", "color": OR}, " min."))
f("iles:creer/noter", f"data modify {T} c.nom set from {BASE} joueurs.j$(j).nom", f"data modify {BASE} iles.i$(n) set from {T} c", f"data modify {BASE} joueurs.j$(j).ile set value $(n)", f"data modify {BASE} joueurs.j$(j).b set value 1b", f"data remove {BASE} joueurs.j$(j).inv", f"data modify {BASE} chantiers append value {{n:$(n),j:$(j),x:$(cx),z:$(cz)}}")
coins = [(x, z) for x in (-22, -8, 8, 22) for z in (-22, -8, 8, 22)]
f("iles:creer/chantier", f"execute unless data {BASE} chantiers[0] run return 0", f"function iles:creer/chantier_un with {BASE} chantiers[0]", f"execute if data {BASE} chantiers[0] run schedule function iles:creer/chantier 10t replace")
f("iles:creer/chantier_un", "execute in iles:ciel positioned $(x) 0 $(z) run forceload add ~-24 ~-24 ~24 ~24", *[f"execute in iles:ciel positioned $(x) {Y0} $(z) unless loaded ~{x} ~ ~{z} run return 0" for x, z in coins],
  f"execute in iles:ciel positioned $(x) {Y0} $(z) run function iles:ile/poser", f"execute unless data {BASE} joueurs.j$(j).coffre in iles:ciel positioned $(x) {Y0} $(z) run function iles:ile/cadeau", f"data modify {BASE} joueurs.j$(j).coffre set value 1b",
  "execute in iles:ciel positioned $(x) 0 $(z) run forceload remove ~-24 ~-24 ~24 ~24", f"data remove {BASE} chantiers[0]", "execute as @a[scores={iles.id=$(j)}] at @s run function iles:creer/fini")
f("iles:creer/fini", "function iles:joueur/synchro", "function iles:donjon", f"execute if score #donjon {V} matches 1 run return run " + dire("Ton île est prête. Elle t'attend à la sortie du donjon."), "function iles:aller", dire("Voilà ton île ! Le générateur, au bout de l'allée, est un coffre qui se remplit tout seul. L'Île de poche, à ton 9e emplacement, t'y ramène quand tu veux."))

# ---------------------------------------------------------------- rejoindre : une demande au propriétaire, ou son invitation
f("iles:demander", "# Cible : le numéro d'une île.", "execute if score @s iles.ile matches 1.. run return run function iles:page/accueil", f"data modify {T} a.nom set value \"\"", f"function iles:demander_ici with {T} a")
f("iles:demander_ici", f"execute unless data {BASE} iles.i$(t) run return run function iles:page/rejoindre", f"data modify {T} a.nom set from {BASE} joueurs.j$(j).nom", f"data modify {T} a.pour set from {BASE} iles.i$(t).nom", f"data modify {T} a.o set from {BASE} iles.i$(t).j",
  f"execute if data {BASE} iles.i$(t).dem[{{j:$(j)}}] run " + msg(OR, "Ta demande est déjà partie. Attends la réponse."), f"execute if data {BASE} iles.i$(t).dem[{{j:$(j)}}] run return run function iles:page/rejoindre", f"function iles:demander_note with {T} a")
f("iles:demander_note", f'data modify {BASE} iles.i$(t).dem append value {{j:$(j),nom:"$(nom)"}}', msg(VERT, "Demande envoyée à $(pour)."), "execute as @a[scores={iles.id=$(o)}] at @s run function iles:demande_recue {j:$(j),nom:\"$(nom)\"}", OUI, "function iles:page/rejoindre")
lien = lambda t, c, n: {"text": t, "color": c, "bold": True, "click_event": {"action": "run_command", "command": f"/trigger iles set {n}"}}
f("iles:demande_recue", dire({"text": "$(nom)", "color": OR}, " demande à rejoindre ton île. ", lien("[Accepter]", VERT, "$(j)23"), " ", lien("[Refuser]", ROUGE, "$(j)24")), "playsound minecraft:block.note_block.chime player @s ~ ~ ~ 1 1.2")
PROPRIO = "execute unless score @s iles.role matches 2 run return run function iles:page/accueil"
f("iles:inviter", PROPRIO, f"function iles:inviter_ici with {T} a")
f("iles:inviter_ici", f"execute unless data {BASE} joueurs.j$(t) run return run function iles:page/inviter", f"data modify {T} a.nom set from {BASE} iles.i$(n).nom", f"data modify {T} a.pour set from {BASE} joueurs.j$(t).nom", f"data remove {BASE} joueurs.j$(t).inv[{{n:$(n)}}]", f"function iles:inviter_note with {T} a")
f("iles:inviter_note", f'data modify {BASE} joueurs.j$(t).inv append value {{n:$(n),nom:"$(nom)"}}', msg(VERT, "Invitation envoyée à $(pour)."), "execute as @a[scores={iles.id=$(t)}] at @s run function iles:invitation_recue {n:$(n),nom:\"$(nom)\"}", OUI, "function iles:page/inviter")
f("iles:invitation_recue", dire({"text": "$(nom)", "color": OR}, " t'invite sur son île. ", lien("[Rejoindre]", VERT, "$(n)25")), "playsound minecraft:block.note_block.chime player @s ~ ~ ~ 1 1.2")
f("iles:accepter", "# Le propriétaire accepte une demande.", PROPRIO, f"function iles:accepter_ici with {T} a", "function iles:page/membres")
f("iles:accepter_ici", f"execute unless data {BASE} iles.i$(n).dem[{{j:$(t)}}] run return 0", f"data remove {BASE} iles.i$(n).dem[{{j:$(t)}}]", f"execute store result score #i {V} run data get {BASE} joueurs.j$(t).ile", f"execute if score #i {V} matches 1.. run return run " + msg(ROUGE, "Ce joueur a déjà une île."),
  f"function iles:ajouter {{n:$(n),j:$(t)}}")
f("iles:refuser", PROPRIO, f"function iles:refuser_ici with {T} a", "function iles:page/membres")
f("iles:refuser_ici", f"data remove {BASE} iles.i$(n).dem[{{j:$(t)}}]", "execute as @a[scores={iles.id=$(t)}] run " + dire("Ta demande n'a pas été acceptée. Tu peux créer ta propre île !"))
f("iles:repondre", "# Le joueur accepte une invitation. Cible : le numéro de l'île.", "execute if score @s iles.ile matches 1.. run return run function iles:page/accueil", f"function iles:repondre_ici with {T} a", "function iles:page/accueil")
f("iles:repondre_ici", f"execute unless data {BASE} joueurs.j$(j).inv[{{n:$(t)}}] run return 0", f"data remove {BASE} joueurs.j$(j).inv[{{n:$(t)}}]", f"execute unless data {BASE} iles.i$(t) run return run " + msg(ROUGE, "Cette île n'existe plus."), f"function iles:ajouter {{n:$(t),j:$(j)}}")
f("iles:ajouter", f"execute store result score #i {V} run data get {BASE} iles.i$(n).membres", f"execute if score #i {V} matches {R['membres_max']}.. run return run " + msg(ROUGE, f"Cette île a déjà {R['membres_max']} membres."),
  f"data modify {T} m set value {{n:$(n),j:$(j)}}", f"data modify {T} m.nom set from {BASE} joueurs.j$(j).nom", f"data modify {T} m.o set from {BASE} iles.i$(n).j", f"data modify {T} m.pour set from {BASE} iles.i$(n).nom", f"function iles:ajouter_note with {T} m")
f("iles:ajouter_note", f'data modify {BASE} iles.i$(n).membres append value {{j:$(j),nom:"$(nom)",b:1b}}', f"data remove {BASE} iles.i$(n).dem[{{j:$(j)}}]", f"data modify {BASE} joueurs.j$(j).ile set value $(n)", f"data modify {BASE} joueurs.j$(j).b set value 1b", f"data remove {BASE} joueurs.j$(j).inv",
  msg(VERT, "$(nom) fait maintenant partie de l'île."), "execute as @a[scores={iles.id=$(j)}] at @s run function iles:ajoute {pour:\"$(pour)\"}", "execute as @a[scores={iles.id=$(o)}] run " + dire({"text": "$(nom)", "color": OR}, " a rejoint ton île."))
f("iles:ajoute", "function iles:joueur/synchro", dire("Tu fais partie de l'île de ", {"text": "$(pour)", "color": OR}, ". ", lien("[Y aller]", VERT, 3)), OUI)

# ---------------------------------------------------------------- gérer
f("iles:basculer", "# Construire ou seulement regarder.", PROPRIO, f"function iles:basculer_ici with {T} a", OUI, "function iles:page/membres")
f("iles:basculer_ici", f"execute unless data {BASE} iles.i$(n).membres[{{j:$(t)}}] run return 0", f"execute store result score #i {V} run data get {BASE} joueurs.j$(t).b", *[f"execute if score #i {V} matches {1 - v} run data modify {BASE} {ou}.b set value {v}b" for v in (0, 1) for ou in ("iles.i$(n).membres[{j:$(t)}]", "joueurs.j$(t)")],
  "execute as @a[scores={iles.id=$(t)}] run function iles:joueur/synchro", f"execute if score #i {V} matches 0 as @a[scores={{iles.id=$(t)}}] run " + dire("Tu peux maintenant construire sur l'île."), f"execute if score #i {V} matches 1 as @a[scores={{iles.id=$(t)}}] run " + dire("Tu ne peux plus construire sur l'île."))
f("iles:exclure", PROPRIO, f"function iles:exclure_ici with {T} a", "function iles:page/membres")
f("iles:exclure_ici", f"execute unless data {BASE} iles.i$(n).membres[{{j:$(t)}}] run return 0", "function iles:enlever {n:$(n),j:$(t)}", msg(OR, "Ce joueur ne fait plus partie de l'île."), "execute as @a[scores={iles.id=$(t)}] at @s run function iles:sortir", "execute as @a[scores={iles.id=$(t)}] run " + dire("Tu ne fais plus partie de l'île."))
f("iles:enlever", f"data remove {BASE} iles.i$(n).membres[{{j:$(j)}}]", f"data modify {BASE} joueurs.j$(j).ile set value 0", f"data modify {BASE} joueurs.j$(j).b set value 0b")
f("iles:quitter", "execute unless score @s iles.role matches 1 run return run function iles:page/accueil", f"function iles:enlever with {T} a", "function iles:sortir", msg(OR, "Tu as quitté l'île."), "execute at @s run function iles:page/accueil")
f("iles:supprimer", PROPRIO, f"function iles:supprimer_ici with {T} a", "function iles:sortir", msg(OR, "Ton île est supprimée."), "execute at @s run function iles:page/accueil")
f("iles:supprimer_ici", f"data modify {BASE} supprimees.i$(n) set from {BASE} iles.i$(n)", f"data modify {T} l set from {BASE} iles.i$(n).membres", f"execute if data {T} l[0] run function iles:supprimer_membre with {T} l[0]", f"data remove {BASE} iles.i$(n)", f"data remove {BASE} chantiers[{{n:$(n)}}]",
  f"data modify {BASE} joueurs.j$(j).ile set value 0", f"data modify {BASE} joueurs.j$(j).b set value 0b", "execute as @a[scores={iles.ile=$(n),iles.role=1}] at @s run function iles:supprimee")
f("iles:supprimer_membre", f"data modify {BASE} joueurs.j$(j).ile set value 0", f"data modify {BASE} joueurs.j$(j).b set value 0b", f"data remove {T} l[0]", f"execute if data {T} l[0] run function iles:supprimer_membre with {T} l[0]")
f("iles:supprimee", "function iles:sortir", dire("Le propriétaire a supprimé l'île dont tu faisais partie."))
f("iles:admin/rendre", "# Opérateur : rend une île supprimée à son propriétaire, s'il n'en a pas d'autre. /function iles:admin/rendre {ile:3}", f"execute unless data {BASE} supprimees.i$(ile) run return run say Aucune île supprimée ne porte ce numéro.", f"data modify {T} z set from {BASE} supprimees.i$(ile)", f"function iles:admin/rendre_ici with {T} z")
f("iles:admin/rendre_ici", f"execute store result score #i {V} run data get {BASE} joueurs.j$(j).ile", f"execute if score #i {V} matches 1.. run return run say Ce joueur fait déjà partie d'une île.", f"data modify {BASE} iles.i$(n) set from {BASE} supprimees.i$(n)", f"data modify {BASE} iles.i$(n).membres set value []", f"data modify {BASE} iles.i$(n).dem set value []",
  f"data remove {BASE} supprimees.i$(n)", f"data modify {BASE} joueurs.j$(j).ile set value $(n)", f"data modify {BASE} joueurs.j$(j).b set value 1b", "execute as @a[scores={iles.id=$(j)}] run function iles:joueur/synchro", "say L'île de $(nom) est rendue.")
f("iles:arrivee", "# L'arrivée se fait maintenant ici.", PROPRIO, "execute unless dimension iles:ciel run " + msg(ROUGE, "Va d'abord sur ton île, à l'endroit voulu."), "execute unless dimension iles:ciel run return run function iles:page/accueil",
  "execute if block ~ ~-1 ~ #minecraft:air run " + msg(ROUGE, "Pose d'abord les pieds sur un bloc."), "execute if block ~ ~-1 ~ #minecraft:air run return run function iles:page/accueil",
  "summon minecraft:marker ~ ~ ~ {Tags:[\"iles.ici\"]}", *[f"execute store result {T} a.{c} int 1 run data get entity @n[type=minecraft:marker,tag=iles.ici,distance=..1] Pos[{i}]" for i, c in enumerate("xyz")], "kill @e[type=minecraft:marker,tag=iles.ici,distance=..1]", f"execute store result {T} a.r int 1 run data get entity @s Rotation[0]",
  f"function iles:arrivee_noter with {T} a", msg(VERT, "C'est noté : on arrivera ici."), OUI, "function iles:page/accueil")
f("iles:arrivee_noter", *[f"data modify {BASE} iles.i$(n).{c} set value $({c})" for c in "xyzr"])

# ---------------------------------------------------------------- un bouton vient d'être pressé : valeur = action + 100 x cible
f("iles:clic", f"{sc} operation #c {V} = @s iles", f"{sc} operation #cible {V} = @s iles", f"{sc} set @s iles 0", f"{sc} enable @s iles", f"{sc} operation #c {V} %= #100 {V}", f"{sc} operation #cible {V} /= #100 {V}", "execute unless score @s iles.id matches 1.. run return 0",
  "function iles:donjon", f"execute if score #donjon {V} matches 1 run dialog clear @s", f"execute if score #donjon {V} matches 1 run return run " + barre("Pas pendant un donjon", "#FF9080"),
  "function iles:joueur/synchro", "function iles:couper", f"data modify {T} a set value {{}}", f"execute store result {T} a.j int 1 run {sc} get @s iles.id", f"execute store result {T} a.n int 1 run {sc} get @s iles.ile", f"execute store result {T} a.t int 1 run {sc} get #cible {V}",
  *[f"execute if score #c {V} matches {n} run return run {q}" for n, q in ((1, "function iles:page/accueil"), (2, "function iles:creer"), (3, "function iles:aller"), (4, "function iles:clic_ville"), (5, "function iles:page/rejoindre"), (6, "function iles:page/membres"), (7, "function iles:page/inviter"), (8, "function iles:arrivee"),
      (9, "function iles:page/quitter"), (10, "function iles:quitter"), (11, "function iles:page/supprimer"), (12, "function iles:supprimer"), (13, "dialog clear @s"),
      (21, "function iles:demander"), (22, "function iles:inviter"), (23, "function iles:accepter"), (24, "function iles:refuser"), (25, "function iles:repondre"), (26, "function iles:basculer"), (27, f"function iles:page/exclure with {T} a"), (28, "function iles:exclure"))])
f("iles:clic_ville", "execute if dimension iles:ciel run return run function iles:ville", msg(OR, "Tu es déjà sur l'île principale."), "function iles:page/accueil")

# ---------------------------------------------------------------- les pages
W = 150
f("iles:page/montrer", f"execute if data {T} msg run data modify {T} d.body append value {{type:\"minecraft:plain_message\",contents:\"\",width:310}}", f"execute if data {T} msg run data modify {T} d.body[-1].contents set from {T} msg", f"data remove {T} msg", f"function iles:page/ouvrir with {T}")
f("iles:page/ouvrir", "dialog show @s $(d)")
RETOUR = lambda w=W: bouton(w, "bois", "retour", "Retour", cmd=1)
f("iles:page/accueil", "function iles:joueur/synchro", f"data modify {T} q set value {{}}", f"execute store result {T} q.j int 1 run {sc} get @s iles.id", f"execute store result {T} q.n int 1 run {sc} get @s iles.ile",
  f"execute if score @s iles.role matches 0 run function iles:page/sans with {T} q", f"execute if score @s iles.role matches 1.. run function iles:page/avec with {T} q", "function iles:page/montrer")
f("iles:page/sans", poser_page(page("Pas encore d'île ?", [texte({"text": f"{NOM} : ", "color": "#7CC8F0"}, "Un aventurier sans île, c'est un oiseau sans branche ! Je peux t'en offrir une : un grand arbre, une mare, et un coffre qui se remplit tout seul de pierre et de minerais. Tu préfères la compagnie ? Demande à un joueur de t'accueillir sur la sienne.")],
    [bouton(W, "vert", "ile", "Créer mon île", cmd=2, aide="Une île rien qu'à toi, tout de suite"), bouton(W, "bleu", "membres", "Rejoindre une île", cmd=5, aide="Les îles des joueurs connectés, et tes invitations")], 2)),
  f"execute if data {BASE} joueurs.j$(j).inv[0] run " + corps(texte({"text": "Quelqu'un t'invite sur son île ! Regarde dans « Rejoindre une île ».", "color": VERT})))
f("iles:page/avec", f"data modify {T} q.nom set from {BASE} iles.i$(n).nom", f"execute store result score #m {V} run data get {BASE} iles.i$(n).membres", f"{sc} add #m {V} 1", f"execute store result score #k {V} run data get {BASE} iles.i$(n).dem", f"execute store result {T} q.m int 1 run {sc} get #m {V}", f"execute store result {T} q.k int 1 run {sc} get #k {V}", f"function iles:page/avec_nom with {T} q",
  f"execute if score @s iles.role matches 2 if score #k {V} matches 1.. run function iles:page/avec_demandes with {T} q",
  ajoute(bouton(W, "vert", "ile", "Aller sur mon île", cmd=3)), ajoute(bouton(W, "bleu", "ville", "Retour en ville", cmd=4)), ajoute(bouton(W, "bois", "membres", "Membres", cmd=6, aide="Qui vit ici, qui peut construire")),
  *[f"execute if score @s iles.role matches {r} run " + ajoute(b) for r, l in ((2, (bouton(W, "bois", "plus", "Inviter un joueur", cmd=7), bouton(W, "bois", "fanion", "Arrivée ici", cmd=8, aide="On arrivera sur l'île à l'endroit où tu te tiens"), bouton(W, "rouge", "croix", "Supprimer l'île", cmd=11))), (1, (bouton(W, "rouge", "croix", "Quitter l'île", cmd=9),))) for b in l])
f("iles:page/avec_nom", poser_page(page("Île de $(nom)", [texte({"text": "Habitants : ", "color": GRIS}, {"text": "$(m)", "color": OR}, {"text": f" sur {R['membres_max'] + 1}     Terrain : ", "color": GRIS}, {"text": f"{2 * DEMI} x {2 * DEMI} blocs", "color": OR})], [], 2)))
f("iles:page/avec_demandes", corps(texte({"text": "$(k) demande(s) pour rejoindre l'île : ouvre « Membres ».", "color": VERT})))
# rejoindre
f("iles:page/rejoindre", poser_page(page("Rejoindre une île", [], [], 1)), f"{sc} set #l {V} 0", f"execute store result {T} q.j int 1 run {sc} get @s iles.id", f"function iles:page/invitations with {T} q", f"execute as @a[scores={{iles.role=2}}] if score #l {V} matches ..19 run function iles:page/rejoindre_un",
  f"execute if score #l {V} matches 0 run " + corps(texte("Aucun propriétaire d'île n'est connecté. Reviens plus tard, ou crée la tienne !")), f"execute if score #l {V} matches 1.. run " + corps(texte("Choisis une île. Son propriétaire recevra ta demande et pourra l'accepter.")), ajoute(RETOUR(196)), "function iles:page/montrer")
f("iles:page/invitations", f"data modify {T} l set value []", f"data modify {T} l set from {BASE} joueurs.j$(j).inv", f"execute if data {T} l[0] run function iles:page/invitation_un with {T} l[0]")
f("iles:page/invitation_un", ajoute(bouton(196, "vert", "lettre", "$(nom)", " t'invite", cmd="$(n)25", aide="Accepter l'invitation")), f"{sc} add #l {V} 1", f"data remove {T} l[0]", f"execute if data {T} l[0] run function iles:page/invitation_un with {T} l[0]")
f("iles:page/rejoindre_un", f"data modify {T} u set value {{}}", f"execute store result {T} u.n int 1 run {sc} get @s iles.ile", f"function iles:page/rejoindre_nom with {T} u", f"{sc} add #l {V} 1")
f("iles:page/rejoindre_nom", f"data modify {T} u.nom set from {BASE} iles.i$(n).nom", f"function iles:page/rejoindre_ligne with {T} u")
f("iles:page/rejoindre_ligne", ajoute(bouton(196, "bleu", "ile", "Île de ", "$(nom)", cmd="$(n)21", aide="Demander à rejoindre")))
# inviter
f("iles:page/inviter", PROPRIO, poser_page(page("Inviter un joueur", [], [], 1)), f"{sc} set #l {V} 0", f"execute as @a[scores={{iles.role=0,iles.id=1..}}] if score #l {V} matches ..19 run function iles:page/inviter_un",
  f"execute if score #l {V} matches 0 run " + corps(texte("Tous les joueurs connectés ont déjà une île.")), f"execute if score #l {V} matches 1.. run " + corps(texte("Un invité devient membre dès qu'il accepte. Il pourra construire ; tu peux l'en empêcher dans « Membres ».")), ajoute(RETOUR(196)), "function iles:page/montrer")
f("iles:page/inviter_un", f"data modify {T} u set value {{}}", f"execute store result {T} u.j int 1 run {sc} get @s iles.id", f"function iles:page/inviter_nom with {T} u", f"{sc} add #l {V} 1")
f("iles:page/inviter_nom", f"data modify {T} u.nom set from {BASE} joueurs.j$(j).nom", f"function iles:page/inviter_ligne with {T} u")
f("iles:page/inviter_ligne", ajoute(bouton(196, "bleu", "plus", "$(nom)", cmd="$(j)22", aide="Envoyer une invitation")))
# membres
f("iles:page/membres", "execute unless score @s iles.ile matches 1.. run return run function iles:page/accueil", f"data modify {T} q set value {{}}", f"execute store result {T} q.n int 1 run {sc} get @s iles.ile", f"function iles:page/membres_ici with {T} q", ajoute(RETOUR()), ajoute(creux(100)), ajoute(creux(100)), "function iles:page/montrer")
f("iles:page/membres_ici", poser_page(page("Membres de l'île", [], [], 3)), f"data modify {T} q.nom set from {BASE} iles.i$(n).nom", f"function iles:page/membres_proprio with {T} q",
  f"data modify {T} l set from {BASE} iles.i$(n).dem", f"execute if score @s iles.role matches 2 if data {T} l[0] run function iles:page/demande_un with {T} l[0]", f"data modify {T} l set from {BASE} iles.i$(n).membres", f"execute if data {T} l[0] run function iles:page/membre_un with {T} l[0]")
f("iles:page/membres_proprio", ajoute(bouton(W, "bois", "ile", ("$(nom)", OR))), ajoute(bouton(100, "creux", None, ("Propriétaire", OR))), ajoute(creux(100)))
SUITE = lambda n: [f"data remove {T} l[0]", f"execute if data {T} l[0] run function iles:page/{n} with {T} l[0]"]
f("iles:page/demande_un", ajoute(bouton(W, "bleu", "lettre", "$(nom)", aide="Demande à rejoindre l'île")), ajoute(bouton(100, "vert", "oui", "Accepter", cmd="$(j)23")), ajoute(bouton(100, "rouge", "croix", "Refuser", cmd="$(j)24")), SUITE("demande_un"))
f("iles:page/membre_un", ajoute(bouton(W, "bois", "membres", "$(nom)")), f"{sc} set #b {V} $(b)",
  *[f"execute if score #b {V} matches {v} run " + ("execute " + f"{q} score @s iles.role matches 2 run " if q else "") + ajoute(b) for v, q, b in (
    (1, "if", bouton(100, "vert", "pioche", "Construit", cmd="$(j)26", aide="Cliquer pour ne plus le laisser construire")), (0, "if", bouton(100, "creux", "pioche", ("Regarde", GRIS), cmd="$(j)26", aide="Cliquer pour le laisser construire")),
    (1, "unless", bouton(100, "creux", "pioche", "Construit")), (0, "unless", bouton(100, "creux", "pioche", ("Regarde", GRIS))))],
  "execute if score @s iles.role matches 2 run " + ajoute(bouton(100, "rouge", "croix", "Exclure", cmd="$(j)27")), "execute unless score @s iles.role matches 2 run " + ajoute(creux(100)), SUITE("membre_un"))
# confirmations
def confirmer(titre, t, non, oui, cmd): return poser_page(page(titre, [texte(t)], [bouton(W, "bois", "retour", "Non, revenir", cmd=non), bouton(W, "rouge", "croix", oui, cmd=cmd)], 2))
f("iles:page/supprimer", PROPRIO, confirmer("Supprimer ton île ?", {"text": "Tes constructions et tes coffres seront perdus, et tous les membres partiront. Vide tes coffres avant !", "color": ROUGE}, 1, "Oui, supprimer", 12), "function iles:page/montrer")
f("iles:page/quitter", "execute unless score @s iles.role matches 1 run return run function iles:page/accueil", confirmer("Quitter cette île ?", {"text": "Tu ne pourras plus y aller, sauf si le propriétaire t'accepte à nouveau.", "color": ROUGE}, 1, "Oui, quitter", 10), "function iles:page/montrer")
f("iles:page/exclure", PROPRIO, f"execute unless data {BASE} iles.i$(n).membres[{{j:$(t)}}] run return run function iles:page/membres", f"data modify {T} a.nom set from {BASE} joueurs.j$(t).nom", f"function iles:page/exclure_nom with {T} a", "function iles:page/montrer")
f("iles:page/exclure_nom", confirmer("Exclure $(nom) ?", {"text": "$(nom) quittera l'île tout de suite. Ce qu'il y a dans les coffres reste ici.", "color": ROUGE}, 6, "Oui, exclure", "$(t)28"))

# ---------------------------------------------------------------- la ville : Brumelin, le bout du ponton, le cristal
Q = R["bout_du_ponton"]; QUAI = f"x={Q['x']},y={Q['y']},z={Q['z']},dx={Q['dx']},dy={Q['dy']},dz={Q['dz']},gamemode=!spectator"
CR = {tuple(map(int, k.split())): v for k, v in json.loads((ICI / "donnees/cristal.json").read_text()).items()}; LUM = [(2, 302, 203), (2, 308, 203)]
FO = {tuple(map(int, k.split())): v for k, v in json.loads((ICI / "donnees/fontaine.json").read_text()).items()}
def sol(x, y, z):
    """Le même mélange que le reste de la place."""
    if y >= 300: return "air"
    if y == 298: return "dirt"
    q = int(hashlib.md5(f"{x},{z}".encode()).hexdigest()[:6], 16) % 100; return "smooth_stone" if q < 45 else "polished_diorite" if q < 88 else "diorite"
SOL = {p: sol(*p) for p in FO}
# le comptoir de Brumelin, dans le style des étals de la place : il est derrière, on lui parle par-dessus
CO = {}
for x in range(-6, -1):
    CO[x, 300, 208] = "stripped_spruce_log[axis=y]" if x in (-6, -2) else ("barrel[facing=north,open=false]" if x == -4 else "spruce_planks")
    laine = "green_wool" if x % 2 == 0 else "white_wool"
    for z in (207, 208): CO[x, 303, z] = laine
    for z in (209, 210, 211): CO[x, 304, z] = laine
for x in (-6, -2):
    for y in (301, 302): CO[x, y, 208] = "dark_oak_fence"
    for y in (300, 301, 302, 303): CO[x, y, 211] = "dark_oak_fence"
CO[-5, 301, 208] = "lantern[hanging=false,waterlogged=false]"; CO[-3, 301, 208] = "potted_oxeye_daisy"
ox, oz = Q["x"] + 1.5, Q["z"] + 5.2
f("iles:decor/charger", 'execute if data storage iles:base {decor:"retire"} run return 0', 'execute if data storage iles:base {decor:"@V@"} run return 0', "schedule function iles:decor/poser 5s replace")
COINS = [(-21, 192), (-21, 208), (-21, 226), (-5, 192), (-5, 208), (-5, 226), (12, 192), (12, 208), (12, 226)]
def attendre(ici, suite): return [f"{OW} run forceload add -21 192 13 227", *[f"{OW} unless loaded {x} 300 {z} run return run schedule function iles:decor/{ici} 2s replace" for x, z in COINS], f"schedule function iles:decor/{suite} 2s replace"]
f("iles:decor/installer", "# Enlève le cristal et la fontaine, pose Brumelin, son comptoir et le bout du ponton.   /function iles:decor/installer", "function iles:decor/poser")
f("iles:decor/poser", attendre("poser", "poser_suite"))
F["iles:decor/poser_suite"] = [f"{OW} run {l}" for l in ["kill @e[tag=iles.ville]", *[f"setblock {x} {y} {z} minecraft:air" for x, y, z in sorted(CR, key=lambda p: -p[1])], *[f"setblock {x} {y} {z} minecraft:light[level=15]" for x, y, z in LUM], *[f"setblock {x} {y} {z} minecraft:{b}" for (x, y, z), b in sorted(SOL.items(), key=lambda q: -q[0][1])], *[f"setblock {x} {y} {z} minecraft:{b}" for (x, y, z), b in sorted(CO.items(), key=lambda q: q[0][1])],
    f'summon minecraft:mannequin {PNJ} {{Tags:["iles.ville","iles.corps"],Rotation:[{P["orientation"]}f,0f],Invulnerable:1b,immovable:1b,Silent:1b,hide_description:1b,profile:{{texture:"iles:entity/brumelin",model:"wide"}},pose:"standing"}}',
    f'summon minecraft:interaction {PNJ} {{Tags:["iles.ville","iles.pnj"],width:1.4f,height:2.2f,response:1b}}',
    f'summon minecraft:text_display {n3(P["x"])} {P["y"] + 2.35} {n3(P["z"])} {{Tags:["iles.ville"],billboard:"center",view_range:.5f,background:0,shadow:1b,line_width:240,text:[{{text:"{NOM}\\n",color:"#7CC8F0",bold:true}},{{text:"Clic droit : îles personnelles",color:"#FFE8A0"}}],transformation:{{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[.8f,.8f,.8f],right_rotation:[0f,0f,0f,1f]}}}}',
    f'summon minecraft:item_display {ox:g} 302.6 {oz:g} {{Tags:["iles.ville","iles.tourne"],view_range:1.5f,teleport_duration:3,brightness:{{sky:15,block:15}},item_display:"fixed",item:{{id:"minecraft:stick",count:1,components:{{"minecraft:item_model":"iles:ile_de_poche"}}}},transformation:{{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[3.6f,3.6f,3.6f],right_rotation:[0f,0f,0f,1f]}}}}',
    f'summon minecraft:text_display {ox:g} 304.7 {oz:g} {{Tags:["iles.ville"],billboard:"center",view_range:.8f,background:0,shadow:1b,brightness:{{sky:15,block:15}},text:[{{text:"Mon île\\n",color:"#9BE070",bold:true}},{{text:"Avance au bout du ponton",color:"#C8ECFA"}}],transformation:{{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.1f,1.1f,1.1f],right_rotation:[0f,0f,0f,1f]}}}}']] + ['data modify storage iles:base decor set value "@V@"', "schedule function iles:decor/relacher 8s replace"]
f("iles:decor/relacher", f"{OW} run forceload remove -21 192 13 227")
f("iles:decor/retirer", "# Remet le cristal et la fontaine, enlève Brumelin. Les îles des joueurs ne changent pas.   /function iles:decor/retirer", 'data modify storage iles:base decor set value "retire"', *[f"schedule clear iles:decor/{x}" for x in ("poser", "poser_suite", "relacher")], "function iles:decor/retirer_attente")
f("iles:decor/retirer_attente", attendre("retirer_attente", "retirer_suite"))
F["iles:decor/retirer_suite"] = [f"{OW} run kill @e[tag=iles.ville]", *[f"{OW} run setblock {x} {y} {z} minecraft:air" for x, y, z in LUM], *[f"{OW} run setblock {x} {y} {z} minecraft:air" for x, y, z in sorted(CO, key=lambda p: -p[1])], *[f"{OW} run setblock {x} {y} {z} minecraft:{b}" for (x, y, z), b in sorted(FO.items(), key=lambda q: ("water" in q[1], q[0][1]))], *[f"{OW} run setblock {x} {y} {z} minecraft:{b}" for (x, y, z), b in CR.items()], "schedule function iles:decor/relacher 8s replace"]
f("iles:pnj/clic", f"data modify {T} pu set from entity @s interaction.player", "data remove entity @s interaction", "execute as @a[distance=..12] at @s run function iles:pnj/est_ce_lui")
f("iles:pnj/est_ce_lui", f"data modify {T} pv set from {T} pu", f"execute store success score #d {V} run data modify {T} pv set from entity @s UUID", f"execute if score #d {V} matches 1 run return 0", "execute unless score @s iles.id matches 1.. run return 0", "playsound minecraft:entity.villager.yes neutral @s ~ ~ ~ .6 .8", "function iles:couper", "function iles:page/accueil")
f("iles:quai", "tag @s add iles.quai", "execute unless score @s iles.id matches 1.. run return 0", "function iles:joueur/synchro", "execute if score @s iles.ile matches 1.. run return run function iles:aller", "function iles:couper", "schedule function iles:quai_couper 12t replace", "function iles:page/accueil")
f("iles:quai_couper", "# Le joueur glisse encore un peu en arrivant : on coupe à nouveau l'annonce une fois arrêté.", "execute as @a[tag=iles.quai] at @s unless dimension iles:ciel run function iles:couper")

# ---------------------------------------------------------------- démarrage et horloge
f("iles:charger", "# Au démarrage du serveur et après chaque /reload.", *[f"scoreboard objectives add iles.{o} dummy" for o in ("var", "id", "ile", "role", "b", "n", "cx", "cz", "attente")], "scoreboard objectives add iles trigger", "scoreboard objectives add iles.clic minecraft.used:minecraft.carrot_on_a_stick", "scoreboard objectives add iles.quitte minecraft.custom:minecraft.leave_game",
  *[f"{sc} set #{n} {V} {n}" for n in (10, 20, 100, 1000, 1200)], f"{sc} set #pas {V} {PAS}", f"{sc} add #h {V} 0", f"{sc} add #dernier iles.id 0", f"{sc} add #derniere iles.ile 0", f"execute unless data {BASE} joueurs run data merge {BASE} {{joueurs:{{}},iles:{{}},supprimees:{{}},chantiers:[]}}", f"execute if data {BASE} chantiers[0] run schedule function iles:creer/chantier 2s replace", "function iles:decor/charger")
VILLE = f"{OW} positioned {PNJ}"
f("iles:tick", f"{sc} add #h {V} 1", f"{sc} operation #m {V} = #h {V}", f"{sc} operation #m {V} %= #10 {V}",
  "execute as @a[scores={iles.clic=1..}] at @s run function iles:objet/clic", "execute as @a[scores={iles=1..}] at @s run function iles:clic", f"{VILLE} if entity @a[distance=..12] as @e[type=minecraft:interaction,tag=iles.pnj,distance=..2] if data entity @s interaction at @s run function iles:pnj/clic",
  f"{VILLE} if entity @a[distance=..64] as @e[type=minecraft:item_display,tag=iles.tourne,distance=..40] at @s run rotate @s ~1.5 ~",
  f"execute if score #m {V} matches 0 as @a at @s run function iles:joueur/suivre", f"execute if score #m {V} matches 2 in iles:ciel as @a[distance=0..] at @s run function iles:joueur/sur_ile", f"execute if score #m {V} matches 4 run function iles:tick_ville", f"execute if score #m {V} matches 6 at @a as @e[type=minecraft:item,distance=..10] if items entity @s contents {M} run kill @s", f"execute if score #m {V} matches 6 at @a as @e[type=minecraft:item,distance=..10] if items entity @s contents {GENOBJ} run kill @s",
  f"execute if score #m {V} matches 8 run function iles:tick_generateur")
f("iles:tick_ville", f"{OW} as @a[tag=!iles.quai,{QUAI}] at @s run function iles:quai", f"execute as @a[tag=iles.quai] at @s unless entity @s[{QUAI}] run tag @s remove iles.quai", f"execute as @a[tag=iles.quai] at @s unless dimension minecraft:overworld run tag @s remove iles.quai",
  f"{VILLE} as @e[type=minecraft:mannequin,tag=iles.corps,distance=..2] at @s if entity @p[distance=..8,gamemode=!spectator] facing entity @p eyes run rotate @s ~ ~", f"{OW} positioned {ox:g} 302.6 {oz:g} if entity @a[distance=..40] run particle minecraft:end_rod ~ ~.4 ~ .9 .7 .9 .005 2")
f("iles:tick_generateur", f"{sc} operation #g {V} = #h {V}", f"{sc} operation #g {V} %= #20 {V}", f"execute if score #g {V} matches 8 in iles:ciel as @e[type=minecraft:marker,tag=iles.generateur,distance=0..] at @s if entity @a[distance=..200,gamemode=!spectator] run function iles:generateur/case")

# ---------------------------------------------------------------- le zip
pack = {"pack.mcmeta": js({"pack": {"description": "PortalRush : les îles personnelles", "min_format": 107, "max_format": 9999}}).encode()}
ver = hashlib.sha1(js([F["iles:decor/poser_suite"]]).encode()).hexdigest()[:10]
for n, l in F.items(): pack[f"data/iles/function/{n[5:]}.mcfunction"] = ("\n".join(l) + "\n").replace("@V@", ver).encode()
pack["data/minecraft/tags/function/load.json"] = js({"values": ["iles:charger"]}).encode(); pack["data/minecraft/tags/function/tick.json"] = js({"values": ["iles:tick"]}).encode()
pack["data/iles/loot_table/generateur.json"] = js({"type": "minecraft:chest", "pools": [{"rolls": 1, "entries": [{"type": "minecraft:item", "name": "minecraft:" + k, "weight": v} for k, v in GEN.items()]}]}).encode()
pack["data/iles/tags/block/ancien_generateur.json"] = js({"values": ["minecraft:" + k for k in ANCIENS]}).encode()
pack["data/iles/dimension_type/ciel.json"] = (ICI / "donnees/dimension.json").read_bytes(); pack["data/iles/worldgen/noise_settings/vide.json"] = (ICI / "donnees/vide.json").read_bytes()
pack["data/iles/dimension/ciel.json"] = js({"type": "iles:ciel", "generator": {"type": "minecraft:noise", "settings": "iles:vide", "biome_source": {"type": "minecraft:fixed", "biome": "minecraft:plains"}}}).encode()
S = ICI / "sortie"; S.mkdir(exist_ok=True)
with zipfile.ZipFile(S / "portalrush-iles.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for n in sorted(pack): z.writestr(zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)), pack[n], zipfile.ZIP_DEFLATED)
import re
appels = {m for l in F.values() for x in l for m in re.findall(r"function (iles:[a-z_/]+)", x)}
print(len(F), "fonctions, décor", ver, "| manquantes :", sorted(appels - set(F)), "| jamais appelées :", sorted(set(F) - appels - {"iles:tick", "iles:charger"}))
