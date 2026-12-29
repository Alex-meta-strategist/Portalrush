execute in minecraft:overworld run forceload add 288 0 319 31
execute in minecraft:overworld unless loaded 288 300 0 run return run schedule function lumieres:retirer/128 10t replace
execute in minecraft:overworld unless loaded 288 300 31 run return run schedule function lumieres:retirer/128 10t replace
execute in minecraft:overworld unless loaded 319 300 0 run return run schedule function lumieres:retirer/128 10t replace
execute in minecraft:overworld unless loaded 319 300 31 run return run schedule function lumieres:retirer/128 10t replace
execute in minecraft:overworld if block 304 165 13 minecraft:light[level=12] run setblock 304 165 13 minecraft:air
execute in minecraft:overworld if block 308 165 11 minecraft:light[level=12] run setblock 308 165 11 minecraft:air
execute in minecraft:overworld if block 312 164 10 minecraft:light[level=12] run setblock 312 164 10 minecraft:air
execute in minecraft:overworld run forceload remove 288 0 319 31
schedule function lumieres:retirer/fin 2t replace
