execute in minecraft:overworld run forceload add 44 96 75 127
execute in minecraft:overworld unless loaded 44 300 96 run return run schedule function ville:retirer/10 10t replace
execute in minecraft:overworld unless loaded 44 300 112 run return run schedule function ville:retirer/10 10t replace
execute in minecraft:overworld unless loaded 44 300 127 run return run schedule function ville:retirer/10 10t replace
execute in minecraft:overworld unless loaded 60 300 96 run return run schedule function ville:retirer/10 10t replace
execute in minecraft:overworld unless loaded 60 300 112 run return run schedule function ville:retirer/10 10t replace
execute in minecraft:overworld unless loaded 60 300 127 run return run schedule function ville:retirer/10 10t replace
execute in minecraft:overworld unless loaded 75 300 96 run return run schedule function ville:retirer/10 10t replace
execute in minecraft:overworld unless loaded 75 300 112 run return run schedule function ville:retirer/10 10t replace
execute in minecraft:overworld unless loaded 75 300 127 run return run schedule function ville:retirer/10 10t replace
execute in minecraft:overworld run place template ville:origine/5_3 44 298 96
execute in minecraft:overworld run place template ville:origine/5_3 44 298 96
execute in minecraft:overworld run forceload remove 44 96 75 127
schedule function ville:retirer/11 3t replace
