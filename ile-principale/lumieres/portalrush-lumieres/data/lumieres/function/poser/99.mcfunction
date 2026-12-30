execute in minecraft:overworld run forceload add 64 256 95 287
execute in minecraft:overworld unless loaded 64 300 256 run return run schedule function lumieres:poser/99 10t replace
execute in minecraft:overworld unless loaded 64 300 287 run return run schedule function lumieres:poser/99 10t replace
execute in minecraft:overworld unless loaded 95 300 256 run return run schedule function lumieres:poser/99 10t replace
execute in minecraft:overworld unless loaded 95 300 287 run return run schedule function lumieres:poser/99 10t replace
execute in minecraft:overworld if block 64 123 260 #minecraft:air run setblock 64 123 260 minecraft:light[level=12]
execute in minecraft:overworld if block 64 124 264 #minecraft:air run setblock 64 124 264 minecraft:light[level=12]
execute in minecraft:overworld if block 69 200 257 #minecraft:air run setblock 69 200 257 minecraft:light[level=12]
execute in minecraft:overworld if block 72 200 257 #minecraft:air run setblock 72 200 257 minecraft:light[level=12]
execute in minecraft:overworld run forceload remove 64 256 95 287
schedule function lumieres:poser/100 2t replace
