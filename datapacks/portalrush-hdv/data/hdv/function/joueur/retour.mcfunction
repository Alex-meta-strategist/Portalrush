# Ce qui s'est vendu pendant son absence.
scoreboard players set @s hdv.quitte 0
tag @s remove hdv.ouvert
execute store result storage hdv:tmp a.j int 1 run scoreboard players get @s hdv.id
function hdv:joueur/toucher with storage hdv:tmp a
