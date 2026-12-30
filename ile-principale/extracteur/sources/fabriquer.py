#!/usr/bin/env python3
"""L'extracteur, les cristaux d'affinité, Facette et la table de sertissage.
python images.py, puis python fabriquer.py  ->  sortie/portalrush-extracteur.zip   (Python seul)

reglages.json : prix, durée, rendement, niveaux, places. donnees/terrain.json : les blocs d'avant, pour « retirer ».
La machine est faite de deux vrais coffres autour d'une barrière ; un marqueur tourné comme elle la fait vivre : ^1 = entrée, ^-1 = sortie.
"""
import hashlib, json, zipfile
from pathlib import Path
ICI = Path(__file__).resolve().parent; R = json.loads((ICI / "reglages.json").read_text(encoding="utf-8"))
F = {}; V = "ext.var"; sc = "scoreboard players"; T = "storage extracteur:tmp"; OW = "execute in minecraft:overworld"
js = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")); n3 = lambda v: f"{v:.3f}"
PRIX, DUREE, PTS, NMAX, COUT = R["prix"], R["secondes_par_objet"], R["points_par_cristal"], R["niveaux_max"], R["cristaux_par_niveau"]
beau = lambda n: f"{n:,}".replace(",", " ")
P, TB = R["pnj"], R["table"]; NOM = P["nom"]; PNJ = f"{n3(P['x'])} {P['y']}.0 {n3(P['z'])}"; TAB = f"{n3(TB['x'])} {TB['y']}.0 {n3(TB['z'])}"
EL = {"nether": ("Nether", "#ff7a33", "\ue100"), "end": ("End", "#c58bff", "\ue101"), "sift": ("Sift", "#ff8fa8", "\ue102"), "sculk": ("Sculk", "#2fd6dc", "\ue103")}
GRIS, OR, VERT, ROUGE = "#D8DDE6", "#FFD76A", "#9BE070", "#FF9080"
def f(nom, *l):
    r = []
    for x in l: r += x if isinstance(x, list) else [x]
    F[nom] = [("$" if "$(" in x and x[0] not in "#$" else "") + x for x in r]
tx = lambda t, coul=GRIS, **k: {"text": t, "color": coul, **k}
def dire(*t): return "tellraw @s " + js(["", tx(f"{NOM} : ", "#C58BFF", bold=True), *[x if isinstance(x, dict) else tx(x) for x in t]])
barre = lambda t, coul: "title @s actionbar " + js(tx(t, coul))
son = lambda s, v=1, p=1, qui="@s": f"playsound minecraft:{s} master {qui} ~ ~ ~ {v} {p}"
NON = son("block.note_block.bass", .7, .7)
SOURCE = json.loads((ICI / "donnees/terrain.json").read_text()) if (ICI / "donnees/terrain.json").exists() else {}

# ---------------------------------------------------------------- les objets
def comp(modele, nom, coul, lore, data, **k):
    return {"minecraft:item_model": f"extracteur:{modele}", "minecraft:item_name": {"text": nom, "color": coul}, "minecraft:lore": [x if isinstance(x, list) else {"text": x, "color": GRIS, "italic": False} for x in lore], "minecraft:custom_data": data, **k}
C_EXT = comp("extracteur", "Extracteur", "#E8B060", ["Clic droit sur ton île personnelle : le lancer.", "Il s'installe là où il tombe.", "Change l'équipement à affinités en cristaux."], {"extracteur": True},
             **{"minecraft:max_stack_size": 1, "minecraft:rarity": "epic", "minecraft:unbreakable": {}, "minecraft:tooltip_display": {"hidden_components": ["minecraft:unbreakable"]}})
def icone(e): return {"text": EL[e][2], "font": "affinites:icones", "color": "white", "italic": False}
C_CR = {e: comp(f"cristal_{e}", f"Cristal {n}", c, [["", icone(e), {"text": f" Affinité {n}", "color": c, "italic": False}], "Ajoute des points d'affinité à un équipement " + n + ",", "à la table de sertissage de l'Artisanat."], {"cristal": e}, **{"minecraft:rarity": "uncommon"}) for e, (n, c, i) in EL.items()}
M_EXT = "minecraft:carrot_on_a_stick[minecraft:custom_data~{extracteur:1b}]"
snbt = lambda o: js(o).replace('"extracteur":true', "extracteur:1b")
ITEM_EXT = "minecraft:carrot_on_a_stick[" + ",".join(f"{k}={snbt(v)}" for k, v in C_EXT.items()) + "]"
DONNEE_EXT = f'{{id:"minecraft:carrot_on_a_stick",count:1,components:{snbt(C_EXT)}}}'
ENTREE, SORTIE = "Entrée : équipement à affinités", "Sortie : cristaux"

