scoreboard players set @s gardes.absence 0
execute if score @s moteur.rentre matches 0 run return 0
scoreboard players set @s moteur.rentre 0
scoreboard players set @s moteur.allure -1
