$data modify storage iles:base supprimees.i$(n) set from storage iles:base iles.i$(n)
$data modify storage iles:tmp l set from storage iles:base iles.i$(n).membres
execute if data storage iles:tmp l[0] run function iles:supprimer_membre with storage iles:tmp l[0]
$data remove storage iles:base iles.i$(n)
$data remove storage iles:base chantiers[{n:$(n)}]
$data modify storage iles:base joueurs.j$(j).ile set value 0
$data modify storage iles:base joueurs.j$(j).b set value 0b
$execute as @a[scores={iles.ile=$(n),iles.role=1}] at @s run function iles:supprimee
