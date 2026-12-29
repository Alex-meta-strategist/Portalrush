# Quatre fois par seconde, on relit ce que chaque joueur porte.
scoreboard players add #t affinites.var 1
scoreboard players operation #q affinites.var = #t affinites.var
scoreboard players operation #q affinites.var %= #5 affinites.var
execute if score #q affinites.var matches 0 as @a[gamemode=!spectator] run function affinites:porter/relire
execute as @a[scores={affinites.frappe=1..}] at @s run function affinites:coup/creatures
# chiffres qui montent au-dessus des monstres
execute if score #chiffres affinites.var >= #t affinites.var as @e[type=minecraft:text_display,tag=affinites.immobile] run function affinites:coup/chiffre_vivre
execute if score #chiffres affinites.var >= #t affinites.var as @e[type=minecraft:text_display,tag=affinites.chiffre] if score @s affinites.fin <= #t affinites.var run kill @s
# toutes les 5 secondes, on retire ceux qui seraient restés en l'air
scoreboard players operation #q affinites.var = #t affinites.var
scoreboard players operation #q affinites.var %= #100 affinites.var
execute if score #q affinites.var matches 0 run function affinites:coup/chiffres_perdus
