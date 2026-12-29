execute in minecraft:overworld run forceload add -192 -29 -179 -1
execute in minecraft:overworld unless loaded -192 260 -29 run return run schedule function arbres_plateau:retirer/9 10t replace
execute in minecraft:overworld unless loaded -192 260 -13 run return run schedule function arbres_plateau:retirer/9 10t replace
execute in minecraft:overworld unless loaded -192 260 -1 run return run schedule function arbres_plateau:retirer/9 10t replace
execute in minecraft:overworld unless loaded -179 260 -29 run return run schedule function arbres_plateau:retirer/9 10t replace
execute in minecraft:overworld unless loaded -179 260 -13 run return run schedule function arbres_plateau:retirer/9 10t replace
execute in minecraft:overworld unless loaded -179 260 -1 run return run schedule function arbres_plateau:retirer/9 10t replace
execute in minecraft:overworld run place template arbres_plateau:origine/m6_m1 -192 252 -29
execute in minecraft:overworld run place template arbres_plateau:origine/m6_m1 -192 252 -29
schedule function arbres_plateau:retirer/10 3t replace
