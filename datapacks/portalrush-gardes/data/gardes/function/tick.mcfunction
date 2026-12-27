# Appelée par le moteur. Les endormis ne coûtent presque rien : un quart d'entre eux à la fois.
execute if score #q moteur.var matches 0 as @e[type=minecraft:item_display,tag=moteur.racine,tag=moteur.sommeil] at @s if score @s moteur.phase matches 0..1 run function gardes:sommeil/surveiller
execute if score #q moteur.var matches 2 as @e[type=minecraft:item_display,tag=moteur.racine,tag=moteur.sommeil] at @s if score @s moteur.phase matches 2..3 run function gardes:sommeil/surveiller
execute if score #q moteur.var matches 0 as @e[type=minecraft:item_display,tag=moteur.racine,tag=moteur.sommeil] if score @s moteur.suite <= #t moteur.var at @s run function gardes:sommeil/respirer
execute if score #q moteur.var matches 2 as @e[type=minecraft:item_display,tag=moteur.racine,tag=moteur.sommeil] if score @s moteur.suite <= #t moteur.var at @s run function gardes:sommeil/respirer
execute as @e[type=minecraft:item_display,tag=moteur.racine,tag=gardes.poste,scores={moteur.rentre=1,moteur.mort=0}] at @s run function gardes:retour/pas
