scoreboard players operation #m ext.var = @s ext.m
data modify storage extracteur:tmp l set value []
execute positioned ^1 ^ ^ run data modify storage extracteur:tmp l append from block ~ ~ ~ Items[{components:{"minecraft:custom_data":{affinites:{}}}}]
execute unless data storage extracteur:tmp l[0] run return run function extracteur:machine/attendre
execute store result score #n ext.var positioned ^-1 ^ ^ run data get block ~ ~ ~ Items
execute if score #n ext.var matches 26.. run return run function extracteur:machine/plein
tag @s add ext.actif
scoreboard players set @s ext.e 1
scoreboard players add @s ext.t 1
execute positioned ~ ~1 ~ as @e[type=minecraft:item_display,tag=ext.cristal,distance=..3] if score @s ext.m = #m ext.var run tag @s add ext.actif
execute if score @s ext.t matches 10.. run return run function extracteur:machine/extraire
execute store result storage extracteur:tmp b.n int 1 run scoreboard players get @s ext.t
function extracteur:machine/avance with storage extracteur:tmp b
playsound minecraft:block.grindstone.use master @a[distance=..10] ~ ~ ~ 0.18 0.7
particle minecraft:witch ~ ~1.6 ~ .15 .2 .15 0 4
particle minecraft:smoke ~ ~1.4 ~ .3 .1 .3 0.01 3
