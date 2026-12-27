# Compare la vie du corps invisible à la dernière valeur connue.
scoreboard players set #attaquant moteur.var 0
execute on vehicle on attacker run scoreboard players set #attaquant moteur.var 1
execute if score #attaquant moteur.var matches 0 run return 0
scoreboard players operation #vie moteur.var = @s moteur.vie
execute store result score #vie moteur.var on vehicle run data get entity @s Health 100
execute unless score #vie moteur.var = @s moteur.vie run function moteur:monstre/changer_vie
