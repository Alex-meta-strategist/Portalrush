execute in minecraft:overworld run forceload add -352 -70 -348 -65
execute in minecraft:overworld unless loaded -352 260 -70 run return run schedule function carriere_agrandie:retirer/27 10t replace
execute in minecraft:overworld unless loaded -352 260 -65 run return run schedule function carriere_agrandie:retirer/27 10t replace
execute in minecraft:overworld unless loaded -348 260 -70 run return run schedule function carriere_agrandie:retirer/27 10t replace
execute in minecraft:overworld unless loaded -348 260 -65 run return run schedule function carriere_agrandie:retirer/27 10t replace
execute in minecraft:overworld run place template carriere_agrandie:origine/m11_m3 -352 241 -70
execute in minecraft:overworld run place template carriere_agrandie:origine/m11_m3 -352 241 -70
schedule function carriere_agrandie:retirer/28 3t replace
