execute if data storage hdv:tmp l[0].components."minecraft:custom_data"{affinites_fiche:1b} run return 0
execute if data storage hdv:tmp l[0].components."minecraft:custom_data"{carnaval_marotte:1b} run return 0
execute if data storage hdv:tmp l[0].components."minecraft:custom_data"{iles_poche:1b} run return 0
data modify storage hdv:tmp c set value {}
data modify storage hdv:tmp c.objet set from storage hdv:tmp l[0]
data remove storage hdv:tmp c.objet.Slot
data remove storage hdv:tmp c.objet.count
function hdv:objet/fiche
execute store result score #n hdv.var run data get storage hdv:tmp l[0].count
execute store result storage hdv:tmp f.a int 1 run scoreboard players get #n hdv.var
scoreboard players operation #x hdv.var = #s hdv.var
scoreboard players add #x hdv.var 100
execute store result storage hdv:tmp f.v int 1 run scoreboard players get #x hdv.var
execute if score #s hdv.var matches 0..8 run scoreboard players add #s hdv.var 45
execute if score #s hdv.var matches 9..17 run scoreboard players add #s hdv.var 203
execute if score #s hdv.var matches 18..26 run scoreboard players add #s hdv.var 205
execute if score #s hdv.var matches 27..35 run scoreboard players add #s hdv.var 207
execute if score #s hdv.var matches 200.. run scoreboard players remove #s hdv.var 200
execute store result storage hdv:tmp f.b int 1 run scoreboard players get #s hdv.var
execute if score #n hdv.var matches 1 run return run function hdv:page/vente_poser_1 with storage hdv:tmp f
execute if score #n hdv.var matches 2..9 run return run function hdv:page/vente_poser_2 with storage hdv:tmp f
execute if score #n hdv.var matches 10.. run return run function hdv:page/vente_poser_3 with storage hdv:tmp f
