data modify storage iles:tmp u set value {}
execute store result storage iles:tmp u.n int 1 run scoreboard players get @s iles.ile
function iles:page/rejoindre_nom with storage iles:tmp u
scoreboard players add #l iles.var 1
