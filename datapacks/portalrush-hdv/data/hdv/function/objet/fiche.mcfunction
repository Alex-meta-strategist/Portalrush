# Entrée : hdv:tmp c.objet {id,components}. Sortie : hdv:tmp f {n,m,i,k,q,c}.
data remove storage hdv:tmp f
function hdv:objet/fiche_id with storage hdv:tmp c.objet
execute unless data storage hdv:tmp f.n run data modify storage hdv:tmp f set value {"n":"Objet inconnu","m":"","i":"","c":5}
execute unless data storage hdv:tmp f.k run data modify storage hdv:tmp f.k set value "white"
data modify storage hdv:tmp f.q set value "#4A2838"
execute unless data storage hdv:tmp c.objet.components run return 0
execute if data storage hdv:tmp c.objet.components."minecraft:enchantments" run data modify storage hdv:tmp f.q set value "#8038A8"
execute if data storage hdv:tmp c.objet.components."minecraft:potion_contents".potion run function hdv:objet/potion
execute if data storage hdv:tmp c.objet.components."minecraft:item_model" run function hdv:objet/modele
data remove storage hdv:tmp s
data modify storage hdv:tmp s set string storage hdv:tmp c.objet.components."minecraft:item_name"
data modify storage hdv:tmp s set string storage hdv:tmp c.objet.components."minecraft:item_name".text
data modify storage hdv:tmp s set string storage hdv:tmp c.objet.components."minecraft:custom_name"
data modify storage hdv:tmp s set string storage hdv:tmp c.objet.components."minecraft:custom_name".text
execute if data storage hdv:tmp s run function hdv:objet/nom_libre
