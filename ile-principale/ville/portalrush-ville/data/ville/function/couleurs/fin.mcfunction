execute in minecraft:overworld positioned 71.5 312.6 250.5 run tag @e[type=minecraft:text_display,tag=ville.texte,distance=..2] add ville.vieux
execute in minecraft:overworld if entity @e[type=minecraft:text_display,tag=ville.vieux] run summon minecraft:text_display 71.5 312.6 250.5 {Tags:["ville.texte"],text:{text:"MONTGOLFIÈRE",bold:true,color:"#FF9A8F"},background:-1441722095,shadow:true,line_width:1000,view_range:3.0f,brightness:{sky:15,block:15},Rotation:[180f,0f],transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[5f,5f,5f]}}
kill @e[type=minecraft:text_display,tag=ville.vieux]
data modify storage ville:etat couleurs set value "a7edf2c548"
execute in minecraft:overworld run forceload remove -4 205 81 264
tellraw @a {text:"Les ballons ont leurs nouvelles couleurs.",color:"green"}
