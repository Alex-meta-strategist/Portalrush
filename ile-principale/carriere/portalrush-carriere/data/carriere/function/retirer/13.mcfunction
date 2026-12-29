execute in minecraft:overworld run forceload add -516 -128 -513 -127
execute in minecraft:overworld unless loaded -516 260 -128 run return run schedule function carriere:retirer/13 10t replace
execute in minecraft:overworld unless loaded -516 260 -127 run return run schedule function carriere:retirer/13 10t replace
execute in minecraft:overworld unless loaded -513 260 -128 run return run schedule function carriere:retirer/13 10t replace
execute in minecraft:overworld unless loaded -513 260 -127 run return run schedule function carriere:retirer/13 10t replace
execute in minecraft:overworld run place template carriere:origine/m17_m4 -516 251 -128
execute in minecraft:overworld run place template carriere:origine/m17_m4 -516 251 -128
schedule function carriere:retirer/14 3t replace
