function hdv:objet/fiche
scoreboard players add #types hdv.id 1
scoreboard players operation #t hdv.var = #types hdv.id
data modify storage hdv:tmp f.objet set from storage hdv:tmp c.objet
execute store result storage hdv:tmp f.t int 1 run scoreboard players get #t hdv.var
scoreboard players operation #x hdv.var = #t hdv.var
scoreboard players add #x hdv.var 1000000
execute store result storage hdv:tmp f.v int 1 run scoreboard players get #x hdv.var
data modify storage hdv:tmp f.p1 set value []
data modify storage hdv:tmp f.p10 set value []
data modify storage hdv:tmp f.p64 set value []
data modify storage hdv:marche types prepend from storage hdv:tmp f
