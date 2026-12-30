$data modify storage iles:base iles.i$(n).membres append value {j:$(j),nom:"$(nom)",b:1b}
$data remove storage iles:base iles.i$(n).dem[{j:$(j)}]
$data modify storage iles:base joueurs.j$(j).ile set value $(n)
$data modify storage iles:base joueurs.j$(j).b set value 1b
$data remove storage iles:base joueurs.j$(j).inv
$data modify storage iles:tmp msg set value ["",{"text":"$(nom) fait maintenant partie de l'île.","color":"#9BE070"}]
$execute as @a[scores={iles.id=$(j)}] at @s run function iles:ajoute {pour:"$(pour)"}
$execute as @a[scores={iles.id=$(o)}] run tellraw @s ["",{"text":"Brumelin : ","color":"#7CC8F0","bold":true},{"text":"$(nom)","color":"#FFD76A"},{"text":" a rejoint ton île.","color":"#E8EEF6"}]
