execute in minecraft:overworld run forceload add -206 -73 -193 -65
execute in minecraft:overworld unless loaded -206 260 -73 run return run schedule function arbres_plateau:installer/1 10t replace
execute in minecraft:overworld unless loaded -206 260 -65 run return run schedule function arbres_plateau:installer/1 10t replace
execute in minecraft:overworld unless loaded -193 260 -73 run return run schedule function arbres_plateau:installer/1 10t replace
execute in minecraft:overworld unless loaded -193 260 -65 run return run schedule function arbres_plateau:installer/1 10t replace
execute in minecraft:overworld run place template arbres_plateau:pose/m7_m3 -206 252 -73
schedule function arbres_plateau:installer/2 3t replace
