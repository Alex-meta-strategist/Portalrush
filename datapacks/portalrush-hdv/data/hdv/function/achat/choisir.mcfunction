$scoreboard players set @s hdv.lot $(l)
function hdv:achat/viser
execute unless data storage hdv:tmp o run return run function hdv:achat/rate
execute store result score @s hdv.offre run data get storage hdv:tmp o.o
execute store result score @s hdv.accord run data get storage hdv:tmp o.p
function hdv:page/confirmer
