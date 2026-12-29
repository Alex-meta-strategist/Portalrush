# Toutes les 5 secondes : retire les symboles qui ont perdu leur monstre.
tag @e[type=minecraft:text_display,tag=affinites.symbole] add affinites.perdu
execute as @e[type=minecraft:item_display,tag=moteur.racine] on passengers run tag @s remove affinites.perdu
kill @e[type=minecraft:text_display,tag=affinites.perdu]
