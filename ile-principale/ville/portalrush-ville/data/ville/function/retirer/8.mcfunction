execute in minecraft:overworld run forceload add -20 96 11 127
execute in minecraft:overworld unless loaded -20 300 96 run return run schedule function ville:retirer/8 10t replace
execute in minecraft:overworld unless loaded -20 300 112 run return run schedule function ville:retirer/8 10t replace
execute in minecraft:overworld unless loaded -20 300 127 run return run schedule function ville:retirer/8 10t replace
execute in minecraft:overworld unless loaded -4 300 96 run return run schedule function ville:retirer/8 10t replace
execute in minecraft:overworld unless loaded -4 300 112 run return run schedule function ville:retirer/8 10t replace
execute in minecraft:overworld unless loaded -4 300 127 run return run schedule function ville:retirer/8 10t replace
execute in minecraft:overworld unless loaded 11 300 96 run return run schedule function ville:retirer/8 10t replace
execute in minecraft:overworld unless loaded 11 300 112 run return run schedule function ville:retirer/8 10t replace
execute in minecraft:overworld unless loaded 11 300 127 run return run schedule function ville:retirer/8 10t replace
execute in minecraft:overworld run place template ville:origine/3_3 -20 298 96
execute in minecraft:overworld run place template ville:origine/3_3 -20 298 96
execute in minecraft:overworld run forceload remove -20 96 11 127
schedule function ville:retirer/9 3t replace
