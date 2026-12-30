execute in minecraft:overworld run forceload add -4 224 11 251
execute in minecraft:overworld unless loaded -4 300 224 run return run schedule function ville:retirer/29 10t replace
execute in minecraft:overworld unless loaded -4 300 240 run return run schedule function ville:retirer/29 10t replace
execute in minecraft:overworld unless loaded -4 300 251 run return run schedule function ville:retirer/29 10t replace
execute in minecraft:overworld unless loaded 11 300 224 run return run schedule function ville:retirer/29 10t replace
execute in minecraft:overworld unless loaded 11 300 240 run return run schedule function ville:retirer/29 10t replace
execute in minecraft:overworld unless loaded 11 300 251 run return run schedule function ville:retirer/29 10t replace
execute in minecraft:overworld run place template ville:origine/3_7 -4 297 224
execute in minecraft:overworld run place template ville:origine/3_7 -4 297 224
execute in minecraft:overworld run forceload remove -4 224 11 251
schedule function ville:retirer/30 3t replace
