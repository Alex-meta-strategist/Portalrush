setblock ~ ~ ~ minecraft:barrier
$execute positioned ^1 ^ ^ run setblock ~ ~ ~ minecraft:chest[facing=$(f),type=single,waterlogged=false]{CustomName:{text:"Entrée : équipement à affinités"}}
$execute positioned ^-1 ^ ^ run setblock ~ ~ ~ minecraft:chest[facing=$(f),type=single,waterlogged=false]{CustomName:{text:"Sortie : cristaux"}}
$summon minecraft:marker ~ ~ ~ {Tags:["ext.machine","ext.neuf"],Rotation:[$(r)f,0f]}
$summon minecraft:item_display ~ ~.5 ~ {Tags:["ext.piece","ext.neuf"],Rotation:[$(m)f,0f],view_range:1f,teleport_duration:3,item_display:"none",item:{id:"minecraft:stick",count:1,components:{"minecraft:item_model":"extracteur:machine"}},transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1f,1f,1f],right_rotation:[0f,0f,0f,1f]}}
summon minecraft:item_display ~ ~1.62 ~ {Tags:["ext.piece","ext.neuf","ext.cristal"],Rotation:[0f,0f],view_range:1f,teleport_duration:3,brightness:{sky:15,block:15},item_display:"none",item:{id:"minecraft:stick",count:1,components:{"minecraft:item_model":"extracteur:prisme"}},transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.8f,0.8f,0.8f],right_rotation:[0f,0f,0f,1f]}}
summon minecraft:text_display ~ ~2.15 ~ {Tags:["ext.piece","ext.neuf","ext.texte"],billboard:"center",view_range:.3f,background:0,shadow:1b,line_width:240,brightness:{sky:15,block:15},text:[{"text":"Extracteur\n","color":"#E8B060","bold":true},{"text":"Mets un équipement à affinités dans l'entrée","color":"#D8DDE6"}],transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[.55f,.55f,.55f],right_rotation:[0f,0f,0f,1f]}}
execute positioned ^1 ^1.15 ^-.2 run summon minecraft:text_display ~ ~ ~ {Tags:["ext.piece","ext.neuf","ext.nom"],billboard:"center",view_range:.2f,background:0,shadow:1b,line_width:240,brightness:{sky:15,block:15},text:{"text":"Entrée","color":"#FFD76A"},transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[.5f,.5f,.5f],right_rotation:[0f,0f,0f,1f]}}
execute positioned ^-1 ^1.15 ^-.2 run summon minecraft:text_display ~ ~ ~ {Tags:["ext.piece","ext.neuf","ext.nom"],billboard:"center",view_range:.2f,background:0,shadow:1b,line_width:240,brightness:{sky:15,block:15},text:{"text":"Sortie","color":"#9BE070"},transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[.5f,.5f,.5f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players add #dernier ext.m 1
execute as @e[tag=ext.neuf,distance=..4] run scoreboard players operation @s ext.m = #dernier ext.m
scoreboard players set @e[type=minecraft:marker,tag=ext.neuf,distance=..4] ext.t 0
scoreboard players set @e[type=minecraft:marker,tag=ext.neuf,distance=..4] ext.e 0
tag @e[tag=ext.neuf,distance=..4] remove ext.neuf
playsound minecraft:block.anvil.land master @a[distance=..24] ~ ~ ~ 0.5 1.3
playsound minecraft:block.amethyst_block.chime master @a[distance=..24] ~ ~ ~ 1 0.8
particle minecraft:poof ~ ~.5 ~ .9 .4 .5 0.02 25
