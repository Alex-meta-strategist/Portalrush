execute in minecraft:overworld run forceload add 160 128 191 159
execute in minecraft:overworld unless loaded 160 300 128 run return run schedule function lumieres:poser/124 10t replace
execute in minecraft:overworld unless loaded 160 300 159 run return run schedule function lumieres:poser/124 10t replace
execute in minecraft:overworld unless loaded 191 300 128 run return run schedule function lumieres:poser/124 10t replace
execute in minecraft:overworld unless loaded 191 300 159 run return run schedule function lumieres:poser/124 10t replace
execute in minecraft:overworld if block 163 73 132 #minecraft:air run setblock 163 73 132 minecraft:light[level=12]
execute in minecraft:overworld if block 166 73 129 #minecraft:air run setblock 166 73 129 minecraft:light[level=12]
execute in minecraft:overworld if block 167 86 130 #minecraft:air run setblock 167 86 130 minecraft:light[level=12]
execute in minecraft:overworld if block 169 86 131 #minecraft:air run setblock 169 86 131 minecraft:light[level=12]
execute in minecraft:overworld if block 170 86 129 #minecraft:air run setblock 170 86 129 minecraft:light[level=12]
execute in minecraft:overworld if block 172 73 130 #minecraft:air run setblock 172 73 130 minecraft:light[level=12]
execute in minecraft:overworld if block 183 73 130 #minecraft:air run setblock 183 73 130 minecraft:light[level=12]
execute in minecraft:overworld if block 184 86 130 #minecraft:air run setblock 184 86 130 minecraft:light[level=12]
execute in minecraft:overworld if block 186 73 133 #minecraft:air run setblock 186 73 133 minecraft:light[level=12]
execute in minecraft:overworld if block 186 73 140 #minecraft:air run setblock 186 73 140 minecraft:light[level=12]
execute in minecraft:overworld if block 191 73 138 #minecraft:air run setblock 191 73 138 minecraft:light[level=12]
execute in minecraft:overworld run forceload remove 160 128 191 159
schedule function lumieres:poser/125 2t replace
