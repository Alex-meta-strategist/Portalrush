$execute store result score #i iles.var run data get storage iles:base joueurs.j$(j).ile
execute if score #i iles.var matches 1.. run return run say Ce joueur fait déjà partie d'une île.
$data modify storage iles:base iles.i$(n) set from storage iles:base supprimees.i$(n)
$data modify storage iles:base iles.i$(n).membres set value []
$data modify storage iles:base iles.i$(n).dem set value []
$data remove storage iles:base supprimees.i$(n)
$data modify storage iles:base joueurs.j$(j).ile set value $(n)
$data modify storage iles:base joueurs.j$(j).b set value 1b
$execute as @a[scores={iles.id=$(j)}] run function iles:joueur/synchro
$say L'île de $(nom) est rendue.
