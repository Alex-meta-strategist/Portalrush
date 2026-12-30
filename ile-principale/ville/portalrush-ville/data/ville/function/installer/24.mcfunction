execute in minecraft:overworld run forceload add -40 192 -21 210
execute in minecraft:overworld unless loaded -40 300 192 run return run schedule function ville:installer/24 10t replace
execute in minecraft:overworld unless loaded -40 300 208 run return run schedule function ville:installer/24 10t replace
execute in minecraft:overworld unless loaded -40 300 210 run return run schedule function ville:installer/24 10t replace
execute in minecraft:overworld unless loaded -24 300 192 run return run schedule function ville:installer/24 10t replace
execute in minecraft:overworld unless loaded -24 300 208 run return run schedule function ville:installer/24 10t replace
execute in minecraft:overworld unless loaded -24 300 210 run return run schedule function ville:installer/24 10t replace
execute in minecraft:overworld unless loaded -21 300 192 run return run schedule function ville:installer/24 10t replace
execute in minecraft:overworld unless loaded -21 300 208 run return run schedule function ville:installer/24 10t replace
execute in minecraft:overworld unless loaded -21 300 210 run return run schedule function ville:installer/24 10t replace
execute in minecraft:overworld run place template ville:ville/2_6 -40 294 192
execute in minecraft:overworld run forceload remove -40 192 -21 210
schedule function ville:installer/25 3t replace
