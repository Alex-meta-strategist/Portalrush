execute in minecraft:overworld run forceload add -470 -164 -456 -161
execute in minecraft:overworld unless loaded -470 260 -164 run return run schedule function carriere:retirer/1 10t replace
execute in minecraft:overworld unless loaded -470 260 -161 run return run schedule function carriere:retirer/1 10t replace
execute in minecraft:overworld unless loaded -456 260 -164 run return run schedule function carriere:retirer/1 10t replace
execute in minecraft:overworld unless loaded -456 260 -161 run return run schedule function carriere:retirer/1 10t replace
execute in minecraft:overworld run place template carriere:origine/m15_m6 -470 248 -164
execute in minecraft:overworld run place template carriere:origine/m15_m6 -470 248 -164
schedule function carriere:retirer/2 3t replace
