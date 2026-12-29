execute store result score @s carnaval.chute run data get entity @s fall_distance 10
execute if entity @s[tag=!carnaval.saut] if score @s carnaval.chute matches 30.. unless score @s carnaval.bonus matches 1 unless data entity @s {FallFlying:1b} run scoreboard players set @s carnaval.sourit 28
execute if entity @s[tag=!carnaval.saut] if score @s carnaval.chute matches 40.. if score @s carnaval.bonus matches 1 unless data entity @s {FallFlying:1b} run scoreboard players set @s carnaval.sourit 28
execute if entity @s[tag=carnaval.saut] if score @s carnaval.chute matches 70.. unless data entity @s {FallFlying:1b} run scoreboard players set @s carnaval.sourit 28
execute if score @s carnaval.sourit matches 1.. run function carnaval:marotte/grimace
