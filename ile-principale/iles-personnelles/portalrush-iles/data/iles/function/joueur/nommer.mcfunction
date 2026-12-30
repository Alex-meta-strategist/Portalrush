tag @s add iles.nomme
summon minecraft:text_display ~ ~ ~ {Tags:["iles.nom"],view_range:0f,text:{selector:"@a[tag=iles.nomme,limit=1]"}}
data modify storage iles:tmp w set value {nom:"inconnu"}
data modify storage iles:tmp w.nom set from entity @n[type=minecraft:text_display,tag=iles.nom,distance=..3] text.insertion
kill @e[type=minecraft:text_display,tag=iles.nom,distance=..3]
tag @s remove iles.nomme
execute store result storage iles:tmp w.j int 1 run scoreboard players get @s iles.id
function iles:joueur/inscrire with storage iles:tmp w
