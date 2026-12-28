$execute unless data storage hdv:tmp l[$(n)] run return 0
$data modify storage hdv:tmp x set from storage hdv:tmp l[$(n)]
$data modify storage hdv:tmp x.b set value $(b)
execute store result score #p hdv.var run data get storage hdv:tmp x.u
function hdv:texte/nombre
data modify storage hdv:tmp x.p set from storage hdv:tmp z.p
data modify storage hdv:tmp x.g set from storage hdv:tmp z.g
execute store result score #x hdv.var run data get storage hdv:tmp x.t
execute if score #x hdv.var = @s hdv.type run return run function hdv:page/achat_ligne_choisie with storage hdv:tmp x
function hdv:page/achat_ligne_simple with storage hdv:tmp x
