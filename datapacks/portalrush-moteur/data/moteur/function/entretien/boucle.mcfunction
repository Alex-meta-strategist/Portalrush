# Toutes les 5 secondes : cibles qui ne sont pas des joueurs, monstres perdus ou tombés dans le vide.
schedule function moteur:entretien/boucle 5s replace
tag @e[type=#moteur:cibles,type=!minecraft:player,type=!minecraft:wolf] add moteur.proie
execute store result score #autres moteur.var if entity @e[type=#moteur:cibles,type=!minecraft:player,type=!minecraft:wolf]
execute as @e[type=minecraft:item_display,tag=moteur.racine,tag=!moteur.permanent] at @s if entity @a[distance=..128] run scoreboard players set @s moteur.loin 0
scoreboard players add @e[type=minecraft:item_display,tag=moteur.racine,tag=!moteur.permanent] moteur.loin 1
execute as @e[type=minecraft:item_display,tag=moteur.racine,tag=!moteur.permanent,scores={moteur.loin=9..}] at @s run function moteur:monstre/effacer
execute as @e[type=minecraft:item_display,tag=moteur.racine] at @s if entity @s[y=-400,dy=404] run function moteur:monstre/effacer
function #moteur:entretien
