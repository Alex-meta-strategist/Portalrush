dialog clear @s
ride @s dismount
execute if entity @s[tag=iles.aventure] run function iles:joueur/survie
effect give @s minecraft:resistance 4 4 true
execute in minecraft:overworld run tp @s -14.5 301 213.5 -122 0
execute in minecraft:overworld run spawnpoint @s 38 302 243
execute at @s run playsound minecraft:block.portal.travel player @s ~ ~ ~ .2 1.4
