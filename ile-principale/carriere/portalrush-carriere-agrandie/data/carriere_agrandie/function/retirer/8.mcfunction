execute in minecraft:overworld run forceload add -575 -197 -573 -193
execute in minecraft:overworld unless loaded -575 260 -197 run return run schedule function carriere_agrandie:retirer/8 10t replace
execute in minecraft:overworld unless loaded -575 260 -193 run return run schedule function carriere_agrandie:retirer/8 10t replace
execute in minecraft:overworld unless loaded -573 260 -197 run return run schedule function carriere_agrandie:retirer/8 10t replace
execute in minecraft:overworld unless loaded -573 260 -193 run return run schedule function carriere_agrandie:retirer/8 10t replace
execute in minecraft:overworld run place template carriere_agrandie:origine/m18_m7 -575 246 -197
execute in minecraft:overworld run place template carriere_agrandie:origine/m18_m7 -575 246 -197
schedule function carriere_agrandie:retirer/9 3t replace
