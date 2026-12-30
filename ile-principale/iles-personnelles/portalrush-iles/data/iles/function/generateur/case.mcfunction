execute if entity @s[tag=!iles.coffre] run return run function iles:generateur/convertir
# Un coffre cassé revient. Un autre bloc posé à sa place reste, et rien ne se génère.
execute if block ~ ~ ~ #minecraft:air run setblock ~ ~ ~ minecraft:chest[facing=west,type=single,waterlogged=false]{CustomName:{text:"Générateur"}}
execute unless block ~ ~ ~ minecraft:chest run return 0
execute store result score #a iles.var run loot insert ~ ~ ~ loot iles:generateur
execute if score #a iles.var matches 0 if entity @s[tag=!iles.plein] run function iles:generateur/plein
execute if score #a iles.var matches 1.. if entity @s[tag=iles.plein] run function iles:generateur/reprend
