scoreboard players add #h ext.var 1
scoreboard players operation #s ext.var = #h ext.var
scoreboard players operation #s ext.var %= #20 ext.var
scoreboard players operation #q ext.var = #h ext.var
scoreboard players operation #q ext.var %= #5 ext.var
execute as @a[scores={ext.clic=1..}] at @s run function extracteur:lancer
execute as @a[scores={ext=1..}] at @s run function extracteur:table/choix
execute in minecraft:overworld positioned -573.500 244.0 -142.000 if entity @a[distance=..12] as @e[type=minecraft:interaction,tag=ext.pnj,distance=..2] if data entity @s interaction at @s run function extracteur:pnj/clic
execute in minecraft:overworld positioned -10.500 300.0 173.500 if entity @a[distance=..12] as @e[type=minecraft:interaction,tag=ext.table,distance=..2] if data entity @s interaction at @s run function extracteur:table/clic
execute in minecraft:overworld positioned -573.500 244.0 -142.000 if entity @a[distance=..32] as @e[type=minecraft:item_display,tag=ext.cristal,distance=..8] at @s run rotate @s ~1.5 ~
execute if score #q ext.var matches 1 in minecraft:overworld positioned -573.500 244.0 -142.000 run function extracteur:pnj/regarder
execute in iles:ciel if entity @a[distance=0..] run function extracteur:tick_ciel
