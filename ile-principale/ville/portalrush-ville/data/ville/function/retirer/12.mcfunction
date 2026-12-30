execute in minecraft:overworld run forceload add 108 125 114 127
execute in minecraft:overworld unless loaded 108 300 125 run return run schedule function ville:retirer/12 10t replace
execute in minecraft:overworld unless loaded 108 300 127 run return run schedule function ville:retirer/12 10t replace
execute in minecraft:overworld unless loaded 114 300 125 run return run schedule function ville:retirer/12 10t replace
execute in minecraft:overworld unless loaded 114 300 127 run return run schedule function ville:retirer/12 10t replace
execute in minecraft:overworld run place template ville:origine/7_3 108 303 125
execute in minecraft:overworld run place template ville:origine/7_3 108 303 125
execute in minecraft:overworld run forceload remove 108 125 114 127
schedule function ville:retirer/13 3t replace
