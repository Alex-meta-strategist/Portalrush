scoreboard players set @s moteur.dort 0
tag @s remove moteur.sommeil
scoreboard players set @s moteur.rentre 0
scoreboard players set @s gardes.absence 0
execute store result score @s moteur.recharge run random value 8..24
scoreboard players operation @s moteur.recharge += #t moteur.var
execute on vehicle run data merge entity @s {NoAI:0b}
function #gardes:reveil
function #moteur:bruit
