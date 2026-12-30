execute in minecraft:overworld run forceload add -20 70 11 95
execute in minecraft:overworld unless loaded -20 300 70 run return run schedule function ville:retirer/3 10t replace
execute in minecraft:overworld unless loaded -20 300 86 run return run schedule function ville:retirer/3 10t replace
execute in minecraft:overworld unless loaded -20 300 95 run return run schedule function ville:retirer/3 10t replace
execute in minecraft:overworld unless loaded -4 300 70 run return run schedule function ville:retirer/3 10t replace
execute in minecraft:overworld unless loaded -4 300 86 run return run schedule function ville:retirer/3 10t replace
execute in minecraft:overworld unless loaded -4 300 95 run return run schedule function ville:retirer/3 10t replace
execute in minecraft:overworld unless loaded 11 300 70 run return run schedule function ville:retirer/3 10t replace
execute in minecraft:overworld unless loaded 11 300 86 run return run schedule function ville:retirer/3 10t replace
execute in minecraft:overworld unless loaded 11 300 95 run return run schedule function ville:retirer/3 10t replace
execute in minecraft:overworld run place template ville:origine/3_2 -20 299 70
execute in minecraft:overworld run place template ville:origine/3_2 -20 299 70
execute in minecraft:overworld run forceload remove -20 70 11 95
schedule function ville:retirer/4 3t replace
