execute in minecraft:overworld run forceload add 96 64 127 95
execute in minecraft:overworld unless loaded 96 300 64 run return run schedule function lumieres:poser/108 10t replace
execute in minecraft:overworld unless loaded 96 300 95 run return run schedule function lumieres:poser/108 10t replace
execute in minecraft:overworld unless loaded 127 300 64 run return run schedule function lumieres:poser/108 10t replace
execute in minecraft:overworld unless loaded 127 300 95 run return run schedule function lumieres:poser/108 10t replace
execute in minecraft:overworld if block 96 107 94 #minecraft:air run setblock 96 107 94 minecraft:light[level=12]
execute in minecraft:overworld if block 96 138 93 #minecraft:air run setblock 96 138 93 minecraft:light[level=12]
execute in minecraft:overworld if block 97 138 95 #minecraft:air run setblock 97 138 95 minecraft:light[level=12]
execute in minecraft:overworld if block 98 107 95 #minecraft:air run setblock 98 107 95 minecraft:light[level=12]
execute in minecraft:overworld if block 98 138 91 #minecraft:air run setblock 98 138 91 minecraft:light[level=12]
execute in minecraft:overworld if block 99 107 93 #minecraft:air run setblock 99 107 93 minecraft:light[level=12]
execute in minecraft:overworld if block 99 138 94 #minecraft:air run setblock 99 138 94 minecraft:light[level=12]
execute in minecraft:overworld if block 100 98 94 #minecraft:air run setblock 100 98 94 minecraft:light[level=12]
execute in minecraft:overworld if block 104 98 94 #minecraft:air run setblock 104 98 94 minecraft:light[level=12]
execute in minecraft:overworld if block 106 98 89 #minecraft:air run setblock 106 98 89 minecraft:light[level=12]
execute in minecraft:overworld if block 106 98 95 #minecraft:air run setblock 106 98 95 minecraft:light[level=12]
execute in minecraft:overworld if block 107 98 92 #minecraft:air run setblock 107 98 92 minecraft:light[level=12]
execute in minecraft:overworld if block 108 98 90 #minecraft:air run setblock 108 98 90 minecraft:light[level=12]
execute in minecraft:overworld if block 108 98 94 #minecraft:air run setblock 108 98 94 minecraft:light[level=12]
execute in minecraft:overworld if block 110 98 95 #minecraft:air run setblock 110 98 95 minecraft:light[level=12]
execute in minecraft:overworld if block 113 98 91 #minecraft:air run setblock 113 98 91 minecraft:light[level=12]
execute in minecraft:overworld if block 114 98 93 #minecraft:air run setblock 114 98 93 minecraft:light[level=12]
execute in minecraft:overworld if block 121 95 93 #minecraft:air run setblock 121 95 93 minecraft:light[level=12]
execute in minecraft:overworld if block 122 95 88 #minecraft:air run setblock 122 95 88 minecraft:light[level=12]
execute in minecraft:overworld if block 122 95 95 #minecraft:air run setblock 122 95 95 minecraft:light[level=12]
execute in minecraft:overworld if block 123 95 90 #minecraft:air run setblock 123 95 90 minecraft:light[level=12]
execute in minecraft:overworld if block 124 95 92 #minecraft:air run setblock 124 95 92 minecraft:light[level=12]
execute in minecraft:overworld if block 125 95 89 #minecraft:air run setblock 125 95 89 minecraft:light[level=12]
execute in minecraft:overworld if block 127 95 95 #minecraft:air run setblock 127 95 95 minecraft:light[level=12]
execute in minecraft:overworld run forceload remove 96 64 127 95
schedule function lumieres:poser/109 2t replace
