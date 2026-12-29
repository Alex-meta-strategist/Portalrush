execute in minecraft:overworld run forceload add -484 -34 -484 -33
execute in minecraft:overworld unless loaded -484 260 -34 run return run schedule function carriere_agrandie:installer/28 10t replace
execute in minecraft:overworld unless loaded -484 260 -33 run return run schedule function carriere_agrandie:installer/28 10t replace
execute in minecraft:overworld run place template carriere_agrandie:pose/m16_m2 -484 228 -34
schedule function carriere_agrandie:installer/29 3t replace
