execute in minecraft:overworld run forceload add -288 -130 -287 -129
execute in minecraft:overworld unless loaded -288 260 -130 run return run schedule function carriere:retirer/12 10t replace
execute in minecraft:overworld unless loaded -288 260 -129 run return run schedule function carriere:retirer/12 10t replace
execute in minecraft:overworld unless loaded -287 260 -130 run return run schedule function carriere:retirer/12 10t replace
execute in minecraft:overworld unless loaded -287 260 -129 run return run schedule function carriere:retirer/12 10t replace
execute in minecraft:overworld run place template carriere:origine/m9_m5 -288 239 -130
execute in minecraft:overworld run place template carriere:origine/m9_m5 -288 239 -130
schedule function carriere:retirer/13 3t replace
