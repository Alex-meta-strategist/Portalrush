# L'arrivée se fait maintenant ici.
execute unless score @s iles.role matches 2 run return run function iles:page/accueil
execute unless dimension iles:ciel run data modify storage iles:tmp msg set value ["",{"text":"Va d'abord sur ton île, à l'endroit voulu.","color":"#FF9080"}]
execute unless dimension iles:ciel run return run function iles:page/accueil
execute if block ~ ~-1 ~ #minecraft:air run data modify storage iles:tmp msg set value ["",{"text":"Pose d'abord les pieds sur un bloc.","color":"#FF9080"}]
execute if block ~ ~-1 ~ #minecraft:air run return run function iles:page/accueil
summon minecraft:marker ~ ~ ~ {Tags:["iles.ici"]}
execute store result storage iles:tmp a.x int 1 run data get entity @n[type=minecraft:marker,tag=iles.ici,distance=..1] Pos[0]
execute store result storage iles:tmp a.y int 1 run data get entity @n[type=minecraft:marker,tag=iles.ici,distance=..1] Pos[1]
execute store result storage iles:tmp a.z int 1 run data get entity @n[type=minecraft:marker,tag=iles.ici,distance=..1] Pos[2]
kill @e[type=minecraft:marker,tag=iles.ici,distance=..1]
execute store result storage iles:tmp a.r int 1 run data get entity @s Rotation[0]
function iles:arrivee_noter with storage iles:tmp a
data modify storage iles:tmp msg set value ["",{"text":"C'est noté : on arrivera ici.","color":"#9BE070"}]
playsound minecraft:entity.experience_orb.pickup master @s ~ ~ ~ .6 1.2
function iles:page/accueil
