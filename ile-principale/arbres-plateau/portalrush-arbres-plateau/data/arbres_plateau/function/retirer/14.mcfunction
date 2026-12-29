execute in minecraft:overworld run forceload add -160 81 -148 94
execute in minecraft:overworld unless loaded -160 260 81 run return run schedule function arbres_plateau:retirer/14 10t replace
execute in minecraft:overworld unless loaded -160 260 94 run return run schedule function arbres_plateau:retirer/14 10t replace
execute in minecraft:overworld unless loaded -148 260 81 run return run schedule function arbres_plateau:retirer/14 10t replace
execute in minecraft:overworld unless loaded -148 260 94 run return run schedule function arbres_plateau:retirer/14 10t replace
execute in minecraft:overworld run place template arbres_plateau:origine/m5_2 -160 252 81
execute in minecraft:overworld run place template arbres_plateau:origine/m5_2 -160 252 81
schedule function arbres_plateau:retirer/fin 3t replace
