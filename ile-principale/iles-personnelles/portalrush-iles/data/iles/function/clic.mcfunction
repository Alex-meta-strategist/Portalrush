scoreboard players operation #c iles.var = @s iles
scoreboard players operation #cible iles.var = @s iles
scoreboard players set @s iles 0
scoreboard players enable @s iles
scoreboard players operation #c iles.var %= #100 iles.var
scoreboard players operation #cible iles.var /= #100 iles.var
execute unless score @s iles.id matches 1.. run return 0
function iles:donjon
execute if score #donjon iles.var matches 1 run dialog clear @s
execute if score #donjon iles.var matches 1 run return run title @s actionbar {"text":"Pas pendant un donjon","color":"#FF9080"}
function iles:joueur/synchro
function iles:couper
data modify storage iles:tmp a set value {}
execute store result storage iles:tmp a.j int 1 run scoreboard players get @s iles.id
execute store result storage iles:tmp a.n int 1 run scoreboard players get @s iles.ile
execute store result storage iles:tmp a.t int 1 run scoreboard players get #cible iles.var
execute if score #c iles.var matches 1 run return run function iles:page/accueil
execute if score #c iles.var matches 2 run return run function iles:creer
execute if score #c iles.var matches 3 run return run function iles:aller
execute if score #c iles.var matches 4 run return run function iles:clic_ville
execute if score #c iles.var matches 5 run return run function iles:page/rejoindre
execute if score #c iles.var matches 6 run return run function iles:page/membres
execute if score #c iles.var matches 7 run return run function iles:page/inviter
execute if score #c iles.var matches 8 run return run function iles:arrivee
execute if score #c iles.var matches 9 run return run function iles:page/quitter
execute if score #c iles.var matches 10 run return run function iles:quitter
execute if score #c iles.var matches 11 run return run function iles:page/supprimer
execute if score #c iles.var matches 12 run return run function iles:supprimer
execute if score #c iles.var matches 13 run return run dialog clear @s
execute if score #c iles.var matches 21 run return run function iles:demander
execute if score #c iles.var matches 22 run return run function iles:inviter
execute if score #c iles.var matches 23 run return run function iles:accepter
execute if score #c iles.var matches 24 run return run function iles:refuser
execute if score #c iles.var matches 25 run return run function iles:repondre
execute if score #c iles.var matches 26 run return run function iles:basculer
execute if score #c iles.var matches 27 run return run function iles:page/exclure with storage iles:tmp a
execute if score #c iles.var matches 28 run return run function iles:exclure
