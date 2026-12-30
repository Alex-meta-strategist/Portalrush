function iles:joueur/synchro
execute if score @s iles.ile matches 1.. run return run function iles:page/accueil
execute store result score #t iles.var run time query gametime
execute if score @s iles.attente > #t iles.var run function iles:creer/trop_tot
execute if score @s iles.attente > #t iles.var run return run function iles:page/accueil
scoreboard players operation @s iles.attente = #t iles.var
scoreboard players add @s iles.attente 2400
scoreboard players add #derniere iles.ile 1
scoreboard players operation #cx iles.var = #derniere iles.ile
scoreboard players operation #cz iles.var = #derniere iles.ile
scoreboard players operation #cx iles.var %= #1000 iles.var
scoreboard players operation #cz iles.var /= #1000 iles.var
scoreboard players add #cx iles.var 1
scoreboard players add #cz iles.var 1
scoreboard players operation #cx iles.var *= #pas iles.var
scoreboard players operation #cz iles.var *= #pas iles.var
scoreboard players operation #ax iles.var = #cx iles.var
scoreboard players add #ax iles.var 0
scoreboard players operation #az iles.var = #cz iles.var
scoreboard players add #az iles.var 11
data modify storage iles:tmp c set value {y:101,r:180,membres:[],dem:[]}
execute store result storage iles:tmp c.n int 1 run scoreboard players get #derniere iles.ile
execute store result storage iles:tmp c.j int 1 run scoreboard players get @s iles.id
execute store result storage iles:tmp c.cx int 1 run scoreboard players get #cx iles.var
execute store result storage iles:tmp c.cz int 1 run scoreboard players get #cz iles.var
execute store result storage iles:tmp c.x int 1 run scoreboard players get #ax iles.var
execute store result storage iles:tmp c.z int 1 run scoreboard players get #az iles.var
function iles:creer/noter with storage iles:tmp c
dialog clear @s
title @s times 5 60 10
title @s subtitle {text:"Quelques secondes de patience",color:"#C8ECFA"}
title @s title {text:"Ton île prend forme...",color:"#9BE070",bold:true}
playsound minecraft:block.beacon.activate player @s ~ ~ ~ .8 1.2
schedule function iles:creer/chantier 5t replace
