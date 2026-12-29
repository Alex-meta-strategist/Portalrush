execute in minecraft:overworld run forceload add -128 -128 -97 -97
execute in minecraft:overworld unless loaded -128 300 -128 run return run schedule function lumieres:poser/18 10t replace
execute in minecraft:overworld unless loaded -128 300 -97 run return run schedule function lumieres:poser/18 10t replace
execute in minecraft:overworld unless loaded -97 300 -128 run return run schedule function lumieres:poser/18 10t replace
execute in minecraft:overworld unless loaded -97 300 -97 run return run schedule function lumieres:poser/18 10t replace
execute in minecraft:overworld if block -106 183 -121 #minecraft:air run setblock -106 183 -121 minecraft:light[level=12]
execute in minecraft:overworld if block -106 211 -118 #minecraft:air run setblock -106 211 -118 minecraft:light[level=12]
execute in minecraft:overworld if block -104 184 -120 #minecraft:air run setblock -104 184 -120 minecraft:light[level=12]
execute in minecraft:overworld if block -104 186 -121 #minecraft:air run setblock -104 186 -121 minecraft:light[level=12]
execute in minecraft:overworld if block -104 211 -117 #minecraft:air run setblock -104 211 -117 minecraft:light[level=12]
execute in minecraft:overworld if block -102 184 -119 #minecraft:air run setblock -102 184 -119 minecraft:light[level=12]
execute in minecraft:overworld if block -102 212 -116 #minecraft:air run setblock -102 212 -116 minecraft:light[level=12]
execute in minecraft:overworld if block -101 212 -114 #minecraft:air run setblock -101 212 -114 minecraft:light[level=12]
execute in minecraft:overworld if block -98 213 -120 #minecraft:air run setblock -98 213 -120 minecraft:light[level=12]
execute in minecraft:overworld if block -98 213 -116 #minecraft:air run setblock -98 213 -116 minecraft:light[level=12]
execute in minecraft:overworld run forceload remove -128 -128 -97 -97
schedule function lumieres:poser/19 2t replace
