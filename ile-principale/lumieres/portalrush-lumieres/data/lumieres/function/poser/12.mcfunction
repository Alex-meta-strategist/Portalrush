execute in minecraft:overworld run forceload add -160 -32 -129 -1
execute in minecraft:overworld unless loaded -160 300 -32 run return run schedule function lumieres:poser/12 10t replace
execute in minecraft:overworld unless loaded -160 300 -1 run return run schedule function lumieres:poser/12 10t replace
execute in minecraft:overworld unless loaded -129 300 -32 run return run schedule function lumieres:poser/12 10t replace
execute in minecraft:overworld unless loaded -129 300 -1 run return run schedule function lumieres:poser/12 10t replace
execute in minecraft:overworld if block -160 257 -30 #minecraft:air run setblock -160 257 -30 minecraft:light[level=12]
execute in minecraft:overworld if block -159 257 -10 #minecraft:air run setblock -159 257 -10 minecraft:light[level=12]
execute in minecraft:overworld if block -157 257 -27 #minecraft:air run setblock -157 257 -27 minecraft:light[level=12]
execute in minecraft:overworld if block -157 257 -15 #minecraft:air run setblock -157 257 -15 minecraft:light[level=12]
execute in minecraft:overworld if block -157 257 -12 #minecraft:air run setblock -157 257 -12 minecraft:light[level=12]
execute in minecraft:overworld if block -156 257 -25 #minecraft:air run setblock -156 257 -25 minecraft:light[level=12]
execute in minecraft:overworld if block -156 257 -10 #minecraft:air run setblock -156 257 -10 minecraft:light[level=12]
execute in minecraft:overworld if block -155 257 -31 #minecraft:air run setblock -155 257 -31 minecraft:light[level=12]
execute in minecraft:overworld if block -153 257 -30 #minecraft:air run setblock -153 257 -30 minecraft:light[level=12]
execute in minecraft:overworld if block -153 257 -22 #minecraft:air run setblock -153 257 -22 minecraft:light[level=12]
execute in minecraft:overworld if block -152 257 -18 #minecraft:air run setblock -152 257 -18 minecraft:light[level=12]
execute in minecraft:overworld if block -151 257 -21 #minecraft:air run setblock -151 257 -21 minecraft:light[level=12]
execute in minecraft:overworld if block -150 257 -29 #minecraft:air run setblock -150 257 -29 minecraft:light[level=12]
execute in minecraft:overworld if block -150 257 -19 #minecraft:air run setblock -150 257 -19 minecraft:light[level=12]
execute in minecraft:overworld if block -149 254 -10 #minecraft:air run setblock -149 254 -10 minecraft:light[level=12]
execute in minecraft:overworld if block -149 257 -13 #minecraft:air run setblock -149 257 -13 minecraft:light[level=12]
execute in minecraft:overworld if block -149 258 -21 #minecraft:air run setblock -149 258 -21 minecraft:light[level=12]
execute in minecraft:overworld if block -148 257 -31 #minecraft:air run setblock -148 257 -31 minecraft:light[level=12]
execute in minecraft:overworld if block -148 257 -27 #minecraft:air run setblock -148 257 -27 minecraft:light[level=12]
execute in minecraft:overworld if block -147 254 -14 #minecraft:air run setblock -147 254 -14 minecraft:light[level=12]
execute in minecraft:overworld if block -147 257 -29 #minecraft:air run setblock -147 257 -29 minecraft:light[level=12]
execute in minecraft:overworld if block -147 258 -22 #minecraft:air run setblock -147 258 -22 minecraft:light[level=12]
execute in minecraft:overworld if block -144 256 -28 #minecraft:air run setblock -144 256 -28 minecraft:light[level=12]
execute in minecraft:overworld if block -143 255 -24 #minecraft:air run setblock -143 255 -24 minecraft:light[level=12]
execute in minecraft:overworld if block -140 255 -31 #minecraft:air run setblock -140 255 -31 minecraft:light[level=12]
execute in minecraft:overworld run forceload remove -160 -32 -129 -1
schedule function lumieres:poser/13 2t replace
