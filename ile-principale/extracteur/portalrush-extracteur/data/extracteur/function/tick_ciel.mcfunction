execute as @e[type=minecraft:item,tag=ext.vol,distance=0..] at @s run function extracteur:vol/tour
execute if score #q ext.var matches 0 as @e[type=minecraft:item,tag=!ext.vu,tag=!ext.vol,distance=0..] if items entity @s contents minecraft:carrot_on_a_stick[minecraft:custom_data~{extracteur:1b}] run function extracteur:vol/jete
execute as @e[type=minecraft:marker,tag=ext.machine,distance=0..] at @s if entity @a[distance=..64] run function extracteur:machine/tour
execute if score #s ext.var matches 3 as @e[type=minecraft:marker,tag=ext.machine,distance=0..] at @s if entity @a[distance=..200,gamemode=!spectator] run function extracteur:machine/seconde
execute as @e[type=minecraft:item_display,tag=ext.cristal,distance=0..] at @s if entity @a[distance=..32] run function extracteur:cristal/tourner