# ---------------------------------------------------------------- lancer
ANCRE = "execute if items entity @s weapon.{m} " + M_EXT
f("lancer", "# Clic droit avec un bâton à carotte : est-ce un extracteur ?", f"{sc} set @s ext.clic 0", f"execute unless items entity @s weapon.* {M_EXT} run return 0",
  "execute unless dimension iles:ciel run return run " + barre("Lance-le sur ton île personnelle", OR), "execute unless score @s iles.ile matches 1.. run return run " + barre("Il te faut une île personnelle", OR),
  "execute unless score @s iles.b matches 1 run return run " + barre("Le propriétaire ne t'a pas encore laissé construire ici", ROUGE),
  f"{sc} set #main {V} 0", f"execute if items entity @s weapon.mainhand {M_EXT} run {sc} set #main {V} 1", f"execute if score #main {V} matches 1 run item replace entity @s weapon.mainhand with minecraft:air", f"execute if score #main {V} matches 0 run item replace entity @s weapon.offhand with minecraft:air",
  "function extracteur:lancer/orienter", "execute anchored eyes positioned ^ ^ ^.4 run summon minecraft:marker ~ ~ ~ {Tags:[\"ext.a\"]}", "execute anchored eyes positioned ^ ^ ^1.4 run summon minecraft:marker ~ ~ ~ {Tags:[\"ext.b\"]}",
  f"data modify {T} j set value {{}}", *[x for i, k in enumerate("xyz") for x in (f"data modify {T} j.{k} set from entity @n[type=minecraft:marker,tag=ext.a] Pos[{i}]", f"execute store result score #a {V} run data get entity @n[type=minecraft:marker,tag=ext.a] Pos[{i}] 1000",
    f"execute store result score #b {V} run data get entity @n[type=minecraft:marker,tag=ext.b] Pos[{i}] 1000", f"{sc} operation #b {V} -= #a {V}", *([f"{sc} add #b {V} 250"] if k == "y" else []), f"execute store result {T} j.m{k} double 0.0006 run {sc} get #b {V}")],
  "kill @e[type=minecraft:marker,tag=ext.a,distance=..4]", "kill @e[type=minecraft:marker,tag=ext.b,distance=..4]", f"function extracteur:lancer/jeter with {T} j", f"{sc} operation @n[type=minecraft:item,tag=ext.neuf] ext.qui = @s iles.id",
  f"{sc} operation @n[type=minecraft:item,tag=ext.neuf] ext.dir = #dir {V}", "tag @e[type=minecraft:item,tag=ext.neuf,distance=..8] remove ext.neuf", son("entity.snowball.throw", 1, .6))
f("lancer/orienter", "# #dir : 0 sud, 1 ouest, 2 nord, 3 est ; là où le joueur regarde.", f"execute store result score #dir {V} run data get entity @s Rotation[0]", f"{sc} add #dir {V} 765", f"{sc} operation #dir {V} /= #90 {V}", f"{sc} operation #dir {V} %= #4 {V}")
f("lancer/jeter", f'summon minecraft:item $(x) $(y) $(z) {{Tags:["ext.vol","ext.neuf"],PickupDelay:32767,Invulnerable:1b,Motion:[$(mx)d,$(my)d,$(mz)d],Item:{DONNEE_EXT}}}')
f("vol/jete", "# Jeté avec la touche « jeter » : même chose qu'un clic droit, si son lanceur a le droit de construire ici.", "tag @s add ext.vu", f"{sc} set #qui {V} 0", f"execute on origin if entity @s[type=minecraft:player] if score @s iles.b matches 1 if score @s iles.ile matches 1.. run function extracteur:vol/jeteur",
  f"execute if score #qui {V} matches 0 run return 0", "tag @s add ext.vol", f"{sc} operation @s ext.qui = #qui {V}", f"{sc} operation @s ext.dir = #dir {V}", "data merge entity @s {PickupDelay:32767,Invulnerable:1b}")
f("vol/jeteur", f"{sc} operation #qui {V} = @s iles.id", "function extracteur:lancer/orienter")
f("vol/tour", f"{sc} add @s ext.t 1", "particle minecraft:wax_on ~ ~.2 ~ .1 .1 .1 0 1", f"execute store result score #y {V} run data get entity @s Pos[1]", f"execute if score #y {V} matches ..20 run return run function extracteur:vol/rendre", "execute if score @s ext.t matches 200.. run return run function extracteur:vol/rendre",
  "execute if score @s ext.t matches 4.. if data entity @s {OnGround:1b} align xyz positioned ~.5 ~ ~.5 run function extracteur:vol/atterrir")
f("vol/atterrir", "# Posé sur une dalle ou un tapis, la case du dessus convient.", f"{sc} set #ok {V} 0", f"{sc} operation #dir {V} = @s ext.dir", "function extracteur:poser/essayer", f"execute if score #ok {V} matches 0 positioned ~ ~1 ~ run function extracteur:poser/essayer",
  f"execute if score #ok {V} matches 1 run return run kill @s", f"{sc} set #serre {V} 1", "function extracteur:vol/rendre")
f("vol/rendre", f"{sc} operation #qui {V} = @s ext.qui", f"{sc} set #rendu {V} 0", f"execute as @a if score @s iles.id = #qui {V} at @s run function extracteur:vol/rendu", f"{sc} set #serre {V} 0", f"execute if score #rendu {V} matches 1 run return run kill @s",
  "# Son lanceur est parti : l'objet attend par terre.", "tag @s remove ext.vol", "data merge entity @s {PickupDelay:0s}")
f("vol/rendu", f"{sc} set #rendu {V} 1", f"give @s {ITEM_EXT}", f"execute if score #serre {V} matches 1 run " + barre("Pas assez de place : il faut 3 cases libres côte à côte", ROUGE), f"execute if score #serre {V} matches 0 run " + barre("Ton extracteur t'est revenu", OR), NON)

