execute in minecraft:overworld run forceload add -465 -192 -449 -162
execute in minecraft:overworld unless loaded -465 260 -192 run return run schedule function carriere_agrandie:installer/15 10t replace
execute in minecraft:overworld unless loaded -465 260 -176 run return run schedule function carriere_agrandie:installer/15 10t replace
execute in minecraft:overworld unless loaded -465 260 -162 run return run schedule function carriere_agrandie:installer/15 10t replace
execute in minecraft:overworld unless loaded -449 260 -192 run return run schedule function carriere_agrandie:installer/15 10t replace
execute in minecraft:overworld unless loaded -449 260 -176 run return run schedule function carriere_agrandie:installer/15 10t replace
execute in minecraft:overworld unless loaded -449 260 -162 run return run schedule function carriere_agrandie:installer/15 10t replace
execute in minecraft:overworld run place template carriere_agrandie:pose/m15_m6 -465 244 -192
schedule function carriere_agrandie:installer/16 3t replace
