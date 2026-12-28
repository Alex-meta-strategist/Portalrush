$execute unless data storage hdv:tmp l[$(n)] run return 0
$data modify storage hdv:tmp x set from storage hdv:tmp l[$(n)]
$data modify storage hdv:tmp x merge value {b:$(b),d:$(d)}
execute store result score #p hdv.var run data get storage hdv:tmp x.p
function hdv:texte/nombre
data modify storage hdv:tmp x.p set from storage hdv:tmp z.p
data modify storage hdv:tmp x.g set from storage hdv:tmp z.g
execute store result score #x hdv.var run data get storage hdv:tmp x.l
execute if score #x hdv.var matches 1 run function hdv:page/miennes_poser_1 with storage hdv:tmp x
execute if score #x hdv.var matches 2.. run function hdv:page/miennes_poser_2 with storage hdv:tmp x
