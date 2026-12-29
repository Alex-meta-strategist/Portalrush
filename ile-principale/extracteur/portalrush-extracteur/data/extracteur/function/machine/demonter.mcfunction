scoreboard players operation #m ext.var = @s ext.m
execute positioned ^1 ^ ^ if block ~ ~ ~ minecraft:chest run setblock ~ ~ ~ minecraft:air destroy
execute positioned ^-1 ^ ^ if block ~ ~ ~ minecraft:chest run setblock ~ ~ ~ minecraft:air destroy
execute if block ~ ~ ~ minecraft:barrier run setblock ~ ~ ~ minecraft:air
execute as @e[type=minecraft:item,distance=..5] if items entity @s contents minecraft:chest[minecraft:custom_name={text:"Entrée : équipement à affinités"}] run kill @s
execute as @e[type=minecraft:item,distance=..5] if items entity @s contents minecraft:chest[minecraft:custom_name={text:"Sortie : cristaux"}] run kill @s
execute positioned ~ ~1 ~ as @e[tag=ext.piece,distance=..3] if score @s ext.m = #m ext.var run kill @s
summon minecraft:item ~ ~.4 ~ {PickupDelay:10s,Tags:["ext.vu"],Item:{id:"minecraft:carrot_on_a_stick",count:1,components:{"minecraft:item_model":"extracteur:extracteur","minecraft:item_name":{"text":"Extracteur","color":"#E8B060"},"minecraft:lore":[{"text":"Clic droit sur ton île personnelle : le lancer.","color":"#D8DDE6","italic":false},{"text":"Il s'installe là où il tombe.","color":"#D8DDE6","italic":false},{"text":"Change l'équipement à affinités en cristaux.","color":"#D8DDE6","italic":false}],"minecraft:custom_data":{extracteur:1b},"minecraft:max_stack_size":1,"minecraft:rarity":"epic","minecraft:unbreakable":{},"minecraft:tooltip_display":{"hidden_components":["minecraft:unbreakable"]}}}}
playsound minecraft:block.copper.break master @a[distance=..24] ~ ~ ~ 1 0.8
kill @s
