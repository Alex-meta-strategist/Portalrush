# Opérateur : rend une île supprimée à son propriétaire, s'il n'en a pas d'autre. /function iles:admin/rendre {ile:3}
$execute unless data storage iles:base supprimees.i$(ile) run return run say Aucune île supprimée ne porte ce numéro.
$data modify storage iles:tmp z set from storage iles:base supprimees.i$(ile)
function iles:admin/rendre_ici with storage iles:tmp z
