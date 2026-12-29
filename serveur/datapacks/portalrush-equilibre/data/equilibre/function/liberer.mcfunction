# une fois par seconde
advancement revoke @s only equilibre:liberer
execute unless score @s rosepine.monstres.libre matches 1.. run return 0
execute unless dimension minecraft:overworld run return 0
scoreboard players set @s rosepine.monstres.libre 0
attribute @s minecraft:movement_speed modifier remove rosepine:pierre
attribute @s minecraft:jump_strength modifier remove rosepine:pierre
