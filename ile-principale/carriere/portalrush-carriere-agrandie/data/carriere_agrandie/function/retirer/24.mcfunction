execute in minecraft:overworld run forceload add -544 -83 -537 -74
execute in minecraft:overworld unless loaded -544 260 -83 run return run schedule function carriere_agrandie:retirer/24 10t replace
execute in minecraft:overworld unless loaded -544 260 -74 run return run schedule function carriere_agrandie:retirer/24 10t replace
execute in minecraft:overworld unless loaded -537 260 -83 run return run schedule function carriere_agrandie:retirer/24 10t replace
execute in minecraft:overworld unless loaded -537 260 -74 run return run schedule function carriere_agrandie:retirer/24 10t replace
execute in minecraft:overworld run place template carriere_agrandie:origine/m17_m3 -544 247 -83
execute in minecraft:overworld run place template carriere_agrandie:origine/m17_m3 -544 247 -83
schedule function carriere_agrandie:retirer/25 3t replace
