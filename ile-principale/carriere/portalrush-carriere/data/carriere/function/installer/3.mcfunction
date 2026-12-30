execute in minecraft:overworld run forceload add -352 -184 -340 -161
execute in minecraft:overworld unless loaded -352 260 -184 run return run schedule function carriere:installer/3 10t replace
execute in minecraft:overworld unless loaded -352 260 -168 run return run schedule function carriere:installer/3 10t replace
execute in minecraft:overworld unless loaded -352 260 -161 run return run schedule function carriere:installer/3 10t replace
execute in minecraft:overworld unless loaded -340 260 -184 run return run schedule function carriere:installer/3 10t replace
execute in minecraft:overworld unless loaded -340 260 -168 run return run schedule function carriere:installer/3 10t replace
execute in minecraft:overworld unless loaded -340 260 -161 run return run schedule function carriere:installer/3 10t replace
execute in minecraft:overworld run place template carriere:pose/m11_m6 -352 214 -184
schedule function carriere:installer/4 3t replace
