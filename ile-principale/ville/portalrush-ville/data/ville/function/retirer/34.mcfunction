execute in minecraft:overworld run forceload add 76 256 81 263
execute in minecraft:overworld unless loaded 76 300 256 run return run schedule function ville:retirer/34 10t replace
execute in minecraft:overworld unless loaded 76 300 263 run return run schedule function ville:retirer/34 10t replace
execute in minecraft:overworld unless loaded 81 300 256 run return run schedule function ville:retirer/34 10t replace
execute in minecraft:overworld unless loaded 81 300 263 run return run schedule function ville:retirer/34 10t replace
execute in minecraft:overworld run place template ville:origine/6_8 76 317 256
execute in minecraft:overworld run place template ville:origine/6_8 76 317 256
execute in minecraft:overworld run forceload remove 76 256 81 263
schedule function ville:retirer/fin 3t replace
