execute in minecraft:overworld run forceload add -192 -59 -185 -34
execute in minecraft:overworld unless loaded -192 260 -59 run return run schedule function arbres_plateau:retirer/5 10t replace
execute in minecraft:overworld unless loaded -192 260 -43 run return run schedule function arbres_plateau:retirer/5 10t replace
execute in minecraft:overworld unless loaded -192 260 -34 run return run schedule function arbres_plateau:retirer/5 10t replace
execute in minecraft:overworld unless loaded -185 260 -59 run return run schedule function arbres_plateau:retirer/5 10t replace
execute in minecraft:overworld unless loaded -185 260 -43 run return run schedule function arbres_plateau:retirer/5 10t replace
execute in minecraft:overworld unless loaded -185 260 -34 run return run schedule function arbres_plateau:retirer/5 10t replace
execute in minecraft:overworld run place template arbres_plateau:origine/m6_m2 -192 252 -59
execute in minecraft:overworld run place template arbres_plateau:origine/m6_m2 -192 252 -59
schedule function arbres_plateau:retirer/6 3t replace
