tag @s add iles.quai
execute unless score @s iles.id matches 1.. run return 0
function iles:joueur/synchro
execute if score @s iles.ile matches 1.. run return run function iles:aller
function iles:couper
schedule function iles:quai_couper 12t replace
function iles:page/accueil
