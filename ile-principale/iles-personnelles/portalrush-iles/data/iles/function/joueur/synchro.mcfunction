# Recopie sur le joueur ce que dit le stockage, qui fait foi.
data modify storage iles:tmp s set value {n:0}
execute store result storage iles:tmp s.j int 1 run scoreboard players get @s iles.id
scoreboard players set @s iles.ile 0
scoreboard players set @s iles.role 0
scoreboard players set @s iles.b 0
function iles:joueur/synchro_lire with storage iles:tmp s
execute store result storage iles:tmp s.n int 1 run scoreboard players get @s iles.ile
execute if score @s iles.ile matches 1.. run function iles:joueur/synchro_ile with storage iles:tmp s
