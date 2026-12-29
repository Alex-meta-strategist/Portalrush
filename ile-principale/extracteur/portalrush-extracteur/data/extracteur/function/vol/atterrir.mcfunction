# Posé sur une dalle ou un tapis, la case du dessus convient.
scoreboard players set #ok ext.var 0
scoreboard players operation #dir ext.var = @s ext.dir
function extracteur:poser/essayer
execute if score #ok ext.var matches 0 positioned ~ ~1 ~ run function extracteur:poser/essayer
execute if score #ok ext.var matches 1 run return run kill @s
scoreboard players set #serre ext.var 1
function extracteur:vol/rendre
