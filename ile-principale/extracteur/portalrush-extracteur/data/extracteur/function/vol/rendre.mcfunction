scoreboard players operation #qui ext.var = @s ext.qui
scoreboard players set #rendu ext.var 0
execute as @a if score @s iles.id = #qui ext.var at @s run function extracteur:vol/rendu
scoreboard players set #serre ext.var 0
execute if score #rendu ext.var matches 1 run return run kill @s
# Son lanceur est parti : l'objet attend par terre.
tag @s remove ext.vol
data merge entity @s {PickupDelay:0s}
