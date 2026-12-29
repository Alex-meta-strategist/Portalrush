function iles:joueur/synchro
execute unless score @s iles.ile matches 1.. run return run function iles:page/accueil
dialog clear @s
ride @s dismount
function iles:aller/partir
function iles:aller/bienvenue with storage iles:tmp p
