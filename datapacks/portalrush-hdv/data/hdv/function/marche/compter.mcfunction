# Le prix le plus bas à l'unité, et le ménage quand il n'y a plus rien.
$data modify storage hdv:tmp w set from storage hdv:marche types[{t:$(t)}]
scoreboard players set #u hdv.var 2000000000
scoreboard players set #x hdv.var 2000000000
execute if data storage hdv:tmp w.p1[0] store result score #x hdv.var run data get storage hdv:tmp w.p1[0].p
execute if score #x hdv.var < #u hdv.var run scoreboard players operation #u hdv.var = #x hdv.var
scoreboard players set #x hdv.var 2000000000
execute if data storage hdv:tmp w.p10[0] store result score #x hdv.var run data get storage hdv:tmp w.p10[0].p
execute if data storage hdv:tmp w.p10[0] run scoreboard players add #x hdv.var 9
execute if data storage hdv:tmp w.p10[0] run scoreboard players operation #x hdv.var /= #10 hdv.var
execute if score #x hdv.var < #u hdv.var run scoreboard players operation #u hdv.var = #x hdv.var
scoreboard players set #x hdv.var 2000000000
execute if data storage hdv:tmp w.p64[0] store result score #x hdv.var run data get storage hdv:tmp w.p64[0].p
execute if data storage hdv:tmp w.p64[0] run scoreboard players add #x hdv.var 63
execute if data storage hdv:tmp w.p64[0] run scoreboard players operation #x hdv.var /= #64 hdv.var
execute if score #x hdv.var < #u hdv.var run scoreboard players operation #u hdv.var = #x hdv.var
$execute if score #u hdv.var matches 2000000000 run return run data remove storage hdv:marche types[{t:$(t)}]
$execute store result storage hdv:marche types[{t:$(t)}].u int 1 run scoreboard players get #u hdv.var
