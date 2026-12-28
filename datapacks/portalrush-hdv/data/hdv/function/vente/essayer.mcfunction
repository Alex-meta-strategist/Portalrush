# Le joueur a écrit un prix et choisi un lot.
$scoreboard players operation #prix hdv.var = @s hdv.vendre$(l)
$scoreboard players set #lot hdv.var $(l)
scoreboard players set @s hdv.vendre1 0
scoreboard players set @s hdv.vendre10 0
scoreboard players set @s hdv.vendre64 0
scoreboard players set #m hdv.var 0
execute unless entity @e[type=minecraft:interaction,tag=hdv.comptoir,distance=..12] run return run function hdv:trop_loin
function hdv:activer
execute if score #prix hdv.var matches 10000000.. run return run function hdv:vente/refus {m:17}
scoreboard players operation @s hdv.prix = #prix hdv.var
data modify storage hdv:tmp a set value {}
execute store result storage hdv:tmp a.j int 1 run scoreboard players get @s hdv.id
data remove storage hdv:tmp c
function hdv:vente/rappeler with storage hdv:tmp a
execute unless data storage hdv:tmp c.objet run return run function hdv:page/vente
# La case contient-elle toujours exactement cet objet ?
data modify storage hdv:tmp a.s set from storage hdv:tmp c.s
function hdv:vente/lire with storage hdv:tmp a
execute unless data storage hdv:tmp b run return run function hdv:vente/refus {m:15}
data modify storage hdv:tmp e set from storage hdv:tmp b
data remove storage hdv:tmp e.Slot
data remove storage hdv:tmp e.count
execute store success score #d hdv.var run data modify storage hdv:tmp e set from storage hdv:tmp c.objet
execute unless score #d hdv.var matches 0 run return run function hdv:vente/refus {m:15}
execute store result score #n hdv.var run data get storage hdv:tmp b.count
execute if score #n hdv.var < #lot hdv.var run return run function hdv:vente/refus {m:16}
function hdv:page/nb_ventes_lire with storage hdv:tmp a
execute if score #v hdv.var >= #maximum hdv.var run return run function hdv:vente/refus {m:14}
function hdv:vente/conclure
scoreboard players set #m hdv.var 2
function hdv:bruit/oui
function hdv:vente/lire with storage hdv:tmp a
execute unless data storage hdv:tmp b run return run function hdv:page/vente
data remove storage hdv:tmp e
data modify storage hdv:tmp e set from storage hdv:tmp b
data remove storage hdv:tmp e.Slot
data remove storage hdv:tmp e.count
execute store success score #d hdv.var run data modify storage hdv:tmp e set from storage hdv:tmp c.objet
execute unless score #d hdv.var matches 0 run return run function hdv:page/vente
function hdv:page/prix
