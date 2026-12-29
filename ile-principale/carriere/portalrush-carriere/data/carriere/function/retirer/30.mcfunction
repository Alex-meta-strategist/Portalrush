execute in minecraft:overworld run forceload add -460 -64 -449 -52
execute in minecraft:overworld unless loaded -460 260 -64 run return run schedule function carriere:retirer/30 10t replace
execute in minecraft:overworld unless loaded -460 260 -52 run return run schedule function carriere:retirer/30 10t replace
execute in minecraft:overworld unless loaded -449 260 -64 run return run schedule function carriere:retirer/30 10t replace
execute in minecraft:overworld unless loaded -449 260 -52 run return run schedule function carriere:retirer/30 10t replace
execute in minecraft:overworld run place template carriere:origine/m15_m2 -460 211 -64
execute in minecraft:overworld run place template carriere:origine/m15_m2 -460 211 -64
schedule function carriere:retirer/31 3t replace
