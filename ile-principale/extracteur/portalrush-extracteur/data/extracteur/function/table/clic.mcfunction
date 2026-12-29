data modify storage extracteur:tmp u set from entity @s interaction.player
data remove entity @s interaction
execute as @a[distance=..12] at @s run function extracteur:table/est_ce_lui
