execute in minecraft:overworld run forceload add -448 0 -435 15
execute in minecraft:overworld unless loaded -448 260 0 run return run schedule function carriere_agrandie:retirer/40 10t replace
execute in minecraft:overworld unless loaded -448 260 15 run return run schedule function carriere_agrandie:retirer/40 10t replace
execute in minecraft:overworld unless loaded -435 260 0 run return run schedule function carriere_agrandie:retirer/40 10t replace
execute in minecraft:overworld unless loaded -435 260 15 run return run schedule function carriere_agrandie:retirer/40 10t replace
execute in minecraft:overworld run place template carriere_agrandie:origine/m14_0 -448 226 0
execute in minecraft:overworld run place template carriere_agrandie:origine/m14_0 -448 226 0
schedule function carriere_agrandie:retirer/fin 3t replace
