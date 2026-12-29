data modify storage iles:tmp l set value []
$data modify storage iles:tmp l set from storage iles:base joueurs.j$(j).inv
execute if data storage iles:tmp l[0] run function iles:page/invitation_un with storage iles:tmp l[0]
