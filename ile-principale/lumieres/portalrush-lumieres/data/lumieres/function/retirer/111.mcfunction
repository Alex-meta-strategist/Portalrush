execute in minecraft:overworld run forceload add 128 -96 159 -65
execute in minecraft:overworld unless loaded 128 300 -96 run return run schedule function lumieres:retirer/111 10t replace
execute in minecraft:overworld unless loaded 128 300 -65 run return run schedule function lumieres:retirer/111 10t replace
execute in minecraft:overworld unless loaded 159 300 -96 run return run schedule function lumieres:retirer/111 10t replace
execute in minecraft:overworld unless loaded 159 300 -65 run return run schedule function lumieres:retirer/111 10t replace
execute in minecraft:overworld if block 128 255 -71 minecraft:light[level=12] run setblock 128 255 -71 minecraft:air
execute in minecraft:overworld if block 130 255 -69 minecraft:light[level=12] run setblock 130 255 -69 minecraft:air
execute in minecraft:overworld if block 130 256 -73 minecraft:light[level=12] run setblock 130 256 -73 minecraft:air
execute in minecraft:overworld if block 132 254 -66 minecraft:light[level=12] run setblock 132 254 -66 minecraft:air
execute in minecraft:overworld if block 132 256 -71 minecraft:light[level=12] run setblock 132 256 -71 minecraft:air
execute in minecraft:overworld if block 133 256 -68 minecraft:light[level=12] run setblock 133 256 -68 minecraft:air
execute in minecraft:overworld if block 135 256 -67 minecraft:light[level=12] run setblock 135 256 -67 minecraft:air
execute in minecraft:overworld run forceload remove 128 -96 159 -65
schedule function lumieres:retirer/112 2t replace
