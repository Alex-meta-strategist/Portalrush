execute unless data storage hdv:tmp q[0] run return 0
execute store result score #x hdv.var run data get storage hdv:tmp q[0].p
execute if score #x hdv.var > #prix hdv.var run return 0
scoreboard players add #i hdv.var 1
data remove storage hdv:tmp q[0]
function hdv:vente/rang
