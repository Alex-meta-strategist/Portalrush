$data modify storage iles:base joueurs.j$(j).ile set value 0
$data modify storage iles:base joueurs.j$(j).b set value 0b
data remove storage iles:tmp l[0]
execute if data storage iles:tmp l[0] run function iles:supprimer_membre with storage iles:tmp l[0]
