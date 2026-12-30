execute in minecraft:overworld run forceload add 61 256 75 264
execute in minecraft:overworld unless loaded 61 300 256 run return run schedule function ville:retirer/33 10t replace
execute in minecraft:overworld unless loaded 61 300 264 run return run schedule function ville:retirer/33 10t replace
execute in minecraft:overworld unless loaded 75 300 256 run return run schedule function ville:retirer/33 10t replace
execute in minecraft:overworld unless loaded 75 300 264 run return run schedule function ville:retirer/33 10t replace
execute in minecraft:overworld run place template ville:origine/5_8 61 306 256
execute in minecraft:overworld run place template ville:origine/5_8 61 306 256
execute in minecraft:overworld run forceload remove 61 256 75 264
schedule function ville:retirer/34 3t replace
