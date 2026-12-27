# Applique l'allure #g : 0 normale, 1 à l'arrêt, 2 course.
scoreboard players operation @s moteur.allure = #g moteur.var
execute on vehicle run attribute @s minecraft:movement_speed modifier remove moteur:allure
execute if score #g moteur.var matches 1 on vehicle run attribute @s minecraft:movement_speed modifier add moteur:allure -1 add_multiplied_total
execute if score #g moteur.var matches 2 on vehicle run attribute @s minecraft:movement_speed modifier add moteur:allure 0.45 add_multiplied_base
