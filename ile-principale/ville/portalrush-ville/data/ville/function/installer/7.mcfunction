execute in minecraft:overworld run forceload add -36 107 -21 127
execute in minecraft:overworld unless loaded -36 300 107 run return run schedule function ville:installer/7 10t replace
execute in minecraft:overworld unless loaded -36 300 123 run return run schedule function ville:installer/7 10t replace
execute in minecraft:overworld unless loaded -36 300 127 run return run schedule function ville:installer/7 10t replace
execute in minecraft:overworld unless loaded -21 300 107 run return run schedule function ville:installer/7 10t replace
execute in minecraft:overworld unless loaded -21 300 123 run return run schedule function ville:installer/7 10t replace
execute in minecraft:overworld unless loaded -21 300 127 run return run schedule function ville:installer/7 10t replace
execute in minecraft:overworld run place template ville:ville/2_3 -36 282 107
execute in minecraft:overworld run forceload remove -36 107 -21 127
schedule function ville:installer/8 3t replace
