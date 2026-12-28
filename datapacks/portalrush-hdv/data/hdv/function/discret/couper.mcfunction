tag @s add hdv.ouvert
function hdv:discret/ou
scoreboard players operation @s hdv.px = #x hdv.var
scoreboard players operation @s hdv.py = #y hdv.var
scoreboard players operation @s hdv.pz = #z hdv.var
scoreboard players operation @s hdv.pr = #r hdv.var
execute if score #discret hdv.var matches 1 run return 0
execute store result score #avant hdv.var run gamerule minecraft:send_command_feedback
scoreboard players set #discret hdv.var 1
execute if score #avant hdv.var matches 1 run gamerule minecraft:send_command_feedback false
