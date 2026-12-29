execute in minecraft:overworld run forceload add 192 128 223 159
execute in minecraft:overworld unless loaded 192 300 128 run return run schedule function lumieres:poser/127 10t replace
execute in minecraft:overworld unless loaded 192 300 159 run return run schedule function lumieres:poser/127 10t replace
execute in minecraft:overworld unless loaded 223 300 128 run return run schedule function lumieres:poser/127 10t replace
execute in minecraft:overworld unless loaded 223 300 159 run return run schedule function lumieres:poser/127 10t replace
execute in minecraft:overworld if block 192 73 129 #minecraft:air run setblock 192 73 129 minecraft:light[level=12]
execute in minecraft:overworld if block 193 73 134 #minecraft:air run setblock 193 73 134 minecraft:light[level=12]
execute in minecraft:overworld if block 193 73 144 #minecraft:air run setblock 193 73 144 minecraft:light[level=12]
execute in minecraft:overworld if block 197 86 129 #minecraft:air run setblock 197 86 129 minecraft:light[level=12]
execute in minecraft:overworld if block 198 73 130 #minecraft:air run setblock 198 73 130 minecraft:light[level=12]
execute in minecraft:overworld if block 198 73 136 #minecraft:air run setblock 198 73 136 minecraft:light[level=12]
execute in minecraft:overworld if block 199 73 141 #minecraft:air run setblock 199 73 141 minecraft:light[level=12]
execute in minecraft:overworld if block 200 86 131 #minecraft:air run setblock 200 86 131 minecraft:light[level=12]
execute in minecraft:overworld if block 202 86 129 #minecraft:air run setblock 202 86 129 minecraft:light[level=12]
execute in minecraft:overworld if block 203 73 138 #minecraft:air run setblock 203 73 138 minecraft:light[level=12]
execute in minecraft:overworld if block 205 73 134 #minecraft:air run setblock 205 73 134 minecraft:light[level=12]
execute in minecraft:overworld if block 206 73 142 #minecraft:air run setblock 206 73 142 minecraft:light[level=12]
execute in minecraft:overworld if block 209 73 137 #minecraft:air run setblock 209 73 137 minecraft:light[level=12]
execute in minecraft:overworld if block 210 73 129 #minecraft:air run setblock 210 73 129 minecraft:light[level=12]
execute in minecraft:overworld if block 211 73 141 #minecraft:air run setblock 211 73 141 minecraft:light[level=12]
execute in minecraft:overworld if block 211 86 129 #minecraft:air run setblock 211 86 129 minecraft:light[level=12]
execute in minecraft:overworld if block 213 73 133 #minecraft:air run setblock 213 73 133 minecraft:light[level=12]
execute in minecraft:overworld if block 215 86 131 #minecraft:air run setblock 215 86 131 minecraft:light[level=12]
execute in minecraft:overworld if block 217 86 130 #minecraft:air run setblock 217 86 130 minecraft:light[level=12]
execute in minecraft:overworld run forceload remove 192 128 223 159
schedule function lumieres:poser/128 2t replace
