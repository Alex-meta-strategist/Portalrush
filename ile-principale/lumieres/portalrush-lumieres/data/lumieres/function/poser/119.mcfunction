execute in minecraft:overworld run forceload add 160 -32 191 -1
execute in minecraft:overworld unless loaded 160 300 -32 run return run schedule function lumieres:poser/119 10t replace
execute in minecraft:overworld unless loaded 160 300 -1 run return run schedule function lumieres:poser/119 10t replace
execute in minecraft:overworld unless loaded 191 300 -32 run return run schedule function lumieres:poser/119 10t replace
execute in minecraft:overworld unless loaded 191 300 -1 run return run schedule function lumieres:poser/119 10t replace
execute in minecraft:overworld if block 160 97 -21 #minecraft:air run setblock 160 97 -21 minecraft:light[level=12]
execute in minecraft:overworld if block 161 95 -23 #minecraft:air run setblock 161 95 -23 minecraft:light[level=12]
execute in minecraft:overworld if block 161 95 -19 #minecraft:air run setblock 161 95 -19 minecraft:light[level=12]
execute in minecraft:overworld if block 161 256 -3 #minecraft:air run setblock 161 256 -3 minecraft:light[level=12]
execute in minecraft:overworld if block 161 257 -5 #minecraft:air run setblock 161 257 -5 minecraft:light[level=12]
execute in minecraft:overworld if block 162 95 -21 #minecraft:air run setblock 162 95 -21 minecraft:light[level=12]
execute in minecraft:overworld run forceload remove 160 -32 191 -1
schedule function lumieres:poser/120 2t replace
