execute in minecraft:overworld run forceload add -521 -146 -513 -129
execute in minecraft:overworld unless loaded -521 260 -146 run return run schedule function carriere:installer/4 10t replace
execute in minecraft:overworld unless loaded -521 260 -130 run return run schedule function carriere:installer/4 10t replace
execute in minecraft:overworld unless loaded -521 260 -129 run return run schedule function carriere:installer/4 10t replace
execute in minecraft:overworld unless loaded -513 260 -146 run return run schedule function carriere:installer/4 10t replace
execute in minecraft:overworld unless loaded -513 260 -130 run return run schedule function carriere:installer/4 10t replace
execute in minecraft:overworld unless loaded -513 260 -129 run return run schedule function carriere:installer/4 10t replace
execute in minecraft:overworld run place template carriere:pose/m17_m5 -521 239 -146
schedule function carriere:installer/5 3t replace
