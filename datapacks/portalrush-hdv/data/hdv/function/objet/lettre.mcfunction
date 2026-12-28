execute if score #n hdv.var matches ..0 run return 0
execute if score #w hdv.var matches 792.. run return run function hdv:objet/points with storage hdv:tmp z
data modify storage hdv:tmp z.c set string storage hdv:tmp s 0 1
data modify storage hdv:tmp s set string storage hdv:tmp s 1
scoreboard players remove #n hdv.var 1
scoreboard players set #x hdv.var 0
function hdv:objet/mesurer with storage hdv:tmp z
execute if score #x hdv.var matches 1.. run function hdv:objet/ajouter with storage hdv:tmp z
scoreboard players operation #w hdv.var += #x hdv.var
function hdv:objet/lettre
