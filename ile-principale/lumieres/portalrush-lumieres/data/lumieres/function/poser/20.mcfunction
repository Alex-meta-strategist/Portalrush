execute in minecraft:overworld run forceload add -128 -64 -97 -33
execute in minecraft:overworld unless loaded -128 300 -64 run return run schedule function lumieres:poser/20 10t replace
execute in minecraft:overworld unless loaded -128 300 -33 run return run schedule function lumieres:poser/20 10t replace
execute in minecraft:overworld unless loaded -97 300 -64 run return run schedule function lumieres:poser/20 10t replace
execute in minecraft:overworld unless loaded -97 300 -33 run return run schedule function lumieres:poser/20 10t replace
execute in minecraft:overworld if block -115 210 -61 #minecraft:air run setblock -115 210 -61 minecraft:light[level=12]
execute in minecraft:overworld if block -115 210 -57 #minecraft:air run setblock -115 210 -57 minecraft:light[level=12]
execute in minecraft:overworld if block -114 212 -57 #minecraft:air run setblock -114 212 -57 minecraft:light[level=12]
execute in minecraft:overworld if block -112 212 -61 #minecraft:air run setblock -112 212 -61 minecraft:light[level=12]
execute in minecraft:overworld if block -112 212 -56 #minecraft:air run setblock -112 212 -56 minecraft:light[level=12]
execute in minecraft:overworld if block -111 212 -58 #minecraft:air run setblock -111 212 -58 minecraft:light[level=12]
execute in minecraft:overworld if block -109 210 -49 #minecraft:air run setblock -109 210 -49 minecraft:light[level=12]
execute in minecraft:overworld if block -109 211 -47 #minecraft:air run setblock -109 211 -47 minecraft:light[level=12]
execute in minecraft:overworld if block -109 212 -57 #minecraft:air run setblock -109 212 -57 minecraft:light[level=12]
execute in minecraft:overworld if block -107 212 -55 #minecraft:air run setblock -107 212 -55 minecraft:light[level=12]
execute in minecraft:overworld if block -107 212 -52 #minecraft:air run setblock -107 212 -52 minecraft:light[level=12]
execute in minecraft:overworld if block -106 212 -64 #minecraft:air run setblock -106 212 -64 minecraft:light[level=12]
execute in minecraft:overworld if block -106 212 -57 #minecraft:air run setblock -106 212 -57 minecraft:light[level=12]
execute in minecraft:overworld if block -106 212 -50 #minecraft:air run setblock -106 212 -50 minecraft:light[level=12]
execute in minecraft:overworld if block -104 212 -62 #minecraft:air run setblock -104 212 -62 minecraft:light[level=12]
execute in minecraft:overworld if block -104 212 -58 #minecraft:air run setblock -104 212 -58 minecraft:light[level=12]
execute in minecraft:overworld if block -104 212 -55 #minecraft:air run setblock -104 212 -55 minecraft:light[level=12]
execute in minecraft:overworld if block -103 212 -64 #minecraft:air run setblock -103 212 -64 minecraft:light[level=12]
execute in minecraft:overworld if block -102 212 -56 #minecraft:air run setblock -102 212 -56 minecraft:light[level=12]
execute in minecraft:overworld if block -101 212 -63 #minecraft:air run setblock -101 212 -63 minecraft:light[level=12]
execute in minecraft:overworld if block -101 212 -54 #minecraft:air run setblock -101 212 -54 minecraft:light[level=12]
execute in minecraft:overworld if block -101 219 -34 #minecraft:air run setblock -101 219 -34 minecraft:light[level=12]
execute in minecraft:overworld if block -99 212 -55 #minecraft:air run setblock -99 212 -55 minecraft:light[level=12]
execute in minecraft:overworld if block -98 212 -57 #minecraft:air run setblock -98 212 -57 minecraft:light[level=12]
execute in minecraft:overworld run forceload remove -128 -64 -97 -33
schedule function lumieres:poser/21 2t replace
