scoreboard players remove @s carnaval.sourit 1
execute if score @s carnaval.sourit matches ..0 run return run function carnaval:marotte/calme
scoreboard players add @s carnaval.visage 1
scoreboard players set #v carnaval.var 2
execute if score @s carnaval.visage matches ..3 run scoreboard players set #v carnaval.var 1
execute if score @s carnaval.sourit matches ..3 run scoreboard players set #v carnaval.var 1
execute if score #v carnaval.var matches 1 if items entity @s weapon.mainhand minecraft:stick[minecraft:custom_data~{carnaval_marotte:1b}] unless items entity @s weapon.mainhand minecraft:stick[minecraft:custom_data~{carnaval_marotte:1b},minecraft:custom_model_data={floats:[1.0f]}] run item modify entity @s weapon.mainhand carnaval:visage_1
execute if score #v carnaval.var matches 1 if items entity @s weapon.offhand minecraft:stick[minecraft:custom_data~{carnaval_marotte:1b}] unless items entity @s weapon.offhand minecraft:stick[minecraft:custom_data~{carnaval_marotte:1b},minecraft:custom_model_data={floats:[1.0f]}] run item modify entity @s weapon.offhand carnaval:visage_1
execute if score #v carnaval.var matches 2 if items entity @s weapon.mainhand minecraft:stick[minecraft:custom_data~{carnaval_marotte:1b}] unless items entity @s weapon.mainhand minecraft:stick[minecraft:custom_data~{carnaval_marotte:1b},minecraft:custom_model_data={floats:[2.0f]}] run item modify entity @s weapon.mainhand carnaval:visage_2
execute if score #v carnaval.var matches 2 if items entity @s weapon.offhand minecraft:stick[minecraft:custom_data~{carnaval_marotte:1b}] unless items entity @s weapon.offhand minecraft:stick[minecraft:custom_data~{carnaval_marotte:1b},minecraft:custom_model_data={floats:[2.0f]}] run item modify entity @s weapon.offhand carnaval:visage_2
