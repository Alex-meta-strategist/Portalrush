# Un coffre cassé démonte la machine et rend l'extracteur.
scoreboard players set #casse ext.var 0
execute positioned ^1 ^ ^ unless block ~ ~ ~ minecraft:chest run scoreboard players set #casse ext.var 1
execute positioned ^-1 ^ ^ unless block ~ ~ ~ minecraft:chest run scoreboard players set #casse ext.var 1
execute if score #casse ext.var matches 1 run function extracteur:machine/demonter
