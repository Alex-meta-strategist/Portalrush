execute in minecraft:overworld run forceload add -192 -64 -161 -33
execute in minecraft:overworld unless loaded -192 300 -64 run return run schedule function lumieres:poser/6 10t replace
execute in minecraft:overworld unless loaded -192 300 -33 run return run schedule function lumieres:poser/6 10t replace
execute in minecraft:overworld unless loaded -161 300 -64 run return run schedule function lumieres:poser/6 10t replace
execute in minecraft:overworld unless loaded -161 300 -33 run return run schedule function lumieres:poser/6 10t replace
execute in minecraft:overworld if block -177 171 -64 #minecraft:air run setblock -177 171 -64 minecraft:light[level=12]
execute in minecraft:overworld if block -167 257 -34 #minecraft:air run setblock -167 257 -34 minecraft:light[level=12]
execute in minecraft:overworld if block -166 257 -36 #minecraft:air run setblock -166 257 -36 minecraft:light[level=12]
execute in minecraft:overworld if block -165 257 -38 #minecraft:air run setblock -165 257 -38 minecraft:light[level=12]
execute in minecraft:overworld if block -162 257 -49 #minecraft:air run setblock -162 257 -49 minecraft:light[level=12]
execute in minecraft:overworld if block -162 257 -39 #minecraft:air run setblock -162 257 -39 minecraft:light[level=12]
execute in minecraft:overworld if block -161 257 -36 #minecraft:air run setblock -161 257 -36 minecraft:light[level=12]
execute in minecraft:overworld if block -161 257 -33 #minecraft:air run setblock -161 257 -33 minecraft:light[level=12]
execute in minecraft:overworld run forceload remove -192 -64 -161 -33
schedule function lumieres:poser/7 2t replace
