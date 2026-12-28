function hdv:marchand/retirer
summon minecraft:mannequin ~ ~ ~ {Tags:["hdv.marchand","hdv.corps"],Invulnerable:1b,immovable:1b,Silent:1b,hide_description:1b,profile:{texture:"hdv:entity/marchand",model:"wide"},pose:"standing"}
summon minecraft:interaction ~ ~-1 ~ {Tags:["hdv.marchand","hdv.comptoir"],width:3.4f,height:3.4f,response:1b}
summon minecraft:text_display ~ ~2.35 ~ {Tags:["hdv.marchand"],billboard:"center",view_range:.5f,background:0,shadow:1b,line_width:240,text:[{text:"Ristourne\n",color:"#FFC4DA",bold:true},{text:"Clic droit : hôtel des ventes",color:"#FFE8A0"}],transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[.8f,.8f,.8f],right_rotation:[0f,0f,0f,1f]}}
execute rotated ~ 0 as @e[type=minecraft:mannequin,tag=hdv.corps,distance=..1] run tp @s ~ ~ ~ ~ 0
data modify storage hdv:marche marchand set value 1
