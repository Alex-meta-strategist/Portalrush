execute unless data storage hdv:tmp k[0] run return 0
data modify storage hdv:tmp e set from storage hdv:tmp k[0].objet
execute store success score #d hdv.var run data modify storage hdv:tmp e set from storage hdv:tmp c.objet
execute if score #d hdv.var matches 0 run return run execute store result score #t hdv.var run data get storage hdv:tmp k[0].t
data remove storage hdv:tmp k[0]
function hdv:marche/comparer
