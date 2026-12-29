$execute unless data storage iles:base joueurs.j$(j).inv[{n:$(t)}] run return 0
$data remove storage iles:base joueurs.j$(j).inv[{n:$(t)}]
$execute unless data storage iles:base iles.i$(t) run return run data modify storage iles:tmp msg set value ["",{"text":"Cette île n'existe plus.","color":"#FF9080"}]
$function iles:ajouter {n:$(t),j:$(j)}
