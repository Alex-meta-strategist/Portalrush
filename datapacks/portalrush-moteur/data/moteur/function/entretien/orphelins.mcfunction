# Toutes les 20 secondes : supprime les pièces de modèle qui n'ont plus de monstre.
schedule function moteur:entretien/orphelins 20s replace
tag @e[type=minecraft:item_display,tag=moteur.os] add moteur.orphelin
execute as @e[type=minecraft:item_display,tag=moteur.racine] on passengers run tag @s remove moteur.orphelin
kill @e[type=minecraft:item_display,tag=moteur.orphelin]
# et l'inverse : les corps invisibles qui ont perdu leur modèle
tag @e[tag=moteur.monstre] add moteur.orphelin
execute as @e[type=minecraft:item_display,tag=moteur.racine] on vehicle run tag @s remove moteur.orphelin
execute as @e[tag=moteur.monstre,tag=moteur.orphelin] run function moteur:monstre/effacer_corps
