execute in minecraft:overworld as @a[tag=!iles.quai,x=-20,y=301,z=220,dx=3,dy=3,dz=2,gamemode=!spectator] at @s run function iles:quai
execute as @a[tag=iles.quai] at @s unless entity @s[x=-20,y=301,z=220,dx=3,dy=3,dz=2,gamemode=!spectator] run tag @s remove iles.quai
execute as @a[tag=iles.quai] at @s unless dimension minecraft:overworld run tag @s remove iles.quai
execute in minecraft:overworld positioned -3.5 300.0 209.5 as @e[type=minecraft:mannequin,tag=iles.corps,distance=..2] at @s if entity @p[distance=..8,gamemode=!spectator] facing entity @p eyes run rotate @s ~ ~
execute in minecraft:overworld positioned -18.5 302.6 225.2 if entity @a[distance=..40] run particle minecraft:end_rod ~ ~.4 ~ .9 .7 .9 .005 2
