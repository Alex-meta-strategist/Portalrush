$execute if data storage iles:base iles.i$(n){j:$(j)} run data modify storage iles:base iles.i$(n).nom set value "$(nom)"
$execute if data storage iles:base iles.i$(n).membres[{j:$(j)}] run data modify storage iles:base iles.i$(n).membres[{j:$(j)}].nom set value "$(nom)"
