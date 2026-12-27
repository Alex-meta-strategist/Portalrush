# De retour : il se tourne dans la direction d'exécution, retrouve toute sa vie et se rendort.
scoreboard players set @s moteur.rentre 0
scoreboard players set @s moteur.dort 1
tag @s add moteur.sommeil
scoreboard players set @s gardes.absence 0
scoreboard players set @s moteur.allure -1
execute on vehicle store result storage gardes:tmp vie float 1 run attribute @s minecraft:max_health get
execute on vehicle run data merge entity @s {NoAI:1b,Motion:[0.0d,0.0d,0.0d]}
execute on vehicle run data modify entity @s Health set from storage gardes:tmp vie
execute on vehicle store result score #vie moteur.var run data get entity @s Health 100
scoreboard players operation @s moteur.vie = #vie moteur.var
execute on vehicle run rotate @s ~ 0
execute on vehicle rotated as @s on passengers on passengers run rotate @s ~ 0
execute unless score @s moteur.anim matches 0 run function #moteur:attente
