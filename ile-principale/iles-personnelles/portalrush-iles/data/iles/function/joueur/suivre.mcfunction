# Deux fois par seconde.
execute unless score @s iles.id matches 1.. run function iles:joueur/nouveau
execute if score @s iles.quitte matches 1.. run function iles:joueur/retour
scoreboard players enable @s iles
function iles:objet/suivre
clear @s minecraft:chest[minecraft:custom_name={text:"Générateur"}]
execute if entity @s[tag=iles.aventure] unless dimension iles:ciel run function iles:joueur/survie
