execute in minecraft:overworld run kill @e[tag=ext.decor]
execute in minecraft:overworld run setblock -577 244 -141 minecraft:stripped_dark_oak_log[axis=y]
execute in minecraft:overworld run setblock -576 244 -141 minecraft:dark_oak_planks
execute in minecraft:overworld run setblock -575 244 -141 minecraft:barrel[facing=south,open=false]
execute in minecraft:overworld run setblock -574 244 -141 minecraft:dark_oak_planks
execute in minecraft:overworld run setblock -573 244 -141 minecraft:barrel[facing=south,open=false]
execute in minecraft:overworld run setblock -572 244 -141 minecraft:dark_oak_planks
execute in minecraft:overworld run setblock -571 244 -141 minecraft:stripped_dark_oak_log[axis=y]
execute in minecraft:overworld run setblock -577 245 -141 minecraft:lantern[hanging=false,waterlogged=false]
execute in minecraft:overworld run setblock -572 245 -141 minecraft:amethyst_cluster[facing=up,waterlogged=false]
execute in minecraft:overworld run setblock -571 245 -141 minecraft:lantern[hanging=false,waterlogged=false]
execute in minecraft:overworld run setblock -11 300 173 minecraft:barrier
execute in minecraft:overworld run summon minecraft:mannequin -573.500 244.0 -142.000 {Tags:["ext.decor","ext.corps"],Rotation:[0f,0f],Invulnerable:1b,immovable:1b,Silent:1b,hide_description:1b,profile:{texture:"extracteur:entity/facette",model:"slim"},pose:"standing"}
execute in minecraft:overworld run summon minecraft:interaction -573.500 244.0 -142.000 {Tags:["ext.decor","ext.pnj"],width:1.8f,height:2.2f,response:1b}
execute in minecraft:overworld run summon minecraft:text_display -573.500 246.35 -142.000 {Tags:["ext.decor"],billboard:"center",view_range:.5f,background:0,shadow:1b,line_width:240,text:[{"text":"Facette\n","color":"#C58BFF","bold":true},{"text":"Clic droit : extracteur, 10 000 Skycoins","color":"#FFE8A0"}],transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.8f,0.8f,0.8f],right_rotation:[0f,0f,0f,1f]}}
execute in minecraft:overworld run summon minecraft:item_display -575.500 245.32 -140.500 {Tags:["ext.decor","ext.modele"],Rotation:[0f,0f],view_range:1f,teleport_duration:3,brightness:{sky:15,block:12},item_display:"none",item:{id:"minecraft:stick",count:1,components:{"minecraft:item_model":"extracteur:machine"}},transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.6f,0.6f,0.6f],right_rotation:[0f,0f,0f,1f]}}
execute in minecraft:overworld run summon minecraft:item_display -575.500 245.99 -140.500 {Tags:["ext.decor","ext.cristal"],Rotation:[0f,0f],view_range:1f,teleport_duration:3,brightness:{sky:15,block:15},item_display:"none",item:{id:"minecraft:stick",count:1,components:{"minecraft:item_model":"extracteur:prisme"}},transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.5f,0.5f,0.5f],right_rotation:[0f,0f,0f,1f]}}
execute in minecraft:overworld run summon minecraft:item_display -10.500 300.5 173.500 {Tags:["ext.decor"],Rotation:[0f,0f],view_range:1f,teleport_duration:3,brightness:{sky:15,block:12},item_display:"none",item:{id:"minecraft:stick",count:1,components:{"minecraft:item_model":"extracteur:table"}},transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1f,1f,1f],right_rotation:[0f,0f,0f,1f]}}
execute in minecraft:overworld run summon minecraft:interaction -10.500 300.0 173.500 {Tags:["ext.decor","ext.table"],width:1.6f,height:1.5f,response:1b}
execute in minecraft:overworld run summon minecraft:text_display -10.500 302.1 173.500 {Tags:["ext.decor"],billboard:"center",view_range:.5f,background:0,shadow:1b,line_width:240,text:[{"text":"Table de sertissage\n","color":"#C58BFF","bold":true},{"text":"Clic droit, équipement en main : ajouter des cristaux","color":"#FFE8A0"}],transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.8f,0.8f,0.8f],right_rotation:[0f,0f,0f,1f]}}
data modify storage extracteur:etat version set value "dd3e3cd572"
execute in minecraft:overworld run forceload remove -578 -147 -568 -137
execute in minecraft:overworld run forceload remove -13 171 -9 175
