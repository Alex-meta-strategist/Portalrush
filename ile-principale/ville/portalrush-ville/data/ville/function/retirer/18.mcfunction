execute in minecraft:overworld run forceload add 108 128 119 144
execute in minecraft:overworld unless loaded 108 300 128 run return run schedule function ville:retirer/18 10t replace
execute in minecraft:overworld unless loaded 108 300 144 run return run schedule function ville:retirer/18 10t replace
execute in minecraft:overworld unless loaded 119 300 128 run return run schedule function ville:retirer/18 10t replace
execute in minecraft:overworld unless loaded 119 300 144 run return run schedule function ville:retirer/18 10t replace
execute in minecraft:overworld run place template ville:origine/7_4 108 293 128
execute in minecraft:overworld run place template ville:origine/7_4 108 293 128
execute in minecraft:overworld run forceload remove 108 128 119 144
schedule function ville:retirer/19 3t replace
