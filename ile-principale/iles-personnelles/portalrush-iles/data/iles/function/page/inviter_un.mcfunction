data modify storage iles:tmp u set value {}
execute store result storage iles:tmp u.j int 1 run scoreboard players get @s iles.id
function iles:page/inviter_nom with storage iles:tmp u
scoreboard players add #l iles.var 1
