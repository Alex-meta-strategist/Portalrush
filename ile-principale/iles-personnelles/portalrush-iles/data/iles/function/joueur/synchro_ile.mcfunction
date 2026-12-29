$execute unless data storage iles:base iles.i$(n) run return run scoreboard players set @s iles.ile 0
scoreboard players set @s iles.role 1
$execute if data storage iles:base iles.i$(n){j:$(j)} run scoreboard players set @s iles.role 2
execute if score @s iles.role matches 2 run scoreboard players set @s iles.b 1
$execute store result score @s iles.cx run data get storage iles:base iles.i$(n).cx
$execute store result score @s iles.cz run data get storage iles:base iles.i$(n).cz
