execute in minecraft:overworld run forceload add 76 224 92 255
execute in minecraft:overworld unless loaded 76 300 224 run return run schedule function ville:retirer/32 10t replace
execute in minecraft:overworld unless loaded 76 300 240 run return run schedule function ville:retirer/32 10t replace
execute in minecraft:overworld unless loaded 76 300 255 run return run schedule function ville:retirer/32 10t replace
execute in minecraft:overworld unless loaded 92 300 224 run return run schedule function ville:retirer/32 10t replace
execute in minecraft:overworld unless loaded 92 300 240 run return run schedule function ville:retirer/32 10t replace
execute in minecraft:overworld unless loaded 92 300 255 run return run schedule function ville:retirer/32 10t replace
execute in minecraft:overworld run place template ville:origine/6_7 76 298 224
execute in minecraft:overworld run place template ville:origine/6_7 76 298 224
execute in minecraft:overworld run forceload remove 76 224 92 255
schedule function ville:retirer/33 3t replace
