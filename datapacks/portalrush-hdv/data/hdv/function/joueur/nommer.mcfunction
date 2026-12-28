# Le pseudo se lit sur un texte affiché : le jeu y écrit le nom du joueur désigné.
tag @s add hdv.nomme
summon minecraft:text_display ~ ~ ~ {Tags:["hdv.nom"],view_range:0f,text:{selector:"@a[tag=hdv.nomme,limit=1]"}}
data modify storage hdv:tmp a.n set value "un joueur"
data modify storage hdv:tmp a.n set from entity @n[type=minecraft:text_display,tag=hdv.nom,distance=..3] text.insertion
kill @e[type=minecraft:text_display,tag=hdv.nom,distance=..3]
tag @s remove hdv.nomme
