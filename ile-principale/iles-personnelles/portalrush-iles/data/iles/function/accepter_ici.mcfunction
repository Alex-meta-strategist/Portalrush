$execute unless data storage iles:base iles.i$(n).dem[{j:$(t)}] run return 0
$data remove storage iles:base iles.i$(n).dem[{j:$(t)}]
$execute store result score #i iles.var run data get storage iles:base joueurs.j$(t).ile
execute if score #i iles.var matches 1.. run return run data modify storage iles:tmp msg set value ["",{"text":"Ce joueur a déjà une île.","color":"#FF9080"}]
$function iles:ajouter {n:$(n),j:$(t)}
