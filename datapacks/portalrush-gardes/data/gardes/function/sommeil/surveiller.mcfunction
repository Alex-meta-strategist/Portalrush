# Le garde dort à son poste jusqu'à l'approche d'un joueur. Un chef (gardes.chef) est réveillé par son île.
scoreboard players set #corps moteur.var 0
execute on vehicle run scoreboard players set #corps moteur.var 1
execute if score #corps moteur.var matches 0 run return run function #moteur:mourir
execute if entity @s[tag=gardes.chef] run return 0
scoreboard players set #proche moteur.var 0
function #gardes:approche
execute if score #proche moteur.var matches 1 run function gardes:sommeil/reveiller
