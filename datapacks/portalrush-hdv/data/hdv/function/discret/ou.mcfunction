data modify storage hdv:tmp ou set from entity @s Pos
execute store result score #x hdv.var run data get storage hdv:tmp ou[0] 50
execute store result score #y hdv.var run data get storage hdv:tmp ou[1] 50
execute store result score #z hdv.var run data get storage hdv:tmp ou[2] 50
data modify storage hdv:tmp ou set from entity @s Rotation
execute store result score #r hdv.var run data get storage hdv:tmp ou[0] 5