# ---------------------------------------------------------------- poser
DIRS = [(0, "north"), (90, "east"), (180, "south"), (270, "west")]
f("poser/essayer", *[f"execute if score #dir {V} matches {d} rotated {y} 0 run function extracteur:poser/voir" for d, (y, _) in enumerate(DIRS)])
f("poser/voir", *[f"execute positioned {p} unless block ~ ~ ~ #minecraft:replaceable run return 0" for p in ("~ ~ ~", "^1 ^ ^", "^-1 ^ ^", "~ ~1 ~", "^1 ^1 ^", "^-1 ^1 ^")],
  "# Pas contre, ni sur, ni sous une autre machine : ses coffres ne s'ouvriraient plus.", *[f"execute positioned ~ ~{d} ~ if entity @e[type=minecraft:marker,tag=ext.machine,distance=..2.3] run return 0" for d in (-1, 1)],
  f"{sc} set #ok {V} 1", *[f"execute if score #dir {V} matches {d} run function extracteur:poser/blocs {{f:\"{fc}\",r:{y},m:{(y + 180) % 360}}}" for d, (y, fc) in enumerate(DIRS)])
def coffre(nom): return 'minecraft:chest[facing=$(f),type=single,waterlogged=false]{CustomName:{text:"' + nom + '"}}'
def affiche(p, tags, texte, e, vue): return f'summon minecraft:text_display {p} {{Tags:["ext.piece","ext.neuf",{tags}],billboard:"center",view_range:{vue}f,background:0,shadow:1b,line_width:240,brightness:{{sky:15,block:15}},text:{texte},transformation:{{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[{e}f,{e}f,{e}f],right_rotation:[0f,0f,0f,1f]}}}}'
def montre(p, tags, modele, r=0, e=1, clair=None): return f'summon minecraft:item_display {p} {{Tags:[{tags}],Rotation:[{r}f,0f],view_range:1f,teleport_duration:3,' + (f"brightness:{{sky:15,block:{clair}}}," if clair else "") + f'item_display:"none",item:{{id:"minecraft:stick",count:1,components:{{"minecraft:item_model":"extracteur:{modele}"}}}},transformation:{{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[{e}f,{e}f,{e}f],right_rotation:[0f,0f,0f,1f]}}}}'
VIDE = js([tx("Extracteur\n", "#E8B060", bold=True), tx("Mets un équipement à affinités dans l'entrée", GRIS)])
f("poser/blocs", "setblock ~ ~ ~ minecraft:barrier", f"execute positioned ^1 ^ ^ run setblock ~ ~ ~ {coffre(ENTREE)}", f"execute positioned ^-1 ^ ^ run setblock ~ ~ ~ {coffre(SORTIE)}",
  'summon minecraft:marker ~ ~ ~ {Tags:["ext.machine","ext.neuf"],Rotation:[$(r)f,0f]}', montre("~ ~.5 ~", '"ext.piece","ext.neuf"', "machine", "$(m)"), montre("~ ~1.62 ~", '"ext.piece","ext.neuf","ext.cristal"', "prisme", 0, .8, 15), affiche("~ ~2.15 ~", '"ext.texte"', VIDE, ".55", ".3"),
  *[f"execute positioned ^{s} ^1.15 ^-.2 run " + affiche("~ ~ ~", '"ext.nom"', js(tx(t, coul)), ".5", ".2") for s, t, coul in ((1, "Entrée", OR), (-1, "Sortie", VERT))],
  f"{sc} add #dernier ext.m 1", f"execute as @e[tag=ext.neuf,distance=..4] run {sc} operation @s ext.m = #dernier ext.m", f"{sc} set @e[type=minecraft:marker,tag=ext.neuf,distance=..4] ext.t 0", f"{sc} set @e[type=minecraft:marker,tag=ext.neuf,distance=..4] ext.e 0", "tag @e[tag=ext.neuf,distance=..4] remove ext.neuf",
  son("block.anvil.land", .5, 1.3, "@a[distance=..24]"), son("block.amethyst_block.chime", 1, .8, "@a[distance=..24]"), "particle minecraft:poof ~ ~.5 ~ .9 .4 .5 0.02 25")

# ---------------------------------------------------------------- la machine
mien = lambda sel, cmd: f"execute positioned ~ ~1 ~ as @e[{sel},distance=..3] if score @s ext.m = #m {V} run {cmd}"
f("machine/tour", "# Un coffre cassé démonte la machine et rend l'extracteur.", f"{sc} set #casse {V} 0", *[f"execute positioned ^{s} ^ ^ unless block ~ ~ ~ minecraft:chest run {sc} set #casse {V} 1" for s in (1, -1)], f"execute if score #casse {V} matches 1 run function extracteur:machine/demonter")
f("machine/demonter", f"{sc} operation #m {V} = @s ext.m", *[f"execute positioned ^{s} ^ ^ if block ~ ~ ~ minecraft:chest run setblock ~ ~ ~ minecraft:air destroy" for s in (1, -1)], "execute if block ~ ~ ~ minecraft:barrier run setblock ~ ~ ~ minecraft:air",
  *[f'execute as @e[type=minecraft:item,distance=..5] if items entity @s contents minecraft:chest[minecraft:custom_name={{text:"{n}"}}] run kill @s' for n in (ENTREE, SORTIE)], mien("tag=ext.piece", "kill @s"),
  f"summon minecraft:item ~ ~.4 ~ {{PickupDelay:10s,Tags:[\"ext.vu\"],Item:{DONNEE_EXT}}}", son("block.copper.break", 1, .8, "@a[distance=..24]"), "kill @s")
