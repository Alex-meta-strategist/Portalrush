# Entrée : hdv:tmp b (la pile dans l'inventaire) et c.objet.
function hdv:objet/fiche
data modify storage hdv:tmp d set from storage hdv:modeles prix
function hdv:page/petite_entete
data modify storage hdv:tmp d.body[1].item set from storage hdv:tmp b
data remove storage hdv:tmp d.body[1].item.Slot
execute store result score #n hdv.var run data get storage hdv:tmp b.count
execute if score #n hdv.var matches 1.. run data modify storage hdv:tmp d.actions[0] set from storage hdv:modeles vendre[0]
execute if score #n hdv.var matches 10.. run data modify storage hdv:tmp d.actions[1] set from storage hdv:modeles vendre[1]
execute if score #n hdv.var matches 64.. run data modify storage hdv:tmp d.actions[2] set from storage hdv:modeles vendre[2]
data modify storage hdv:tmp f.a set from storage hdv:tmp b.count
data modify storage hdv:tmp f.x set value "—"
# Ce que les autres demandent en ce moment.
scoreboard players set #t hdv.var 0
data modify storage hdv:tmp k set value []
function hdv:marche/meme_id with storage hdv:tmp c.objet
function hdv:marche/comparer
data modify storage hdv:tmp f.p1 set value "—"
data modify storage hdv:tmp f.p10 set value "—"
data modify storage hdv:tmp f.p64 set value "—"
execute if score #t hdv.var matches 1.. run function hdv:page/prix_actuels
function hdv:page/prix_texte with storage hdv:tmp f
execute store result storage hdv:tmp a.p int 1 run scoreboard players get @s hdv.prix
function hdv:page/prix_depart with storage hdv:tmp a
function hdv:montrer with storage hdv:tmp
