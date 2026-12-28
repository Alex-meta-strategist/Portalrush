data modify storage hdv:tmp z set value {}
data modify storage hdv:tmp z.a set from storage hdv:tmp c.objet.id
data modify storage hdv:tmp z.b set from storage hdv:tmp c.objet.components."minecraft:potion_contents".potion
function hdv:objet/potion_cle with storage hdv:tmp z
