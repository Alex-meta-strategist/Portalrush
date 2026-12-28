execute unless score @s hdv.offre matches 1.. run return run function hdv:page/achat
data modify storage hdv:tmp a set value {}
execute store result storage hdv:tmp a.t int 1 run scoreboard players get @s hdv.type
execute store result storage hdv:tmp a.l int 1 run scoreboard players get @s hdv.lot
execute store result storage hdv:tmp a.o int 1 run scoreboard players get @s hdv.offre
scoreboard players set @s hdv.offre 0
data remove storage hdv:tmp o
data remove storage hdv:tmp y
function hdv:achat/relire with storage hdv:tmp a
execute unless data storage hdv:tmp o run return run function hdv:achat/rate
execute store result score #prix hdv.var run data get storage hdv:tmp o.p
execute store result score #vendeur hdv.var run data get storage hdv:tmp o.v
execute unless score #prix hdv.var = @s hdv.accord run return run function hdv:achat/rate
execute if score #vendeur hdv.var = @s hdv.id run return run function hdv:achat/refus {m:13}
execute if score @s skycoins < #prix hdv.var run return run function hdv:achat/refus {m:10}
execute store result score #libre hdv.var run function hdv:objet/place
execute if score #libre hdv.var matches 0 run return run function hdv:achat/refus {m:11}
# Tout est bon : l'offre disparaît, l'argent change de main, l'objet aussi, dans le même instant.
execute store result storage hdv:tmp a.v int 1 run scoreboard players get #vendeur hdv.var
function hdv:marche/effacer with storage hdv:tmp a
scoreboard players operation @s skycoins -= #prix hdv.var
data modify storage hdv:tmp don set from storage hdv:tmp y.objet
data modify storage hdv:tmp don.count set from storage hdv:tmp a.l
function hdv:objet/donner
function hdv:achat/payer
function hdv:marche/cours
function hdv:marche/noter
scoreboard players set #m hdv.var 1
function hdv:bruit/oui
function hdv:page/achat
