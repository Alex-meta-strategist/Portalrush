execute in minecraft:overworld run forceload add -30 128 -21 159
execute in minecraft:overworld unless loaded -30 300 128 run return run schedule function ville:retirer/13 10t replace
execute in minecraft:overworld unless loaded -30 300 144 run return run schedule function ville:retirer/13 10t replace
execute in minecraft:overworld unless loaded -30 300 159 run return run schedule function ville:retirer/13 10t replace
execute in minecraft:overworld unless loaded -21 300 128 run return run schedule function ville:retirer/13 10t replace
execute in minecraft:overworld unless loaded -21 300 144 run return run schedule function ville:retirer/13 10t replace
execute in minecraft:overworld unless loaded -21 300 159 run return run schedule function ville:retirer/13 10t replace
execute in minecraft:overworld run place template ville:origine/2_4 -30 289 128
execute in minecraft:overworld run place template ville:origine/2_4 -30 289 128
execute in minecraft:overworld run forceload remove -30 128 -21 159
schedule function ville:retirer/14 3t replace
