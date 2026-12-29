execute in minecraft:overworld run forceload add -320 -71 -317 -65
execute in minecraft:overworld unless loaded -320 260 -71 run return run schedule function carriere:retirer/28 10t replace
execute in minecraft:overworld unless loaded -320 260 -65 run return run schedule function carriere:retirer/28 10t replace
execute in minecraft:overworld unless loaded -317 260 -71 run return run schedule function carriere:retirer/28 10t replace
execute in minecraft:overworld unless loaded -317 260 -65 run return run schedule function carriere:retirer/28 10t replace
execute in minecraft:overworld run place template carriere:origine/m10_m3 -320 243 -71
execute in minecraft:overworld run place template carriere:origine/m10_m3 -320 243 -71
schedule function carriere:retirer/29 3t replace
