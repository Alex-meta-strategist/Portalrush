execute in minecraft:overworld run forceload add -584 -96 -577 -85
execute in minecraft:overworld unless loaded -584 260 -96 run return run schedule function carriere_agrandie:installer/22 10t replace
execute in minecraft:overworld unless loaded -584 260 -85 run return run schedule function carriere_agrandie:installer/22 10t replace
execute in minecraft:overworld unless loaded -577 260 -96 run return run schedule function carriere_agrandie:installer/22 10t replace
execute in minecraft:overworld unless loaded -577 260 -85 run return run schedule function carriere_agrandie:installer/22 10t replace
execute in minecraft:overworld run place template carriere_agrandie:pose/m19_m3 -584 238 -96
schedule function carriere_agrandie:installer/23 3t replace