f("machine/seconde", f"{sc} operation #m {V} = @s ext.m", f"data modify {T} l set value []", f'execute positioned ^1 ^ ^ run data modify {T} l append from block ~ ~ ~ Items[{{components:{{"minecraft:custom_data":{{affinites:{{}}}}}}}}]',
  f"execute unless data {T} l[0] run return run function extracteur:machine/attendre", f"execute store result score #n {V} positioned ^-1 ^ ^ run data get block ~ ~ ~ Items", f"execute if score #n {V} matches 26.. run return run function extracteur:machine/plein",
  "tag @s add ext.actif", f"{sc} set @s ext.e 1", f"{sc} add @s ext.t 1", mien("type=minecraft:item_display,tag=ext.cristal", "tag @s add ext.actif"),
  f"execute if score @s ext.t matches {DUREE}.. run return run function extracteur:machine/extraire", f"execute store result {T} b.n int 1 run {sc} get @s ext.t", f"function extracteur:machine/avance with {T} b",
  son("block.grindstone.use", .18, .7, "@a[distance=..10]"), "particle minecraft:witch ~ ~1.6 ~ .15 .2 .15 0 4", "particle minecraft:smoke ~ ~1.4 ~ .3 .1 .3 0.01 3")
f("machine/avance", f"function extracteur:machine/ecrire with storage extracteur:barres b$(n)")
f("machine/ecrire", mien("type=minecraft:text_display,tag=ext.texte", "data modify entity @s text set value " + js([tx("Extraction\n", "#E8B060", bold=True), tx("$(a)", OR), tx("$(b)", "#5A5060")])))
f("machine/attendre", "execute if score @s ext.e matches 0 run return 0", f"{sc} set @s ext.e 0", f"{sc} set @s ext.t 0", mien("type=minecraft:item_display,tag=ext.cristal", "tag @s remove ext.actif"), mien("type=minecraft:text_display,tag=ext.texte", f"data modify entity @s text set value {VIDE}"))
f("machine/plein", "execute if score @s ext.e matches 2 run return 0", f"{sc} set @s ext.e 2", mien("type=minecraft:item_display,tag=ext.cristal", "tag @s remove ext.actif"), mien("type=minecraft:text_display,tag=ext.texte", "data modify entity @s text set value " + js([tx("Extracteur\n", "#E8B060", bold=True), tx("Sortie pleine : vide le coffre", ROUGE)])))
f("compter", f"# Points de l'objet {{o:...}} rangé dans extracteur:tmp o : #nether, #end, #sift, #sculk.", *[x for e in EL for x in (f"{sc} set #{e} {V} 0", *[y for k in ("affinites", "affinites_bonus") for y in (f"{sc} set #v {V} 0", f"execute if data {T} o.{k}.{e} store result score #v {V} run data get {T} o.{k}.{e}", f"{sc} operation #{e} {V} += #v {V}")])])
f("machine/extraire", f"{sc} set @s ext.t 0", f'data modify {T} o set from {T} l[0].components."minecraft:custom_data"', "function extracteur:compter", f"data modify {T} s set value {{}}", f"data modify {T} s.s set from {T} l[0].Slot", f"function extracteur:machine/retirer with {T} s",
  *[x for e in EL for x in (f"{sc} add #{e} {V} {PTS - 1}", f"{sc} operation #{e} {V} /= #pts {V}", f"execute store result {T} g.n int 1 run {sc} get #{e} {V}", f"execute if score #{e} {V} matches 1.. run function extracteur:machine/donner/{e} with {T} g")],
  mien("type=minecraft:text_display,tag=ext.texte", "data modify entity @s text set value " + js([tx("Extracteur\n", "#E8B060", bold=True), tx("Cristaux prêts dans la sortie", VERT)])), son("block.amethyst_block.break", 1, 1.2, "@a[distance=..16]"), son("block.amethyst_block.resonate", 1, 1.3, "@a[distance=..16]"))
f("machine/retirer", "execute positioned ^1 ^ ^ run item replace block ~ ~ ~ container.$(s) with minecraft:air")
for e, (n, coul, i) in EL.items():
    rgb = [round(int(coul[k:k + 2], 16) / 255, 2) for k in (1, 3, 5)]
    f(f"machine/donner/{e}", f'execute positioned ^-1 ^ ^ run loot insert ~ ~ ~ loot {{type:"minecraft:chest",pools:[{{rolls:$(n),entries:[{{type:"minecraft:loot_table",value:"extracteur:cristal/{e}"}}]}}]}}', f"particle minecraft:dust{{color:{js(rgb)},scale:1.3}} ~ ~1.6 ~ .3 .3 .3 0 14")
f("cristal/tourner", "execute if entity @s[tag=ext.actif] run return run rotate @s ~14 ~", "rotate @s ~1.5 ~")

