effect give @s minecraft:jump_boost 1 1 true
execute if score @s carnaval.bonus matches 1 run return 0
scoreboard players set @s carnaval.bonus 1
attribute @s minecraft:safe_fall_distance modifier add carnaval:marotte 2 add_value
title @s actionbar ["",{text:"La Marotte éclate de rire : ",color:"#ffd76a",bold:true},{text:"grand saut !",color:"#9fe0b0",bold:true}]
playsound minecraft:entity.witch.celebrate player @s ~ ~ ~ .5 1.6
