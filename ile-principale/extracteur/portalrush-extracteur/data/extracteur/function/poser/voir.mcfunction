execute positioned ~ ~ ~ unless block ~ ~ ~ #minecraft:replaceable run return 0
execute positioned ^1 ^ ^ unless block ~ ~ ~ #minecraft:replaceable run return 0
execute positioned ^-1 ^ ^ unless block ~ ~ ~ #minecraft:replaceable run return 0
execute positioned ~ ~1 ~ unless block ~ ~ ~ #minecraft:replaceable run return 0
execute positioned ^1 ^1 ^ unless block ~ ~ ~ #minecraft:replaceable run return 0
execute positioned ^-1 ^1 ^ unless block ~ ~ ~ #minecraft:replaceable run return 0
# Pas contre, ni sur, ni sous une autre machine : ses coffres ne s'ouvriraient plus.
execute positioned ~ ~-1 ~ if entity @e[type=minecraft:marker,tag=ext.machine,distance=..2.3] run return 0
execute positioned ~ ~1 ~ if entity @e[type=minecraft:marker,tag=ext.machine,distance=..2.3] run return 0
scoreboard players set #ok ext.var 1
execute if score #dir ext.var matches 0 run function extracteur:poser/blocs {f:"north",r:0,m:180}
execute if score #dir ext.var matches 1 run function extracteur:poser/blocs {f:"east",r:90,m:270}
execute if score #dir ext.var matches 2 run function extracteur:poser/blocs {f:"south",r:180,m:0}
execute if score #dir ext.var matches 3 run function extracteur:poser/blocs {f:"west",r:270,m:90}
