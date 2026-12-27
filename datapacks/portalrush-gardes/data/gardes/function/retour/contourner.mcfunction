execute store result score @s gardes.detour run random value 1..2
execute if score @s gardes.detour matches 1 run scoreboard players set @s gardes.detour 34
execute if score @s gardes.detour matches 2 run scoreboard players set @s gardes.detour -34
