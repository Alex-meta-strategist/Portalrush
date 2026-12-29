scoreboard players set #q canon.var 0
execute as @e[type=minecraft:mannequin,tag=canon.corps] at @s if entity @p[distance=..7,gamemode=!spectator,tag=!canon.vol] run rotate @s facing entity @p[tag=!canon.vol,gamemode=!spectator] eyes
