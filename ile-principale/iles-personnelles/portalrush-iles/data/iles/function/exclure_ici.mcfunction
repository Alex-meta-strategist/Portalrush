$execute unless data storage iles:base iles.i$(n).membres[{j:$(t)}] run return 0
$function iles:enlever {n:$(n),j:$(t)}
data modify storage iles:tmp msg set value ["",{"text":"Ce joueur ne fait plus partie de l'île.","color":"#FFD76A"}]
$execute as @a[scores={iles.id=$(t)}] at @s run function iles:sortir
$execute as @a[scores={iles.id=$(t)}] run tellraw @s ["",{"text":"Brumelin : ","color":"#7CC8F0","bold":true},{"text":"Tu ne fais plus partie de l'île.","color":"#E8EEF6"}]
