# Une fois par seconde pendant le retour : bloqué, il contourne ; après 48 secondes, il se rendort sur place.
execute if score @s gardes.absence matches 48.. unless entity @a[gamemode=!spectator,distance=..56] run return run function gardes:quitter
execute if score @s gardes.absence matches 48.. rotated as @s run return run function gardes:retour/arriver
scoreboard players set #avance moteur.var 0
execute on vehicle if predicate moteur:bouge run scoreboard players set #avance moteur.var 1
execute if score #avance moteur.var matches 0 if score @s gardes.absence matches 2.. run function gardes:retour/contourner