# ---------------------------------------------------------------- Facette
f("pnj/clic", f"data modify {T} u set from entity @s interaction.player", "data remove entity @s interaction", "execute as @a[distance=..12] at @s run function extracteur:pnj/est_ce_lui")
f("pnj/est_ce_lui", f"data modify {T} v set from {T} u", f"execute store success score #d {V} run data modify {T} v set from entity @s UUID", f"execute if score #d {V} matches 0 run function extracteur:pnj/parler")
f("pnj/parler", "# Un bouton gardé enfoncé clique sans arrêt : seul le premier clic compte.", f"{sc} operation #ecart {V} = #h {V}", f"{sc} operation #ecart {V} -= @s ext.vu", f"{sc} operation @s ext.vu = #h {V}", f"execute if score #ecart {V} matches 0..9 run return 0",
  f"execute unless score @s skycoins >= #prix {V} run return run function extracteur:pnj/sans_argent", f"execute if entity @s[tag=ext.pret] if score @s ext.fin >= #h {V} run return run function extracteur:pnj/payer", "tag @s add ext.pret", f"{sc} operation @s ext.fin = #h {V}", f"{sc} add @s ext.fin 300",
  dire("Mon extracteur change l'équipement à affinités en cristaux. Lance-le sur ton île personnelle, il s'installe tout seul. Il coûte ", tx(f"{beau(PRIX)} Skycoins", OR), ". Clique encore une fois sur moi pour l'acheter."), son("entity.villager.yes", 1, 1.2))
f("pnj/sans_argent", "tag @s remove ext.pret", dire("Un extracteur coûte ", tx(f"{beau(PRIX)} Skycoins", OR), ". Tu en as ", {"score": {"name": "@s", "objective": "skycoins"}, "color": OR}, ". Reviens quand ta bourse sera plus lourde !"), son("entity.villager.no", 1, 1.2))
f("pnj/payer", "tag @s remove ext.pret", f"{sc} operation @s skycoins -= #prix {V}", f"give @s {ITEM_EXT}", dire("Marché conclu ! ", tx(f"-{beau(PRIX)} Skycoins", OR), ". Lance-le sur ton île, puis apporte tes cristaux à la table de sertissage de l'Artisanat."), son("entity.player.levelup", .6, 1.4))
f("pnj/regarder", "execute as @e[type=minecraft:mannequin,tag=ext.corps,distance=..2] at @s if entity @p[distance=..8,gamemode=!spectator] run rotate @s facing entity @p[gamemode=!spectator] eyes")

# ---------------------------------------------------------------- la table de sertissage : une fenêtre par affinité de l'objet tenu
SERTIR = "minecraft:custom_data"
f("table/clic", f"data modify {T} u set from entity @s interaction.player", "data remove entity @s interaction", "execute as @a[distance=..12] at @s run function extracteur:table/est_ce_lui")
f("table/est_ce_lui", f"data modify {T} v set from {T} u", f"execute store success score #d {V} run data modify {T} v set from entity @s UUID", f"execute if score #d {V} matches 1 run return 0", son("block.smithing_table.use", .5, 1.4), "function hdv:discret/couper", "function extracteur:table/page")
f("table/lire", "# L'objet en main : #tenu, #niveau, #cout, et ses points.", f"{sc} set #tenu {V} 0", f"{sc} set #niveau {V} 0", "execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{affinites:{}}] run return 0", f"{sc} set #tenu {V} 1",
  "# Une armure trouvée avant les bonus tire le sien maintenant : le cristal ne doit pas le lui faire perdre.", 'execute if items entity @s weapon.mainhand *[minecraft:equippable,!minecraft:custom_data~{affinites_tire:1b}] run function affinites:bonus/armure {ou:"weapon.mainhand"}',
  f"data modify {T} i set from entity @s SelectedItem", f'data modify {T} o set from {T} i.components."minecraft:custom_data"', "function extracteur:compter", f"execute if data {T} o.cristaux store result score #niveau {V} run data get {T} o.cristaux",
  f"{sc} operation #cout {V} = #niveau {V}", f"{sc} add #cout {V} 1", f"{sc} operation #cout {V} *= #parniveau {V}")
W = 230
def page(corps): return {"type": "minecraft:multi_action", "title": tx("Table de sertissage", OR, bold=True), "external_title": "Table de sertissage", "body": corps, "actions": [], "columns": 1, "can_close_with_escape": True, "pause": False, "after_action": "none"}
texte = lambda *t: {"type": "minecraft:plain_message", "contents": ["", *t], "width": 280}
bouton = lambda lab, cmd, aide: {"label": lab, "width": W, "tooltip": aide, "action": {"type": "minecraft:run_command", "command": f"trigger ext set {cmd}"}}
f("table/page", f"{sc} enable @s ext", "function extracteur:table/lire", f"execute if score #tenu {V} matches 0 run data modify {T} d set value " + js(page([texte(tx("Tiens dans ta main l'arme ou l'armure à renforcer, puis clique sur la table.\n\n"), tx("Un cristal s'ajoute à un équipement qui a déjà son affinité. Il lui faut des cristaux du même élément, tirés d'un extracteur.", "#B8C0CC"))])),
  f"execute if score #tenu {V} matches 1 run function extracteur:table/page_objet", f"data modify {T} d.actions append value " + js(bouton(tx("Fermer", GRIS), 9, "")), f"execute if data {T} msg run data modify {T} d.body append value " + js({"type": "minecraft:plain_message", "contents": "", "width": 280}), f"execute if data {T} msg run data modify {T} d.body[-1].contents set from {T} msg", f"data remove {T} msg", f"function extracteur:table/ouvrir with {T}")
