execute in minecraft:overworld run forceload add -192 -75 -186 -65
execute in minecraft:overworld unless loaded -192 260 -75 run return run schedule function arbres_plateau:installer/2 10t replace
execute in minecraft:overworld unless loaded -192 260 -65 run return run schedule function arbres_plateau:installer/2 10t replace
execute in minecraft:overworld unless loaded -186 260 -75 run return run schedule function arbres_plateau:installer/2 10t replace
execute in minecraft:overworld unless loaded -186 260 -65 run return run schedule function arbres_plateau:installer/2 10t replace
execute in minecraft:overworld run place template arbres_plateau:pose/m6_m3 -192 252 -75
schedule function arbres_plateau:installer/3 3t replace
