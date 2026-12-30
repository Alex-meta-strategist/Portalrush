execute in minecraft:overworld run forceload add 32 160 63 191
execute in minecraft:overworld unless loaded 32 300 160 run return run schedule function lumieres:retirer/82 10t replace
execute in minecraft:overworld unless loaded 32 300 191 run return run schedule function lumieres:retirer/82 10t replace
execute in minecraft:overworld unless loaded 63 300 160 run return run schedule function lumieres:retirer/82 10t replace
execute in minecraft:overworld unless loaded 63 300 191 run return run schedule function lumieres:retirer/82 10t replace
execute in minecraft:overworld if block 32 208 188 minecraft:light[level=12] run setblock 32 208 188 minecraft:air
execute in minecraft:overworld run forceload remove 32 160 63 191
schedule function lumieres:retirer/83 2t replace
