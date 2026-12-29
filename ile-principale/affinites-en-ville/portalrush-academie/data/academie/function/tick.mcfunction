scoreboard players add #h academie.var 1
execute in minecraft:overworld unless entity @a[x=26,y=303,z=111,distance=..40] run return run scoreboard players set #loin academie.var 0
execute unless data storage academie:etat {version:"ce3ae87a6e"} run return 0
execute in minecraft:overworld as @e[type=minecraft:husk,tag=academie.cible] at @s run function academie:coup/regarder
execute as @e[type=minecraft:mannequin,tag=academie.corps] if score @s academie.secoue matches 1.. run function academie:coup/secouer
execute as @e[type=minecraft:text_display,tag=academie.chiffre] if score @s academie.fin < #h academie.var run kill @s
execute as @e[type=minecraft:text_display,tag=academie.compteur] if score @s academie.fin = #h academie.var run function academie:compteur/repos
# Toutes les cinq secondes : les mannequins sont-ils bien là, une seule fois chacun ?
scoreboard players add #loin academie.var 1
execute if score #loin academie.var matches 100.. run function academie:verifier
