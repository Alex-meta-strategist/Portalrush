execute in minecraft:overworld run forceload add -20 160 11 191
execute in minecraft:overworld unless loaded -20 300 160 run return run schedule function ville:retirer/20 10t replace
execute in minecraft:overworld unless loaded -20 300 176 run return run schedule function ville:retirer/20 10t replace
execute in minecraft:overworld unless loaded -20 300 191 run return run schedule function ville:retirer/20 10t replace
execute in minecraft:overworld unless loaded -4 300 160 run return run schedule function ville:retirer/20 10t replace
execute in minecraft:overworld unless loaded -4 300 176 run return run schedule function ville:retirer/20 10t replace
execute in minecraft:overworld unless loaded -4 300 191 run return run schedule function ville:retirer/20 10t replace
execute in minecraft:overworld unless loaded 11 300 160 run return run schedule function ville:retirer/20 10t replace
execute in minecraft:overworld unless loaded 11 300 176 run return run schedule function ville:retirer/20 10t replace
execute in minecraft:overworld unless loaded 11 300 191 run return run schedule function ville:retirer/20 10t replace
execute in minecraft:overworld run place template ville:origine/3_5 -20 296 160
execute in minecraft:overworld run place template ville:origine/3_5 -20 296 160
execute in minecraft:overworld run forceload remove -20 160 11 191
schedule function ville:retirer/21 3t replace
