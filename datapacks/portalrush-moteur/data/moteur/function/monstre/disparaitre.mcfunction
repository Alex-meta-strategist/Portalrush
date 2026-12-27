# Fin de l'animation de mort.
particle minecraft:poof ~ ~-1.4 ~ .6 .3 .6 .02 24 normal @a[distance=..64]
execute on passengers run kill @s
scoreboard players reset @s
kill @s
