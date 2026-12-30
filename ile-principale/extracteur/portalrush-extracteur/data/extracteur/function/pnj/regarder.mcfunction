execute as @e[type=minecraft:mannequin,tag=ext.corps,distance=..2] at @s if entity @p[distance=..8,gamemode=!spectator] run rotate @s facing entity @p[gamemode=!spectator] eyes
