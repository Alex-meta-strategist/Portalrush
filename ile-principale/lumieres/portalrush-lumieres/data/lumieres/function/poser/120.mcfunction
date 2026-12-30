execute in minecraft:overworld run forceload add 160 0 191 31
execute in minecraft:overworld unless loaded 160 300 0 run return run schedule function lumieres:poser/120 10t replace
execute in minecraft:overworld unless loaded 160 300 31 run return run schedule function lumieres:poser/120 10t replace
execute in minecraft:overworld unless loaded 191 300 0 run return run schedule function lumieres:poser/120 10t replace
execute in minecraft:overworld unless loaded 191 300 31 run return run schedule function lumieres:poser/120 10t replace
execute in minecraft:overworld if block 160 133 16 #minecraft:air run setblock 160 133 16 minecraft:light[level=12]
execute in minecraft:overworld if block 160 256 2 #minecraft:air run setblock 160 256 2 minecraft:light[level=12]
execute in minecraft:overworld if block 161 254 13 #minecraft:air run setblock 161 254 13 minecraft:light[level=12]
execute in minecraft:overworld if block 161 256 6 #minecraft:air run setblock 161 256 6 minecraft:light[level=12]
execute in minecraft:overworld if block 162 256 3 #minecraft:air run setblock 162 256 3 minecraft:light[level=12]
execute in minecraft:overworld if block 163 251 13 #minecraft:air run setblock 163 251 13 minecraft:light[level=12]
execute in minecraft:overworld if block 163 254 12 #minecraft:air run setblock 163 254 12 minecraft:light[level=12]
execute in minecraft:overworld if block 163 256 1 #minecraft:air run setblock 163 256 1 minecraft:light[level=12]
execute in minecraft:overworld if block 164 256 4 #minecraft:air run setblock 164 256 4 minecraft:light[level=12]
execute in minecraft:overworld if block 165 254 11 #minecraft:air run setblock 165 254 11 minecraft:light[level=12]
execute in minecraft:overworld if block 166 256 3 #minecraft:air run setblock 166 256 3 minecraft:light[level=12]
execute in minecraft:overworld if block 167 255 9 #minecraft:air run setblock 167 255 9 minecraft:light[level=12]
execute in minecraft:overworld if block 168 256 2 #minecraft:air run setblock 168 256 2 minecraft:light[level=12]
execute in minecraft:overworld if block 168 256 5 #minecraft:air run setblock 168 256 5 minecraft:light[level=12]
execute in minecraft:overworld if block 170 256 4 #minecraft:air run setblock 170 256 4 minecraft:light[level=12]
execute in minecraft:overworld run forceload remove 160 0 191 31
schedule function lumieres:poser/121 2t replace
