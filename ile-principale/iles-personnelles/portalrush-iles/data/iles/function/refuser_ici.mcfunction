$data remove storage iles:base iles.i$(n).dem[{j:$(t)}]
$execute as @a[scores={iles.id=$(t)}] run tellraw @s ["",{"text":"Brumelin : ","color":"#7CC8F0","bold":true},{"text":"Ta demande n'a pas été acceptée. Tu peux créer ta propre île !","color":"#E8EEF6"}]
