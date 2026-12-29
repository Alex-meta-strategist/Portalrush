execute in minecraft:overworld run forceload add 0 224 31 255
execute in minecraft:overworld unless loaded 0 300 224 run return run schedule function lumieres:retirer/71 10t replace
execute in minecraft:overworld unless loaded 0 300 255 run return run schedule function lumieres:retirer/71 10t replace
execute in minecraft:overworld unless loaded 31 300 224 run return run schedule function lumieres:retirer/71 10t replace
execute in minecraft:overworld unless loaded 31 300 255 run return run schedule function lumieres:retirer/71 10t replace
execute in minecraft:overworld if block 27 124 244 minecraft:light[level=12] run setblock 27 124 244 minecraft:air
execute in minecraft:overworld if block 28 124 242 minecraft:light[level=12] run setblock 28 124 242 minecraft:air
execute in minecraft:overworld if block 30 124 244 minecraft:light[level=12] run setblock 30 124 244 minecraft:air
execute in minecraft:overworld if block 31 124 224 minecraft:light[level=12] run setblock 31 124 224 minecraft:air
execute in minecraft:overworld if block 31 124 241 minecraft:light[level=12] run setblock 31 124 241 minecraft:air
execute in minecraft:overworld run forceload remove 0 224 31 255
schedule function lumieres:retirer/72 2t replace
