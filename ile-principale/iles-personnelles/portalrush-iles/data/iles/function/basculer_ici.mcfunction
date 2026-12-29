$execute unless data storage iles:base iles.i$(n).membres[{j:$(t)}] run return 0
$execute store result score #i iles.var run data get storage iles:base joueurs.j$(t).b
$execute if score #i iles.var matches 1 run data modify storage iles:base iles.i$(n).membres[{j:$(t)}].b set value 0b
$execute if score #i iles.var matches 1 run data modify storage iles:base joueurs.j$(t).b set value 0b
$execute if score #i iles.var matches 0 run data modify storage iles:base iles.i$(n).membres[{j:$(t)}].b set value 1b
$execute if score #i iles.var matches 0 run data modify storage iles:base joueurs.j$(t).b set value 1b
$execute as @a[scores={iles.id=$(t)}] run function iles:joueur/synchro
$execute if score #i iles.var matches 0 as @a[scores={iles.id=$(t)}] run tellraw @s ["",{"text":"Brumelin : ","color":"#7CC8F0","bold":true},{"text":"Tu peux maintenant construire sur l'île.","color":"#E8EEF6"}]
$execute if score #i iles.var matches 1 as @a[scores={iles.id=$(t)}] run tellraw @s ["",{"text":"Brumelin : ","color":"#7CC8F0","bold":true},{"text":"Tu ne peux plus construire sur l'île.","color":"#E8EEF6"}]
