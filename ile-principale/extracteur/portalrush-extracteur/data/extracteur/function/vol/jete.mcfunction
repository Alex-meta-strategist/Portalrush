# Jeté avec la touche « jeter » : même chose qu'un clic droit, si son lanceur a le droit de construire ici.
tag @s add ext.vu
scoreboard players set #qui ext.var 0
execute on origin if entity @s[type=minecraft:player] if score @s iles.b matches 1 if score @s iles.ile matches 1.. run function extracteur:vol/jeteur
execute if score #qui ext.var matches 0 run return 0
tag @s add ext.vol
scoreboard players operation @s ext.qui = #qui ext.var
scoreboard players operation @s ext.dir = #dir ext.var
data merge entity @s {PickupDelay:32767,Invulnerable:1b}
