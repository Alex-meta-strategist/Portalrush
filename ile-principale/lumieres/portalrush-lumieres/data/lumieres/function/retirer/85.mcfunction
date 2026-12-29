execute in minecraft:overworld run forceload add 32 256 63 287
execute in minecraft:overworld unless loaded 32 300 256 run return run schedule function lumieres:retirer/85 10t replace
execute in minecraft:overworld unless loaded 32 300 287 run return run schedule function lumieres:retirer/85 10t replace
execute in minecraft:overworld unless loaded 63 300 256 run return run schedule function lumieres:retirer/85 10t replace
execute in minecraft:overworld unless loaded 63 300 287 run return run schedule function lumieres:retirer/85 10t replace
execute in minecraft:overworld if block 58 124 259 minecraft:light[level=12] run setblock 58 124 259 minecraft:air
execute in minecraft:overworld if block 59 124 261 minecraft:light[level=12] run setblock 59 124 261 minecraft:air
execute in minecraft:overworld if block 60 123 256 minecraft:light[level=12] run setblock 60 123 256 minecraft:air
execute in minecraft:overworld if block 60 124 264 minecraft:light[level=12] run setblock 60 124 264 minecraft:air
execute in minecraft:overworld if block 61 124 260 minecraft:light[level=12] run setblock 61 124 260 minecraft:air
execute in minecraft:overworld if block 62 124 262 minecraft:light[level=12] run setblock 62 124 262 minecraft:air
execute in minecraft:overworld run forceload remove 32 256 63 287
schedule function lumieres:retirer/86 2t replace
