execute unless score @s iles.role matches 2 run return run function iles:page/accueil
function iles:supprimer_ici with storage iles:tmp a
function iles:sortir
data modify storage iles:tmp msg set value ["",{"text":"Ton île est supprimée.","color":"#FFD76A"}]
execute at @s run function iles:page/accueil
