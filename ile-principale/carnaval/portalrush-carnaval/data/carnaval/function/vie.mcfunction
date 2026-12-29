# Le manège tourne, Grelotin regarde le joueur le plus proche.
execute as @e[type=minecraft:block_display,tag=carnaval.manege] at @s run rotate @s ~2.4 ~
execute if score #m carnaval.var matches 0 as @e[type=minecraft:mannequin,tag=carnaval.corps] at @s if entity @p[distance=..9] facing entity @p eyes run rotate @s ~ ~
scoreboard players add #rire carnaval.var 1
execute if score #rire carnaval.var matches 420.. run function carnaval:pnj/rire
