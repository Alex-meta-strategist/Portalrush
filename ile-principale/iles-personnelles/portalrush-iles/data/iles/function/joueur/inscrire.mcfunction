$execute unless data storage iles:base joueurs.j$(j) run data modify storage iles:base joueurs.j$(j) set value {ile:0,b:0b}
$data modify storage iles:base joueurs.j$(j).nom set value "$(nom)"
$execute store result storage iles:tmp w.n int 1 run data get storage iles:base joueurs.j$(j).ile
function iles:joueur/renommer with storage iles:tmp w
