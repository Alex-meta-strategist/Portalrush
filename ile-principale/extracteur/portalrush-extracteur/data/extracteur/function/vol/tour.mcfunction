scoreboard players add @s ext.t 1
particle minecraft:wax_on ~ ~.2 ~ .1 .1 .1 0 1
execute store result score #y ext.var run data get entity @s Pos[1]
execute if score #y ext.var matches ..20 run return run function extracteur:vol/rendre
execute if score @s ext.t matches 200.. run return run function extracteur:vol/rendre
execute if score @s ext.t matches 4.. if data entity @s {OnGround:1b} align xyz positioned ~.5 ~ ~.5 run function extracteur:vol/atterrir
