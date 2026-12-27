# Continue le combat, patiente, ou rentre si plus personne n'est là.
scoreboard players set #proche moteur.var 0
function #gardes:approche
execute if score #proche moteur.var matches 1 run return run function gardes:eveil/reprendre
execute if score @s moteur.rentre matches 0 if entity @a[tag=moteur.proie,distance=..48] run return run scoreboard players set @s gardes.absence 0
scoreboard players add @s gardes.absence 1
execute if score @s moteur.rentre matches 1 run return run function gardes:retour/suivre
execute if score @s gardes.absence matches 4.. if score @s moteur.action matches 0 run function gardes:retour/commencer
