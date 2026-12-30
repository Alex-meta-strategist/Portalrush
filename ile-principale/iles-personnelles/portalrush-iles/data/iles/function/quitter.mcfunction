execute unless score @s iles.role matches 1 run return run function iles:page/accueil
function iles:enlever with storage iles:tmp a
function iles:sortir
data modify storage iles:tmp msg set value ["",{"text":"Tu as quitté l'île.","color":"#FFD76A"}]
execute at @s run function iles:page/accueil
