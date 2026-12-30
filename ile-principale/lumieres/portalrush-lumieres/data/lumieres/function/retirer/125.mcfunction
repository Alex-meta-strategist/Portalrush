execute in minecraft:overworld run forceload add 192 64 223 95
execute in minecraft:overworld unless loaded 192 300 64 run return run schedule function lumieres:retirer/125 10t replace
execute in minecraft:overworld unless loaded 192 300 95 run return run schedule function lumieres:retirer/125 10t replace
execute in minecraft:overworld unless loaded 223 300 64 run return run schedule function lumieres:retirer/125 10t replace
execute in minecraft:overworld unless loaded 223 300 95 run return run schedule function lumieres:retirer/125 10t replace
execute in minecraft:overworld if block 196 95 90 minecraft:light[level=12] run setblock 196 95 90 minecraft:air
execute in minecraft:overworld if block 197 95 92 minecraft:light[level=12] run setblock 197 95 92 minecraft:air
execute in minecraft:overworld if block 198 95 89 minecraft:light[level=12] run setblock 198 95 89 minecraft:air
execute in minecraft:overworld if block 199 95 95 minecraft:light[level=12] run setblock 199 95 95 minecraft:air
execute in minecraft:overworld if block 200 95 88 minecraft:light[level=12] run setblock 200 95 88 minecraft:air
execute in minecraft:overworld if block 202 95 89 minecraft:light[level=12] run setblock 202 95 89 minecraft:air
execute in minecraft:overworld if block 202 95 95 minecraft:light[level=12] run setblock 202 95 95 minecraft:air
execute in minecraft:overworld if block 205 95 91 minecraft:light[level=12] run setblock 205 95 91 minecraft:air
execute in minecraft:overworld if block 207 95 95 minecraft:light[level=12] run setblock 207 95 95 minecraft:air
execute in minecraft:overworld if block 209 110 94 minecraft:light[level=12] run setblock 209 110 94 minecraft:air
execute in minecraft:overworld if block 211 110 91 minecraft:light[level=12] run setblock 211 110 91 minecraft:air
execute in minecraft:overworld if block 211 110 95 minecraft:light[level=12] run setblock 211 110 95 minecraft:air
execute in minecraft:overworld if block 212 110 93 minecraft:light[level=12] run setblock 212 110 93 minecraft:air
execute in minecraft:overworld if block 213 110 89 minecraft:light[level=12] run setblock 213 110 89 minecraft:air
execute in minecraft:overworld if block 214 108 95 minecraft:light[level=12] run setblock 214 108 95 minecraft:air
execute in minecraft:overworld run forceload remove 192 64 223 95
schedule function lumieres:retirer/126 2t replace
