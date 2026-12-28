scoreboard players set #x hdv.var 0
$execute store result score #x hdv.var run data get storage hdv:marche cours."$(id)"
execute if score #x hdv.var matches 1.. run function hdv:marche/moyenne
$execute store result storage hdv:marche cours."$(id)" int 1 run scoreboard players get #u hdv.var
