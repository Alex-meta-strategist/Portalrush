# Ancienne version : trois cases à miner. Celle du milieu devient le coffre ; ce qu'un joueur y avait posé tombe au sol au lieu de disparaître.
execute store result score #a iles.var if entity @e[type=minecraft:marker,tag=iles.generateur,tag=!iles.coffre,distance=..1.1]
execute unless score #a iles.var matches 3 run return 0
tag @s add iles.coffre
execute as @e[type=minecraft:marker,tag=iles.generateur,tag=!iles.coffre,distance=..1.1] at @s run function iles:generateur/boucher
execute if block ~ ~ ~ #iles:ancien_generateur run setblock ~ ~ ~ minecraft:air
setblock ~ ~ ~ minecraft:chest[facing=west,type=single,waterlogged=false]{CustomName:{text:"Générateur"}} destroy
kill @e[type=minecraft:text_display,tag=iles.fixe,distance=..6]
summon minecraft:text_display ~-1.6 ~2.65 ~0 {Tags:["iles.fixe","iles.panneau"],Rotation:[90f,0f],view_range:.25f,background:0,shadow:1b,line_width:300,brightness:{sky:15,block:15},text:{text:"Générateur",color:"#FFD76A"},transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[.7f,.7f,.7f],right_rotation:[0f,0f,0f,1f]}}
