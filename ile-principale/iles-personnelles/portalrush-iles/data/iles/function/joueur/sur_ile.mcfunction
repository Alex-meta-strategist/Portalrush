execute if score #t moteur.var matches 0.. run scoreboard players operation @s donjons.vu = #t moteur.var
execute if entity @s[gamemode=creative] run return 0
execute if entity @s[gamemode=spectator] run return 0
execute unless score @s iles.ile matches 1.. run return run function iles:joueur/expulse
execute store result score #x iles.var run data get entity @s Pos[0]
execute store result score #y iles.var run data get entity @s Pos[1]
execute store result score #z iles.var run data get entity @s Pos[2]
scoreboard players operation #x iles.var -= @s iles.cx
scoreboard players operation #z iles.var -= @s iles.cz
execute if score #y iles.var matches ..-60 run return run function iles:joueur/ramener
execute unless score #x iles.var matches -128..128 run return run function iles:joueur/trop_loin
execute unless score #z iles.var matches -128..128 run return run function iles:joueur/trop_loin
execute if score @s iles.b matches 0 if entity @s[gamemode=survival] run function iles:joueur/aventure
execute if score @s iles.b matches 1 if entity @s[tag=iles.aventure] run function iles:joueur/survie
