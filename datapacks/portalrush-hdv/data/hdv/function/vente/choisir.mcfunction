scoreboard players remove #c hdv.var 100
data modify storage hdv:tmp a set value {}
execute store result storage hdv:tmp a.s int 1 run scoreboard players get #c hdv.var
execute store result storage hdv:tmp a.j int 1 run scoreboard players get @s hdv.id
function hdv:vente/lire with storage hdv:tmp a
execute unless data storage hdv:tmp b run return run function hdv:vente/refus {m:15}
data modify storage hdv:tmp c set value {}
data modify storage hdv:tmp c.objet set from storage hdv:tmp b
data remove storage hdv:tmp c.objet.Slot
data remove storage hdv:tmp c.objet.count
data modify storage hdv:tmp c.s set from storage hdv:tmp a.s
function hdv:vente/retenir with storage hdv:tmp a
function hdv:page/prix
