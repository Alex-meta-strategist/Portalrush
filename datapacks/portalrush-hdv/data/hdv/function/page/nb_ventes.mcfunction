data modify storage hdv:tmp a set value {n:0}
execute store result storage hdv:tmp a.j int 1 run scoreboard players get @s hdv.id
execute store result storage hdv:tmp a.x int 1 run scoreboard players get #maximum hdv.var
function hdv:page/nb_ventes_lire with storage hdv:tmp a
execute store result storage hdv:tmp a.n int 1 run scoreboard players get #v hdv.var
