# Cible : le numéro d'une île.
execute if score @s iles.ile matches 1.. run return run function iles:page/accueil
data modify storage iles:tmp a.nom set value ""
function iles:demander_ici with storage iles:tmp a