f("table/ouvrir", "dialog show @s $(d)")
f("table/page_objet", f"data modify {T} d set value " + js(page([{"type": "minecraft:item", "item": {"id": "minecraft:stick", "count": 1}, "show_tooltip": True, "show_decorations": False, "width": 32, "height": 32}])), f"data modify {T} d.body[0].item set from {T} i", f"data remove {T} d.body[0].item.Slot",
  f"data modify {T} q set value {{}}", f"execute store result {T} q.n int 1 run {sc} get #niveau {V}", f"execute store result {T} q.c int 1 run {sc} get #cout {V}", f"function extracteur:table/niveau with {T} q", f"execute if score #niveau {V} matches {NMAX}.. run return 0", *[f"execute if score #{e} {V} matches 1.. run function extracteur:table/ligne/{e}" for e in EL])
f("table/niveau", f"data modify {T} d.body append value " + js(texte(tx("Sertissage : "), tx("$(n)", OR), tx(f" sur {NMAX}"))), f"execute if score #niveau {V} matches {NMAX}.. run data modify {T} d.body append value " + js(texte(tx("Cet équipement est au maximum.", VERT))), f"execute if score #niveau {V} matches ..{NMAX - 1} run data modify {T} d.body append value " + js(texte(tx("Prochain point d'affinité : "), tx("$(c)", OR), tx(" cristaux du même élément."))))
for k, (e, (n, coul, i)) in enumerate(EL.items(), 1):
    CR = f'minecraft:amethyst_shard[minecraft:custom_data~{{cristal:"{e}"}}]'
    f(f"table/ligne/{e}", f"execute store result score #a {V} run clear @s {CR} 0", f"execute store result {T} q.a int 1 run {sc} get #a {V}", f"function extracteur:table/ligne/{e}_mettre with {T} q")
    for ok, sig, cl in ((1, ">=", coul), (0, "<", "#8A8F9A")): pass
    f(f"table/ligne/{e}_mettre", f"execute if score #a {V} >= #cout {V} run data modify {T} d.actions append value " + js(bouton(["", icone(e), tx(f" +1 {n}", coul), tx("   $(c) cristaux, tu en as $(a)", "white")], k, f"Ajouter 1 point {n}")),
      f"execute if score #a {V} < #cout {V} run data modify {T} d.actions append value " + js(bouton(["", icone(e), tx(f" +1 {n}   $(c) cristaux, tu en as $(a)", "#A0A4AE")], k, f"Il te manque des cristaux {n}")))
    f(f"table/sertir/{e}", f"execute unless score #{e} {V} matches 1.. run return run function extracteur:table/page", f"execute store result score #a {V} run clear @s {CR} 0", f"execute if score #a {V} < #cout {V} run data modify {T} msg set value " + js(tx(f"Il te manque des cristaux {n}.", ROUGE)), f"execute if score #a {V} < #cout {V} run return run function extracteur:table/refus",
      f"{sc} set #v {V} 0", f"execute if data {T} o.affinites_bonus.{e} store result score #v {V} run data get {T} o.affinites_bonus.{e}", f"{sc} add #v {V} 1", f"{sc} add #niveau {V} 1", f"data modify {T} p set value {{}}", *[f"execute store result {T} p.{a} int 1 run {sc} get #{b} {V}" for a, b in (("v", "v"), ("n", "niveau"), ("c", "cout"))], f"function extracteur:table/ecrire/{e} with {T} p",
      f"data modify {T} msg set value " + js(tx(f"+1 point {n} !", VERT)), son("block.amethyst_block.chime", 1, 1.3), son("block.smithing_table.use", .8, 1), "function extracteur:table/page", f"{OW} positioned {TAB} run particle minecraft:end_rod ~ ~1.2 ~ .3 .2 .3 0.03 15")
    f(f"table/ecrire/{e}", f"clear @s {CR} $(c)", f'item modify entity @s weapon.mainhand {{type:"minecraft:set_custom_data",tag:{{cristaux:$(n),affinites_bonus:{{{e}:$(v)}}}}}}',
      f'item modify entity @s weapon.mainhand {{type:"minecraft:set_lore",mode:"append",lore:' + js([["", icone(e), {"text": f" +1 {n}", "color": coul, "italic": False}, {"text": f"  cristal $(n)/{NMAX}", "color": "#8f8f9a", "italic": False}]]) + "}")
f("table/refus", NON, "function extracteur:table/page")
f("table/choix", f"{sc} operation #c {V} = @s ext", f"{sc} set @s ext 0", f"execute unless score #c {V} matches 1..4 run return run dialog clear @s", "# Trop loin de la table : la fenêtre ne sert plus.", f"{sc} set #pres {V} 0", f"{OW} positioned {TAB} if entity @s[distance=..8] run {sc} set #pres {V} 1", f"execute if score #pres {V} matches 0 run return run dialog clear @s",
  f"{sc} enable @s ext", "function extracteur:table/lire", f"execute if score #tenu {V} matches 0 run return run function extracteur:table/page", f"execute if score #niveau {V} matches {NMAX}.. run return run function extracteur:table/page", *[f"execute if score #c {V} matches {k} run return run function extracteur:table/sertir/{e}" for k, e in enumerate(EL, 1)])

