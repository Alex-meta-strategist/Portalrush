execute in minecraft:overworld run forceload add 76 91 84 95
execute in minecraft:overworld unless loaded 76 300 91 run return run schedule function ville:retirer/6 10t replace
execute in minecraft:overworld unless loaded 76 300 95 run return run schedule function ville:retirer/6 10t replace
execute in minecraft:overworld unless loaded 84 300 91 run return run schedule function ville:retirer/6 10t replace
execute in minecraft:overworld unless loaded 84 300 95 run return run schedule function ville:retirer/6 10t replace
execute in minecraft:overworld run place template ville:origine/6_2 76 299 91
execute in minecraft:overworld run place template ville:origine/6_2 76 299 91
execute in minecraft:overworld run forceload remove 76 91 84 95
schedule function ville:retirer/7 3t replace
