scoreboard players set #loin academie.var 0
execute store result score #a academie.var if entity @e[type=minecraft:husk,tag=academie.nether]
execute store result score #b academie.var if entity @e[type=minecraft:mannequin,tag=academie.nether]
execute unless score #a academie.var matches 1 run function academie:cible/nether
execute unless score #b academie.var matches 1 run function academie:cible/nether
tp @e[type=minecraft:husk,tag=academie.nether,limit=1] 23.5 302 102.5 -90 0
execute store result score #a academie.var if entity @e[type=minecraft:husk,tag=academie.end]
execute store result score #b academie.var if entity @e[type=minecraft:mannequin,tag=academie.end]
execute unless score #a academie.var matches 1 run function academie:cible/end
execute unless score #b academie.var matches 1 run function academie:cible/end
tp @e[type=minecraft:husk,tag=academie.end,limit=1] 23.5 302 108.5 -90 0
execute store result score #a academie.var if entity @e[type=minecraft:husk,tag=academie.sift]
execute store result score #b academie.var if entity @e[type=minecraft:mannequin,tag=academie.sift]
execute unless score #a academie.var matches 1 run function academie:cible/sift
execute unless score #b academie.var matches 1 run function academie:cible/sift
tp @e[type=minecraft:husk,tag=academie.sift,limit=1] 23.5 302 114.5 -90 0
execute store result score #a academie.var if entity @e[type=minecraft:husk,tag=academie.sculk]
execute store result score #b academie.var if entity @e[type=minecraft:mannequin,tag=academie.sculk]
execute unless score #a academie.var matches 1 run function academie:cible/sculk
execute unless score #b academie.var matches 1 run function academie:cible/sculk
tp @e[type=minecraft:husk,tag=academie.sculk,limit=1] 23.5 302 120.5 -90 0
# Un chiffre ou un détail gardé d'avant un redémarrage, quand le compteur de temps est reparti de zéro.
scoreboard players operation #tard academie.var = #h academie.var
scoreboard players add #tard academie.var 400
execute as @e[type=minecraft:text_display,tag=academie.chiffre] if score @s academie.fin > #tard academie.var run kill @s
execute as @e[type=minecraft:text_display,tag=academie.compteur] if score @s academie.fin > #tard academie.var run function academie:compteur/repos
