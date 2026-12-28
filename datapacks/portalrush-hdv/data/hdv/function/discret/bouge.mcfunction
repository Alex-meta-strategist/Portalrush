function hdv:discret/ou
scoreboard players set #d hdv.var 0
execute unless score @s hdv.px = #x hdv.var run scoreboard players set #d hdv.var 1
execute unless score @s hdv.py = #y hdv.var run scoreboard players set #d hdv.var 1
execute unless score @s hdv.pz = #z hdv.var run scoreboard players set #d hdv.var 1
execute unless score @s hdv.pr = #r hdv.var run scoreboard players set #d hdv.var 1
execute if score #d hdv.var matches 1 run return run tag @s remove hdv.ouvert
function hdv:activer
