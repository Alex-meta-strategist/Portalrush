# hdv:tmp o : l'offre la moins chère de ce lot. hdv:tmp y : l'objet.
data remove storage hdv:tmp o
data remove storage hdv:tmp y
data modify storage hdv:tmp a set value {}
execute store result storage hdv:tmp a.t int 1 run scoreboard players get @s hdv.type
execute store result storage hdv:tmp a.l int 1 run scoreboard players get @s hdv.lot
function hdv:achat/viser_lire with storage hdv:tmp a
