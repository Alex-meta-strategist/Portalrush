data modify storage hdv:tmp v set from storage hdv:tmp u
execute store success score #d hdv.var run data modify storage hdv:tmp v set from entity @s UUID
execute if score #d hdv.var matches 0 run function hdv:ouvrir
