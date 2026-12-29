data modify storage iles:tmp pv set from storage iles:tmp pu
execute store success score #d iles.var run data modify storage iles:tmp pv set from entity @s UUID
execute if score #d iles.var matches 1 run return 0
execute unless score @s iles.id matches 1.. run return 0
playsound minecraft:entity.villager.yes neutral @s ~ ~ ~ .6 .8
function iles:couper
function iles:page/accueil
