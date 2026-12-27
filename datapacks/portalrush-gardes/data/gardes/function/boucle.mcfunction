# Une fois par seconde, pour les gardes éveillés.
schedule function gardes:boucle 1s replace
execute as @e[type=minecraft:item_display,tag=moteur.racine,tag=gardes.poste,scores={moteur.dort=0,moteur.mort=0}] at @s run function gardes:eveil/surveiller
execute as @e[type=minecraft:item_display,tag=moteur.racine,tag=gardes.poste,scores={moteur.mort=0}] at @s unless entity @a[gamemode=!spectator,distance=..92] run function gardes:quitter
