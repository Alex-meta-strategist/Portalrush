# Tourne le modèle dans le bon sens, puis laisse le monstre réfléchir une fois tous les 4 ticks.
execute if score @s moteur.action matches 1 on passengers if entity @s[tag=moteur.os0] rotated as @s on vehicle on vehicle run rotate @s ~ 0
execute if score @s moteur.action matches 0 if score @s moteur.allure matches 1 if score @s moteur.rentre matches 0 on vehicle at @s run function moteur:deplacement/viser_corps
execute if score @s moteur.action matches 0 on vehicle rotated as @s on passengers on passengers run rotate @s ~ 0
execute if score @s moteur.phase = #q moteur.var run function #moteur:reflechir
