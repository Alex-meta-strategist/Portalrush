execute in minecraft:overworld run forceload add -481 -260 -481 -257
execute in minecraft:overworld unless loaded -481 260 -260 run return run schedule function carriere_agrandie:installer/1 10t replace
execute in minecraft:overworld unless loaded -481 260 -257 run return run schedule function carriere_agrandie:installer/1 10t replace
execute in minecraft:overworld run place template carriere_agrandie:pose/m16_m9 -481 244 -260
schedule function carriere_agrandie:installer/2 3t replace
