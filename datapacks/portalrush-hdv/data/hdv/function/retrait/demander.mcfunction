scoreboard players remove #c hdv.var 500000000
data modify storage hdv:tmp a set value {}
execute store result storage hdv:tmp a.o int 1 run scoreboard players get #c hdv.var
execute store result storage hdv:tmp a.v int 1 run scoreboard players get @s hdv.id
data remove storage hdv:tmp h
function hdv:retrait/lire with storage hdv:tmp a
execute unless data storage hdv:tmp h run return run function hdv:retrait/refus {m:18}
execute store result score #libre hdv.var run function hdv:objet/place
execute if score #libre hdv.var matches 0 run return run function hdv:retrait/refus {m:11}
data modify storage hdv:tmp a.t set from storage hdv:tmp h.t
data modify storage hdv:tmp a.l set from storage hdv:tmp h.l
data remove storage hdv:tmp don
function hdv:retrait/objet with storage hdv:tmp a
execute unless data storage hdv:tmp don run return run function hdv:retrait/refus {m:18}
data modify storage hdv:tmp don.count set from storage hdv:tmp a.l
function hdv:marche/effacer with storage hdv:tmp a
function hdv:objet/donner
scoreboard players set #m hdv.var 3
function hdv:bruit/oui
function hdv:page/miennes
