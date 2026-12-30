$execute store result score #i iles.var run data get storage iles:base iles.i$(n).membres
execute if score #i iles.var matches 8.. run return run data modify storage iles:tmp msg set value ["",{"text":"Cette île a déjà 8 membres.","color":"#FF9080"}]
$data modify storage iles:tmp m set value {n:$(n),j:$(j)}
$data modify storage iles:tmp m.nom set from storage iles:base joueurs.j$(j).nom
$data modify storage iles:tmp m.o set from storage iles:base iles.i$(n).j
$data modify storage iles:tmp m.pour set from storage iles:base iles.i$(n).nom
function iles:ajouter_note with storage iles:tmp m
