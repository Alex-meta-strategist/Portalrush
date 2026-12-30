# #donjon = 1 si le joueur est dans un donjon.
scoreboard players set #donjon iles.var 0
data modify storage iles:tmp dim set from entity @s Dimension
data modify storage iles:tmp ns set string storage iles:tmp dim 0 8
execute if data storage iles:tmp {ns:"donjons:"} run scoreboard players set #donjon iles.var 1
