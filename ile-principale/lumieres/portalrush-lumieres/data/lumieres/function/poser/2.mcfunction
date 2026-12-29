execute in minecraft:overworld run forceload add -320 -128 -289 -97
execute in minecraft:overworld unless loaded -320 300 -128 run return run schedule function lumieres:poser/2 10t replace
execute in minecraft:overworld unless loaded -320 300 -97 run return run schedule function lumieres:poser/2 10t replace
execute in minecraft:overworld unless loaded -289 300 -128 run return run schedule function lumieres:poser/2 10t replace
execute in minecraft:overworld unless loaded -289 300 -97 run return run schedule function lumieres:poser/2 10t replace
execute in minecraft:overworld if block -310 125 -121 #minecraft:air run setblock -310 125 -121 minecraft:light[level=12]
execute in minecraft:overworld if block -310 127 -124 #minecraft:air run setblock -310 127 -124 minecraft:light[level=12]
execute in minecraft:overworld if block -309 127 -122 #minecraft:air run setblock -309 127 -122 minecraft:light[level=12]
execute in minecraft:overworld if block -309 128 -128 #minecraft:air run setblock -309 128 -128 minecraft:light[level=12]
execute in minecraft:overworld if block -308 125 -118 #minecraft:air run setblock -308 125 -118 minecraft:light[level=12]
execute in minecraft:overworld if block -307 128 -127 #minecraft:air run setblock -307 128 -127 minecraft:light[level=12]
execute in minecraft:overworld if block -307 128 -119 #minecraft:air run setblock -307 128 -119 minecraft:light[level=12]
execute in minecraft:overworld if block -306 127 -117 #minecraft:air run setblock -306 127 -117 minecraft:light[level=12]
execute in minecraft:overworld if block -305 127 -115 #minecraft:air run setblock -305 127 -115 minecraft:light[level=12]
execute in minecraft:overworld if block -305 129 -125 #minecraft:air run setblock -305 129 -125 minecraft:light[level=12]
execute in minecraft:overworld if block -303 130 -114 #minecraft:air run setblock -303 130 -114 minecraft:light[level=12]
execute in minecraft:overworld if block -302 129 -124 #minecraft:air run setblock -302 129 -124 minecraft:light[level=12]
execute in minecraft:overworld if block -302 131 -116 #minecraft:air run setblock -302 131 -116 minecraft:light[level=12]
execute in minecraft:overworld if block -301 129 -122 #minecraft:air run setblock -301 129 -122 minecraft:light[level=12]
execute in minecraft:overworld if block -300 129 -126 #minecraft:air run setblock -300 129 -126 minecraft:light[level=12]
execute in minecraft:overworld if block -300 129 -120 #minecraft:air run setblock -300 129 -120 minecraft:light[level=12]
execute in minecraft:overworld if block -299 128 -127 #minecraft:air run setblock -299 128 -127 minecraft:light[level=12]
execute in minecraft:overworld if block -299 129 -124 #minecraft:air run setblock -299 129 -124 minecraft:light[level=12]
execute in minecraft:overworld if block -299 132 -118 #minecraft:air run setblock -299 132 -118 minecraft:light[level=12]
execute in minecraft:overworld if block -298 133 -117 #minecraft:air run setblock -298 133 -117 minecraft:light[level=12]
execute in minecraft:overworld if block -297 129 -125 #minecraft:air run setblock -297 129 -125 minecraft:light[level=12]
execute in minecraft:overworld if block -297 132 -119 #minecraft:air run setblock -297 132 -119 minecraft:light[level=12]
execute in minecraft:overworld if block -294 129 -123 #minecraft:air run setblock -294 129 -123 minecraft:light[level=12]
execute in minecraft:overworld run forceload remove -320 -128 -289 -97
schedule function lumieres:poser/3 2t replace
