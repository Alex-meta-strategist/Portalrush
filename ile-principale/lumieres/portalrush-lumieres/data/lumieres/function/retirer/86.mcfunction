execute in minecraft:overworld run forceload add 64 -192 95 -161
execute in minecraft:overworld unless loaded 64 300 -192 run return run schedule function lumieres:retirer/86 10t replace
execute in minecraft:overworld unless loaded 64 300 -161 run return run schedule function lumieres:retirer/86 10t replace
execute in minecraft:overworld unless loaded 95 300 -192 run return run schedule function lumieres:retirer/86 10t replace
execute in minecraft:overworld unless loaded 95 300 -161 run return run schedule function lumieres:retirer/86 10t replace
execute in minecraft:overworld if block 94 184 -177 minecraft:light[level=12] run setblock 94 184 -177 minecraft:air
execute in minecraft:overworld run forceload remove 64 -192 95 -161
schedule function lumieres:retirer/87 2t replace
