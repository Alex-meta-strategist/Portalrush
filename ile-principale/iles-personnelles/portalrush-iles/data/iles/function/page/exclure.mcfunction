execute unless score @s iles.role matches 2 run return run function iles:page/accueil
$execute unless data storage iles:base iles.i$(n).membres[{j:$(t)}] run return run function iles:page/membres
$data modify storage iles:tmp a.nom set from storage iles:base joueurs.j$(t).nom
function iles:page/exclure_nom with storage iles:tmp a
function iles:page/montrer
