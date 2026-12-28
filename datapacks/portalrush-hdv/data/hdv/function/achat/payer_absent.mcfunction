$execute store result score #x hdv.var run data get storage hdv:joueurs dus.j$(v).s
scoreboard players operation #x hdv.var += #g hdv.var
$execute store result storage hdv:joueurs dus.j$(v).s int 1 run scoreboard players get #x hdv.var
$execute store result score #x hdv.var run data get storage hdv:joueurs dus.j$(v).n
scoreboard players add #x hdv.var 1
$execute store result storage hdv:joueurs dus.j$(v).n int 1 run scoreboard players get #x hdv.var
