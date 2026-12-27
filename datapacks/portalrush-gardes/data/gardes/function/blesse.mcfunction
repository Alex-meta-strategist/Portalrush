# Appelée par le moteur quand la vie d'un monstre change.
execute unless entity @s[tag=gardes.poste] run return 0
execute if score @s moteur.dort matches 1 run function gardes:sommeil/alerte
execute if score #blesse moteur.var matches 1 if score @s moteur.rentre matches 1 run function gardes:eveil/reprendre
