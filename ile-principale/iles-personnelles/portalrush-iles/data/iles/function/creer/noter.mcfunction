$data modify storage iles:tmp c.nom set from storage iles:base joueurs.j$(j).nom
$data modify storage iles:base iles.i$(n) set from storage iles:tmp c
$data modify storage iles:base joueurs.j$(j).ile set value $(n)
$data modify storage iles:base joueurs.j$(j).b set value 1b
$data remove storage iles:base joueurs.j$(j).inv
$data modify storage iles:base chantiers append value {n:$(n),j:$(j),x:$(cx),z:$(cz)}
