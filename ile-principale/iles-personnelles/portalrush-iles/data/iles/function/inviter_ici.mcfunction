$execute unless data storage iles:base joueurs.j$(t) run return run function iles:page/inviter
$data modify storage iles:tmp a.nom set from storage iles:base iles.i$(n).nom
$data modify storage iles:tmp a.pour set from storage iles:base joueurs.j$(t).nom
$data remove storage iles:base joueurs.j$(t).inv[{n:$(n)}]
function iles:inviter_note with storage iles:tmp a
