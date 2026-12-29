execute in minecraft:overworld run forceload add -160 128 -129 159
execute in minecraft:overworld unless loaded -160 300 128 run return run schedule function lumieres:retirer/17 10t replace
execute in minecraft:overworld unless loaded -160 300 159 run return run schedule function lumieres:retirer/17 10t replace
execute in minecraft:overworld unless loaded -129 300 128 run return run schedule function lumieres:retirer/17 10t replace
execute in minecraft:overworld unless loaded -129 300 159 run return run schedule function lumieres:retirer/17 10t replace
execute in minecraft:overworld if block -142 211 128 minecraft:light[level=12] run setblock -142 211 128 minecraft:air
execute in minecraft:overworld run forceload remove -160 128 -129 159
schedule function lumieres:retirer/18 2t replace
