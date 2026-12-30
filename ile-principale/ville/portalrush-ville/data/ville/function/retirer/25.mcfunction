execute in minecraft:overworld run forceload add -20 192 11 223
execute in minecraft:overworld unless loaded -20 300 192 run return run schedule function ville:retirer/25 10t replace
execute in minecraft:overworld unless loaded -20 300 208 run return run schedule function ville:retirer/25 10t replace
execute in minecraft:overworld unless loaded -20 300 223 run return run schedule function ville:retirer/25 10t replace
execute in minecraft:overworld unless loaded -4 300 192 run return run schedule function ville:retirer/25 10t replace
execute in minecraft:overworld unless loaded -4 300 208 run return run schedule function ville:retirer/25 10t replace
execute in minecraft:overworld unless loaded -4 300 223 run return run schedule function ville:retirer/25 10t replace
execute in minecraft:overworld unless loaded 11 300 192 run return run schedule function ville:retirer/25 10t replace
execute in minecraft:overworld unless loaded 11 300 208 run return run schedule function ville:retirer/25 10t replace
execute in minecraft:overworld unless loaded 11 300 223 run return run schedule function ville:retirer/25 10t replace
execute in minecraft:overworld run place template ville:origine/3_6 -20 295 192
execute in minecraft:overworld run place template ville:origine/3_6 -20 295 192
execute in minecraft:overworld run forceload remove -20 192 11 223
schedule function ville:retirer/26 3t replace
