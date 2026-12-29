execute in minecraft:overworld run forceload add -160 81 -148 94
execute in minecraft:overworld unless loaded -160 260 81 run return run schedule function arbres_plateau:installer/14 10t replace
execute in minecraft:overworld unless loaded -160 260 94 run return run schedule function arbres_plateau:installer/14 10t replace
execute in minecraft:overworld unless loaded -148 260 81 run return run schedule function arbres_plateau:installer/14 10t replace
execute in minecraft:overworld unless loaded -148 260 94 run return run schedule function arbres_plateau:installer/14 10t replace
execute in minecraft:overworld run place template arbres_plateau:pose/m5_2 -160 252 81
schedule function arbres_plateau:installer/fin 3t replace
