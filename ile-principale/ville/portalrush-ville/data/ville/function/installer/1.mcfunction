execute in minecraft:overworld run forceload add 20 51 29 63
execute in minecraft:overworld unless loaded 20 300 51 run return run schedule function ville:installer/1 10t replace
execute in minecraft:overworld unless loaded 20 300 63 run return run schedule function ville:installer/1 10t replace
execute in minecraft:overworld unless loaded 29 300 51 run return run schedule function ville:installer/1 10t replace
execute in minecraft:overworld unless loaded 29 300 63 run return run schedule function ville:installer/1 10t replace
execute in minecraft:overworld unless block 20 340 51 minecraft:air run return run function ville:plafond
execute in minecraft:overworld run place template ville:ville/4_1 20 298 51
execute in minecraft:overworld run forceload remove 20 51 29 63
schedule function ville:installer/2 3t replace