# ---------------------------------------------------------------- le décor : le comptoir de Facette dans la cale, la table dans l'Artisanat
B = {}; x0, y0, z0 = int(P["x"] - .5), P["y"], -141
for x in range(x0 - 3, x0 + 4): B[x, y0, z0] = "stripped_dark_oak_log[axis=y]" if abs(x - x0) == 3 else "barrel[facing=south,open=false]" if abs(x - x0) == 1 else "dark_oak_planks"
for x, b in ((-3, "lantern[hanging=false,waterlogged=false]"), (3, "lantern[hanging=false,waterlogged=false]"), (2, "amethyst_cluster[facing=up,waterlogged=false]")): B[x0 + x, y0 + 1, z0] = b
tx0, tz0 = int(TB["x"] - .5), int(TB["z"] - .5); B[tx0, TB["y"], tz0] = "barrier"
avant = {k: v for k, v in SOURCE.items()}; manque = [p for p in B if " ".join(map(str, p)) not in avant]
CADRES = [(x0 - 4, z0 - 6, x0 + 6, z0 + 4), (tx0 - 2, tz0 - 2, tx0 + 2, tz0 + 2)]; coins = [(x, z) for a, b, c_, d in CADRES for x in (a, c_) for z in (b, d)]
def attendre(ici, suite): return [*[f"{OW} run forceload add {a} {b} {c_} {d}" for a, b, c_, d in CADRES], *[f"{OW} unless loaded {x} 300 {z} run return run schedule function extracteur:decor/{ici} 2s replace" for x, z in coins], f"schedule function extracteur:decor/{suite} 2s replace"]
LACHE = [f"{OW} run forceload remove {a} {b} {c_} {d}" for a, b, c_, d in CADRES]
def titre(p, t, coul, sous, e=.8): return f'summon minecraft:text_display {p} {{Tags:["ext.decor"],billboard:"center",view_range:.5f,background:0,shadow:1b,line_width:240,text:{js([tx(t + chr(10), coul, bold=True), tx(sous, "#FFE8A0")])},transformation:{{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[{e}f,{e}f,{e}f],right_rotation:[0f,0f,0f,1f]}}}}'
f("decor/charger", 'execute if data storage extracteur:etat {version:"retire"} run return 0', 'execute if data storage extracteur:etat {version:"@V@"} run return 0', "schedule function extracteur:decor/poser 5s replace")
f("decor/installer", "# Pose Facette et la table de sertissage.   /function extracteur:decor/installer", "function extracteur:decor/poser")
f("decor/poser", attendre("poser", "poser_suite"))
f("decor/poser_suite", [f"{OW} run {l}" for l in ["kill @e[tag=ext.decor]", *[f"setblock {x} {y} {z} minecraft:{b}" for (x, y, z), b in sorted(B.items(), key=lambda q: (q[0][1], q[0]))],
    f'summon minecraft:mannequin {PNJ} {{Tags:["ext.decor","ext.corps"],Rotation:[{P["orientation"]}f,0f],Invulnerable:1b,immovable:1b,Silent:1b,hide_description:1b,profile:{{texture:"extracteur:entity/facette",model:"slim"}},pose:"standing"}}', f'summon minecraft:interaction {PNJ} {{Tags:["ext.decor","ext.pnj"],width:1.8f,height:2.2f,response:1b}}',
    titre(f"{n3(P['x'])} {P['y'] + 2.35} {n3(P['z'])}", NOM, "#C58BFF", f"Clic droit : extracteur, {beau(PRIX)} Skycoins"),
    montre(f"{n3(x0 - 1.5)} {y0 + 1}.32 {n3(z0 + .5)}", '"ext.decor","ext.modele"', "machine", 0, .6, 12), montre(f"{n3(x0 - 1.5)} {y0 + 1.99:.2f} {n3(z0 + .5)}", '"ext.decor","ext.cristal"', "prisme", 0, .5, 15),
    montre(f"{n3(TB['x'])} {TB['y']}.5 {n3(TB['z'])}", '"ext.decor"', "table", TB["orientation"], 1, 12), f'summon minecraft:interaction {TAB} {{Tags:["ext.decor","ext.table"],width:1.6f,height:1.5f,response:1b}}', titre(f"{n3(TB['x'])} {TB['y'] + 2.1} {n3(TB['z'])}", "Table de sertissage", "#C58BFF", "Clic droit, équipement en main : ajouter des cristaux")]], 'data modify storage extracteur:etat version set value "@V@"', LACHE)
f("decor/retirer", "# Enlève Facette et la table, et remet le terrain. Les machines des îles restent.   /function extracteur:decor/retirer", 'data modify storage extracteur:etat version set value "retire"', "schedule clear extracteur:decor/poser", "schedule clear extracteur:decor/poser_suite", "function extracteur:decor/retirer_attente")
f("decor/retirer_attente", attendre("retirer_attente", "retirer_suite"))
f("decor/retirer_suite", f"{OW} run kill @e[tag=ext.decor]", *[f"{OW} run setblock {x} {y} {z} minecraft:{avant.get(f'{x} {y} {z}', 'air')}" for x, y, z in sorted(B, key=lambda p: -p[1])], LACHE)

