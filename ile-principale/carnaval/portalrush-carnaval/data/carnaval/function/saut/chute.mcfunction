scoreboard players set @s carnaval.sourit 28
scoreboard players set @s carnaval.bas -999
execute in minecraft:overworld run tp @s -223 252 94.5 90 0
function carnaval:saut/finir
effect give @s minecraft:resistance 2 4 true
effect give @s minecraft:slow_falling 1 0 true
playsound minecraft:entity.witch.celebrate neutral @s ~ ~ ~ .7 1.5
title @s times 0 30 10
title @s subtitle [{text:"Grelotin t'a rattrapé. Cette fois.",color:"#ffe9b0"}]
title @s title [{text:"Plouf !",color:"#ff6b6b",bold:true}]
