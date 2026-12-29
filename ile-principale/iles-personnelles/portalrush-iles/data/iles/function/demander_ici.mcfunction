$execute unless data storage iles:base iles.i$(t) run return run function iles:page/rejoindre
$data modify storage iles:tmp a.nom set from storage iles:base joueurs.j$(j).nom
$data modify storage iles:tmp a.pour set from storage iles:base iles.i$(t).nom
$data modify storage iles:tmp a.o set from storage iles:base iles.i$(t).j
$execute if data storage iles:base iles.i$(t).dem[{j:$(j)}] run data modify storage iles:tmp msg set value ["",{"text":"Ta demande est déjà partie. Attends la réponse.","color":"#FFD76A"}]
$execute if data storage iles:base iles.i$(t).dem[{j:$(j)}] run return run function iles:page/rejoindre
function iles:demander_note with storage iles:tmp a
