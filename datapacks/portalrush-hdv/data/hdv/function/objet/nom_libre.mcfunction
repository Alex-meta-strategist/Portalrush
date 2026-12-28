# Un nom écrit à la main : on mesure ses lettres une à une pour l'aligner, et on le coupe s'il est trop long.
data modify storage hdv:tmp z set value {r:""}
scoreboard players set #w hdv.var 0
execute store result score #n hdv.var run data get storage hdv:tmp s
function hdv:objet/lettre
execute if score #w hdv.var matches ..0 run return 0
scoreboard players set #r hdv.var 896
scoreboard players operation #r hdv.var -= #w hdv.var
scoreboard players operation #x hdv.var = #r hdv.var
scoreboard players operation #x hdv.var %= #8 hdv.var
scoreboard players operation #r hdv.var /= #8 hdv.var
execute store result storage hdv:tmp z.a int 1 run scoreboard players get #r hdv.var
execute store result storage hdv:tmp z.b int 1 run scoreboard players get #x hdv.var
function hdv:objet/marge with storage hdv:tmp z
function hdv:objet/marge_coller with storage hdv:tmp z
data modify storage hdv:tmp f.n set from storage hdv:tmp z.r
