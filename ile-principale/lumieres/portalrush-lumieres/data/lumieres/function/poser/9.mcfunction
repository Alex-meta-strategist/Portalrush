execute in minecraft:overworld run forceload add -192 64 -161 95
execute in minecraft:overworld unless loaded -192 300 64 run return run schedule function lumieres:poser/9 10t replace
execute in minecraft:overworld unless loaded -192 300 95 run return run schedule function lumieres:poser/9 10t replace
execute in minecraft:overworld unless loaded -161 300 64 run return run schedule function lumieres:poser/9 10t replace
execute in minecraft:overworld unless loaded -161 300 95 run return run schedule function lumieres:poser/9 10t replace
execute in minecraft:overworld if block -161 209 86 #minecraft:air run setblock -161 209 86 minecraft:light[level=12]
execute in minecraft:overworld run forceload remove -192 64 -161 95
schedule function lumieres:poser/10 2t replace
