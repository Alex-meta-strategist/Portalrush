execute in minecraft:overworld run forceload add -288 -128 -282 -112
execute in minecraft:overworld unless loaded -288 260 -128 run return run schedule function carriere:installer/20 10t replace
execute in minecraft:overworld unless loaded -288 260 -112 run return run schedule function carriere:installer/20 10t replace
execute in minecraft:overworld unless loaded -282 260 -128 run return run schedule function carriere:installer/20 10t replace
execute in minecraft:overworld unless loaded -282 260 -112 run return run schedule function carriere:installer/20 10t replace
execute in minecraft:overworld run place template carriere:pose/m9_m4 -288 228 -128
schedule function carriere:installer/21 3t replace
