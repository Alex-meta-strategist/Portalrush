# Une case après l'autre, jusqu'à la fin de l'inventaire.
execute unless data storage hdv:tmp l[0] run return 0
scoreboard players set #s hdv.var -1
execute store result score #s hdv.var run data get storage hdv:tmp l[0].Slot
execute if score #s hdv.var matches 0..35 run function hdv:page/vente_objet
data remove storage hdv:tmp l[0]
function hdv:page/vente_case
