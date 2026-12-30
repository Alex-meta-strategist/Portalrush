execute in minecraft:overworld run forceload add -20 128 11 159
execute in minecraft:overworld unless loaded -20 300 128 run return run schedule function ville:installer/14 10t replace
execute in minecraft:overworld unless loaded -20 300 144 run return run schedule function ville:installer/14 10t replace
execute in minecraft:overworld unless loaded -20 300 159 run return run schedule function ville:installer/14 10t replace
execute in minecraft:overworld unless loaded -4 300 128 run return run schedule function ville:installer/14 10t replace
execute in minecraft:overworld unless loaded -4 300 144 run return run schedule function ville:installer/14 10t replace
execute in minecraft:overworld unless loaded -4 300 159 run return run schedule function ville:installer/14 10t replace
execute in minecraft:overworld unless loaded 11 300 128 run return run schedule function ville:installer/14 10t replace
execute in minecraft:overworld unless loaded 11 300 144 run return run schedule function ville:installer/14 10t replace
execute in minecraft:overworld unless loaded 11 300 159 run return run schedule function ville:installer/14 10t replace
execute in minecraft:overworld run place template ville:ville/3_4 -20 297 128
execute in minecraft:overworld run forceload remove -20 128 11 159
schedule function ville:installer/15 3t replace
