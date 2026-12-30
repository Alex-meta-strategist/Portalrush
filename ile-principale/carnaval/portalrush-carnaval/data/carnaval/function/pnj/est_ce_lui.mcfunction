data modify storage carnaval:tmp t set from storage carnaval:tmp u
execute store success score #autre carnaval.var run data modify storage carnaval:tmp t set from entity @s UUID
execute if score #autre carnaval.var matches 1 run return 0
execute if score @s carnaval.clic > #h carnaval.var run return 0
scoreboard players operation @s carnaval.clic = #h carnaval.var
scoreboard players add @s carnaval.clic 12
function carnaval:pnj/dire with storage carnaval:tmp
