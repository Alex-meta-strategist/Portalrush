execute in minecraft:overworld run forceload add 288 0 319 31
execute in minecraft:overworld unless loaded 288 300 0 run return run schedule function lumieres:poser/128 10t replace
execute in minecraft:overworld unless loaded 288 300 31 run return run schedule function lumieres:poser/128 10t replace
execute in minecraft:overworld unless loaded 319 300 0 run return run schedule function lumieres:poser/128 10t replace
execute in minecraft:overworld unless loaded 319 300 31 run return run schedule function lumieres:poser/128 10t replace
execute in minecraft:overworld if block 304 165 13 #minecraft:air run setblock 304 165 13 minecraft:light[level=12]
execute in minecraft:overworld if block 308 165 11 #minecraft:air run setblock 308 165 11 minecraft:light[level=12]
execute in minecraft:overworld if block 312 164 10 #minecraft:air run setblock 312 164 10 minecraft:light[level=12]
execute in minecraft:overworld run forceload remove 288 0 319 31
schedule function lumieres:poser/fin 2t replace
