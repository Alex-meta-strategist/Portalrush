execute in minecraft:overworld run forceload add -96 -192 -65 -161
execute in minecraft:overworld unless loaded -96 300 -192 run return run schedule function lumieres:retirer/25 10t replace
execute in minecraft:overworld unless loaded -96 300 -161 run return run schedule function lumieres:retirer/25 10t replace
execute in minecraft:overworld unless loaded -65 300 -192 run return run schedule function lumieres:retirer/25 10t replace
execute in minecraft:overworld unless loaded -65 300 -161 run return run schedule function lumieres:retirer/25 10t replace
execute in minecraft:overworld if block -65 43 -161 minecraft:light[level=12] run setblock -65 43 -161 minecraft:air
execute in minecraft:overworld run forceload remove -96 -192 -65 -161
schedule function lumieres:retirer/26 2t replace
