execute in minecraft:overworld run forceload add -352 -64 -342 -59
execute in minecraft:overworld unless loaded -352 260 -64 run return run schedule function carriere_agrandie:retirer/33 10t replace
execute in minecraft:overworld unless loaded -352 260 -59 run return run schedule function carriere_agrandie:retirer/33 10t replace
execute in minecraft:overworld unless loaded -342 260 -64 run return run schedule function carriere_agrandie:retirer/33 10t replace
execute in minecraft:overworld unless loaded -342 260 -59 run return run schedule function carriere_agrandie:retirer/33 10t replace
execute in minecraft:overworld run place template carriere_agrandie:origine/m11_m2 -352 241 -64
execute in minecraft:overworld run place template carriere_agrandie:origine/m11_m2 -352 241 -64
schedule function carriere_agrandie:retirer/34 3t replace
