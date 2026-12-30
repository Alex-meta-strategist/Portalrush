execute in minecraft:overworld run forceload add -160 -96 -129 -65
execute in minecraft:overworld unless loaded -160 300 -96 run return run schedule function lumieres:poser/10 10t replace
execute in minecraft:overworld unless loaded -160 300 -65 run return run schedule function lumieres:poser/10 10t replace
execute in minecraft:overworld unless loaded -129 300 -96 run return run schedule function lumieres:poser/10 10t replace
execute in minecraft:overworld unless loaded -129 300 -65 run return run schedule function lumieres:poser/10 10t replace
execute in minecraft:overworld if block -147 249 -72 #minecraft:air run setblock -147 249 -72 minecraft:light[level=12]
execute in minecraft:overworld if block -144 248 -70 #minecraft:air run setblock -144 248 -70 minecraft:light[level=12]
execute in minecraft:overworld if block -143 250 -68 #minecraft:air run setblock -143 250 -68 minecraft:light[level=12]
execute in minecraft:overworld if block -141 249 -67 #minecraft:air run setblock -141 249 -67 minecraft:light[level=12]
execute in minecraft:overworld if block -140 250 -66 #minecraft:air run setblock -140 250 -66 minecraft:light[level=12]
execute in minecraft:overworld run forceload remove -160 -96 -129 -65
schedule function lumieres:poser/11 2t replace
