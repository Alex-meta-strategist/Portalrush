# Exécutée par le corps d'un monstre touché : est-ce bien par ce joueur, et est-il encore en vie ?
scoreboard players set #moi affinites.var 0
execute on attacker if entity @s[tag=affinites.frappeur] run scoreboard players set #moi affinites.var 1
execute if score #moi affinites.var matches 0 run return 0
execute store result score #vie affinites.var run data get entity @s Health 100
execute if score #vie affinites.var matches ..0 run return 0
execute on passengers if entity @s[tag=moteur.racine,scores={moteur.mort=0}] at @s run function affinites:coup/racine
