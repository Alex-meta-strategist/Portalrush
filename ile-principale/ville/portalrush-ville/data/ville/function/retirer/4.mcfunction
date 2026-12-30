execute in minecraft:overworld run forceload add 12 64 43 95
execute in minecraft:overworld unless loaded 12 300 64 run return run schedule function ville:retirer/4 10t replace
execute in minecraft:overworld unless loaded 12 300 80 run return run schedule function ville:retirer/4 10t replace
execute in minecraft:overworld unless loaded 12 300 95 run return run schedule function ville:retirer/4 10t replace
execute in minecraft:overworld unless loaded 28 300 64 run return run schedule function ville:retirer/4 10t replace
execute in minecraft:overworld unless loaded 28 300 80 run return run schedule function ville:retirer/4 10t replace
execute in minecraft:overworld unless loaded 28 300 95 run return run schedule function ville:retirer/4 10t replace
execute in minecraft:overworld unless loaded 43 300 64 run return run schedule function ville:retirer/4 10t replace
execute in minecraft:overworld unless loaded 43 300 80 run return run schedule function ville:retirer/4 10t replace
execute in minecraft:overworld unless loaded 43 300 95 run return run schedule function ville:retirer/4 10t replace
execute in minecraft:overworld run place template ville:origine/4_2 12 298 64
execute in minecraft:overworld run place template ville:origine/4_2 12 298 64
execute in minecraft:overworld run forceload remove 12 64 43 95
schedule function ville:retirer/5 3t replace
