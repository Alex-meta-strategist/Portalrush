$data modify storage hdv:tmp y set from storage hdv:marche types[{t:$(t)}]
execute unless data storage hdv:tmp y.objet.components run function hdv:page/lire_cours with storage hdv:tmp y.objet