# ---------------------------------------------------------------- démarrage et horloge
f("charger", "# Au démarrage du serveur et après chaque /reload.", *[f"scoreboard objectives add ext.{o} dummy" for o in ("var", "qui", "dir", "t", "e", "m", "vu", "fin")], "scoreboard objectives add ext trigger", "scoreboard objectives add ext.clic minecraft.used:minecraft.carrot_on_a_stick", 'scoreboard objectives add skycoins dummy "Skycoins"',
  *[f"{sc} set #{n} {V} {v}" for n, v in (("4", 4), ("5", 5), ("20", 20), ("90", 90), ("prix", PRIX), ("pts", PTS), ("parniveau", COUT))], f"{sc} add #h {V} 0", f"{sc} add #dernier ext.m 0", "data merge storage extracteur:barres " + js({f"b{n}": {"a": "■" * n, "b": "■" * (DUREE - n)} for n in range(1, DUREE)}), "function extracteur:decor/charger")
VP, VT = f"{OW} positioned {PNJ}", f"{OW} positioned {TAB}"
CIEL = "execute in iles:ciel if entity @a[distance=0..]"
f("tick", f"{sc} add #h {V} 1", f"{sc} operation #s {V} = #h {V}", f"{sc} operation #s {V} %= #20 {V}", f"{sc} operation #q {V} = #h {V}", f"{sc} operation #q {V} %= #5 {V}", "execute as @a[scores={ext.clic=1..}] at @s run function extracteur:lancer", "execute as @a[scores={ext=1..}] at @s run function extracteur:table/choix",
  f"{VP} if entity @a[distance=..12] as @e[type=minecraft:interaction,tag=ext.pnj,distance=..2] if data entity @s interaction at @s run function extracteur:pnj/clic", f"{VT} if entity @a[distance=..12] as @e[type=minecraft:interaction,tag=ext.table,distance=..2] if data entity @s interaction at @s run function extracteur:table/clic",
  f"{VP} if entity @a[distance=..32] as @e[type=minecraft:item_display,tag=ext.cristal,distance=..8] at @s run rotate @s ~1.5 ~", f"execute if score #q {V} matches 1 {VP[8:]} run function extracteur:pnj/regarder", f"{CIEL} run function extracteur:tick_ciel")
f("tick_ciel", "execute as @e[type=minecraft:item,tag=ext.vol,distance=0..] at @s run function extracteur:vol/tour", f"execute if score #q {V} matches 0 as @e[type=minecraft:item,tag=!ext.vu,tag=!ext.vol,distance=0..] if items entity @s contents {M_EXT} run function extracteur:vol/jete",
  "execute as @e[type=minecraft:marker,tag=ext.machine,distance=0..] at @s if entity @a[distance=..64] run function extracteur:machine/tour", f"execute if score #s {V} matches 3 as @e[type=minecraft:marker,tag=ext.machine,distance=0..] at @s if entity @a[distance=..200,gamemode=!spectator] run function extracteur:machine/seconde",
  "execute as @e[type=minecraft:item_display,tag=ext.cristal,distance=0..] at @s if entity @a[distance=..32] run function extracteur:cristal/tourner")
f("admin/donner", "# /function extracteur:admin/donner : un extracteur et 20 cristaux de chaque, pour essayer.", f"give @s {ITEM_EXT}", *[f"loot give @s loot extracteur:cristal/{e}" for e in EL for _ in range(20)])

# ---------------------------------------------------------------- le zip
import re
pack = {"pack.mcmeta": js({"pack": {"description": "PortalRush : l'extracteur et les cristaux d'affinité", "min_format": 107, "max_format": 9999}}).encode()}
ver = hashlib.sha1(js(F["decor/poser_suite"]).encode()).hexdigest()[:10]
for n, l in F.items(): pack[f"data/extracteur/function/{n}.mcfunction"] = ("\n".join(l) + "\n").replace("@V@", ver).encode()
pack["data/minecraft/tags/function/load.json"] = js({"values": ["extracteur:charger"]}).encode(); pack["data/minecraft/tags/function/tick.json"] = js({"values": ["extracteur:tick"]}).encode()
for e in EL: pack[f"data/extracteur/loot_table/cristal/{e}.json"] = js({"type": "minecraft:chest", "pools": [{"rolls": 1, "entries": [{"type": "minecraft:item", "name": "minecraft:amethyst_shard", "modifier": [{"type": "minecraft:set_components", "components": C_CR[e]}]}]}]}).encode()
S = ICI / "sortie"; S.mkdir(exist_ok=True)
with zipfile.ZipFile(S / "portalrush-extracteur.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for n in sorted(pack): z.writestr(zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)), pack[n], zipfile.ZIP_DEFLATED)
appels = {m for l in F.values() for x in l for m in re.findall(r"extracteur:([a-z_/]+)(?= |$|\"|\{)", x)}
print(len(F), "fonctions, décor", ver, "| terrain inconnu :", manque[:3], "| manquantes :", sorted(m for m in re.findall(r"function extracteur:([a-z_/]+)", "\n".join(sum(F.values(), []))) if m not in F))
