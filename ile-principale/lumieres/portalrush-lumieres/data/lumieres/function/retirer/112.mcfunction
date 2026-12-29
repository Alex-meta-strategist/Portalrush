execute in minecraft:overworld run forceload add 128 -64 159 -33
execute in minecraft:overworld unless loaded 128 300 -64 run return run schedule function lumieres:retirer/112 10t replace
execute in minecraft:overworld unless loaded 128 300 -33 run return run schedule function lumieres:retirer/112 10t replace
execute in minecraft:overworld unless loaded 159 300 -64 run return run schedule function lumieres:retirer/112 10t replace
execute in minecraft:overworld unless loaded 159 300 -33 run return run schedule function lumieres:retirer/112 10t replace
execute in minecraft:overworld if block 136 254 -64 minecraft:light[level=12] run setblock 136 254 -64 minecraft:air
execute in minecraft:overworld if block 139 253 -62 minecraft:light[level=12] run setblock 139 253 -62 minecraft:air
execute in minecraft:overworld if block 155 254 -35 minecraft:light[level=12] run setblock 155 254 -35 minecraft:air
execute in minecraft:overworld run forceload remove 128 -64 159 -33
schedule function lumieres:retirer/113 2t replace
