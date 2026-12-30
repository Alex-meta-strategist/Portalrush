execute in minecraft:overworld run forceload add -22 75 -21 79
execute in minecraft:overworld unless loaded -22 300 75 run return run schedule function ville:retirer/2 10t replace
execute in minecraft:overworld unless loaded -22 300 79 run return run schedule function ville:retirer/2 10t replace
execute in minecraft:overworld unless loaded -21 300 75 run return run schedule function ville:retirer/2 10t replace
execute in minecraft:overworld unless loaded -21 300 79 run return run schedule function ville:retirer/2 10t replace
execute in minecraft:overworld run place template ville:origine/2_2 -22 299 75
execute in minecraft:overworld run place template ville:origine/2_2 -22 299 75
execute in minecraft:overworld run forceload remove -22 75 -21 79
schedule function ville:retirer/3 3t replace
