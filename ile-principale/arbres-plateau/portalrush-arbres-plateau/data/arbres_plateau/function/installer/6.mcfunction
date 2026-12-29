execute in minecraft:overworld run forceload add -261 -31 -257 -22
execute in minecraft:overworld unless loaded -261 260 -31 run return run schedule function arbres_plateau:installer/6 10t replace
execute in minecraft:overworld unless loaded -261 260 -22 run return run schedule function arbres_plateau:installer/6 10t replace
execute in minecraft:overworld unless loaded -257 260 -31 run return run schedule function arbres_plateau:installer/6 10t replace
execute in minecraft:overworld unless loaded -257 260 -22 run return run schedule function arbres_plateau:installer/6 10t replace
execute in minecraft:overworld run place template arbres_plateau:pose/m9_m1 -261 254 -31
schedule function arbres_plateau:installer/7 3t replace
