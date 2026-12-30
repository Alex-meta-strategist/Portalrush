data modify storage canon:tmp u set from entity @s interaction.player
data remove entity @s interaction
execute as @a[distance=..12] at @s run function canon:pnj/est_ce_lui
