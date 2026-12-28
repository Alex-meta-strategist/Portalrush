# #n lignes en tout : calcule #pages, corrige la page du joueur, et met dans #i la première ligne à montrer.
scoreboard players operation #pages hdv.var = #n hdv.var
scoreboard players add #pages hdv.var 5
scoreboard players operation #pages hdv.var /= #6 hdv.var
execute if score #pages hdv.var matches ..0 run scoreboard players set #pages hdv.var 1
execute if score @s hdv.page >= #pages hdv.var run scoreboard players set @s hdv.page 0
scoreboard players operation #i hdv.var = @s hdv.page
scoreboard players operation #i hdv.var *= #6 hdv.var
data modify storage hdv:tmp a set value {}
execute store result storage hdv:tmp a.y int 1 run scoreboard players get #pages hdv.var
scoreboard players operation #x hdv.var = @s hdv.page
scoreboard players add #x hdv.var 1
execute store result storage hdv:tmp a.x int 1 run scoreboard players get #x hdv.var
