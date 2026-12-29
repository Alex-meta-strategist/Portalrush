# La fiche n'est pas à sa place (case 8, en haut à droite) : on la remet, sans perdre ce qui s'y trouve.
execute store result score #retiree affinites.var run clear @s *[minecraft:custom_data~{affinites_fiche:1b}]
# ni sur lui ni par terre : elle est peut-être dans un coffre tout proche
execute if score #retiree affinites.var matches 0 at @s align xyz positioned ~-5 ~-4 ~-5 run function affinites:fiche/coffres/x
execute if items entity @s enderchest.0 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.0 with minecraft:air
execute if items entity @s enderchest.1 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.1 with minecraft:air
execute if items entity @s enderchest.2 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.2 with minecraft:air
execute if items entity @s enderchest.3 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.3 with minecraft:air
execute if items entity @s enderchest.4 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.4 with minecraft:air
execute if items entity @s enderchest.5 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.5 with minecraft:air
execute if items entity @s enderchest.6 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.6 with minecraft:air
execute if items entity @s enderchest.7 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.7 with minecraft:air
execute if items entity @s enderchest.8 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.8 with minecraft:air
execute if items entity @s enderchest.9 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.9 with minecraft:air
execute if items entity @s enderchest.10 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.10 with minecraft:air
execute if items entity @s enderchest.11 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.11 with minecraft:air
execute if items entity @s enderchest.12 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.12 with minecraft:air
execute if items entity @s enderchest.13 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.13 with minecraft:air
execute if items entity @s enderchest.14 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.14 with minecraft:air
execute if items entity @s enderchest.15 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.15 with minecraft:air
execute if items entity @s enderchest.16 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.16 with minecraft:air
execute if items entity @s enderchest.17 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.17 with minecraft:air
execute if items entity @s enderchest.18 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.18 with minecraft:air
execute if items entity @s enderchest.19 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.19 with minecraft:air
execute if items entity @s enderchest.20 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.20 with minecraft:air
execute if items entity @s enderchest.21 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.21 with minecraft:air
execute if items entity @s enderchest.22 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.22 with minecraft:air
execute if items entity @s enderchest.23 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.23 with minecraft:air
execute if items entity @s enderchest.24 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.24 with minecraft:air
execute if items entity @s enderchest.25 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.25 with minecraft:air
execute if items entity @s enderchest.26 *[minecraft:custom_data~{affinites_fiche:1b}] run item replace entity @s enderchest.26 with minecraft:air
execute at @s as @e[type=minecraft:item,distance=..8] if items entity @s contents *[minecraft:custom_data~{affinites_fiche:1b}] run kill @s
scoreboard players set #libre affinites.var 1
execute if items entity @s inventory.8 * run function affinites:fiche/deplacer
execute if score #libre affinites.var matches 1 run function affinites:fiche/ecrire
