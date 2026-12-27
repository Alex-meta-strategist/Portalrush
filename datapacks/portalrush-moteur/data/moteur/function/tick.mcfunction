# 20 fois par seconde. #t est l'horloge commune, #q compte de 0 à 3, #q20 de 0 à 19.
scoreboard players add #t moteur.var 1
scoreboard players operation #q moteur.var = #t moteur.var
scoreboard players operation #q moteur.var %= #4 moteur.var
scoreboard players operation #q20 moteur.var = #t moteur.var
scoreboard players operation #q20 moteur.var %= #20 moteur.var
execute if score #frappe moteur.var matches 1.. run scoreboard players remove #frappe moteur.var 1
# les joueurs attaquables
tag @a remove moteur.proie
tag @a[gamemode=!creative,gamemode=!spectator] add moteur.proie
# les autres datapacks se branchent ici
function #moteur:tick
# un joueur vient de frapper : on relit la vie des monstres
execute if score #frappe moteur.var matches 1 as @e[type=minecraft:item_display,tag=moteur.racine] if score @s moteur.mort matches 0 at @s run function moteur:monstre/lire_vie
# chaque monstre éveillé
execute as @e[type=minecraft:item_display,tag=moteur.racine,tag=!moteur.sommeil] at @s run function moteur:monstre/tick
# effets visuels terminés
execute if score #eph moteur.var >= #t moteur.var as @e[type=minecraft:item_display,tag=moteur.ephemere] if score @s moteur.fin <= #t moteur.var run kill @s
