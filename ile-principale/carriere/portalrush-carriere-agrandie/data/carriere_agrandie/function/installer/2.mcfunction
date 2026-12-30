execute in minecraft:overworld run forceload add -480 -262 -449 -257
execute in minecraft:overworld unless loaded -480 260 -262 run return run schedule function carriere_agrandie:installer/2 10t replace
execute in minecraft:overworld unless loaded -480 260 -257 run return run schedule function carriere_agrandie:installer/2 10t replace
execute in minecraft:overworld unless loaded -464 260 -262 run return run schedule function carriere_agrandie:installer/2 10t replace
execute in minecraft:overworld unless loaded -464 260 -257 run return run schedule function carriere_agrandie:installer/2 10t replace
execute in minecraft:overworld unless loaded -449 260 -262 run return run schedule function carriere_agrandie:installer/2 10t replace
execute in minecraft:overworld unless loaded -449 260 -257 run return run schedule function carriere_agrandie:installer/2 10t replace
execute in minecraft:overworld run place template carriere_agrandie:pose/m15_m9 -480 235 -262
schedule function carriere_agrandie:installer/3 3t replace
