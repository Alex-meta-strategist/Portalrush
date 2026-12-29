function iles:joueur/synchro
data modify storage iles:tmp q set value {}
execute store result storage iles:tmp q.j int 1 run scoreboard players get @s iles.id
execute store result storage iles:tmp q.n int 1 run scoreboard players get @s iles.ile
execute if score @s iles.role matches 0 run function iles:page/sans with storage iles:tmp q
execute if score @s iles.role matches 1.. run function iles:page/avec with storage iles:tmp q
function iles:page/montrer
