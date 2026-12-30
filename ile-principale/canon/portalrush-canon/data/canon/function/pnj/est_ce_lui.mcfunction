data modify storage canon:tmp v set from storage canon:tmp u
execute store success score #d canon.var run data modify storage canon:tmp v set from entity @s UUID
execute if score #d canon.var matches 0 run function canon:pnj/parler
