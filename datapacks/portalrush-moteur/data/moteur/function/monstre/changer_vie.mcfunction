scoreboard players set #blesse moteur.var 0
execute if score #vie moteur.var < @s moteur.vie run scoreboard players set #blesse moteur.var 1
scoreboard players operation @s moteur.vie = #vie moteur.var
execute if score #vie moteur.var matches ..0 run return run function #moteur:mourir
execute if score #blesse moteur.var matches 1 run function moteur:monstre/rougir
function #moteur:blesse
