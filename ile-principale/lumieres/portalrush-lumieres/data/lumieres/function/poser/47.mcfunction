execute in minecraft:overworld run forceload add -32 -160 -1 -129
execute in minecraft:overworld unless loaded -32 300 -160 run return run schedule function lumieres:poser/47 10t replace
execute in minecraft:overworld unless loaded -32 300 -129 run return run schedule function lumieres:poser/47 10t replace
execute in minecraft:overworld unless loaded -1 300 -160 run return run schedule function lumieres:poser/47 10t replace
execute in minecraft:overworld unless loaded -1 300 -129 run return run schedule function lumieres:poser/47 10t replace
execute in minecraft:overworld if block -32 59 -158 #minecraft:air run setblock -32 59 -158 minecraft:light[level=12]
execute in minecraft:overworld if block -32 63 -157 #minecraft:air run setblock -32 63 -157 minecraft:light[level=12]
execute in minecraft:overworld if block -30 62 -155 #minecraft:air run setblock -30 62 -155 minecraft:light[level=12]
execute in minecraft:overworld if block -24 88 -132 #minecraft:air run setblock -24 88 -132 minecraft:light[level=12]
execute in minecraft:overworld if block -23 88 -129 #minecraft:air run setblock -23 88 -129 minecraft:light[level=12]
execute in minecraft:overworld if block -22 88 -131 #minecraft:air run setblock -22 88 -131 minecraft:light[level=12]
execute in minecraft:overworld if block -19 87 -131 #minecraft:air run setblock -19 87 -131 minecraft:light[level=12]
execute in minecraft:overworld if block -18 215 -131 #minecraft:air run setblock -18 215 -131 minecraft:light[level=12]
execute in minecraft:overworld if block -14 215 -131 #minecraft:air run setblock -14 215 -131 minecraft:light[level=12]
execute in minecraft:overworld if block -12 215 -130 #minecraft:air run setblock -12 215 -130 minecraft:light[level=12]
execute in minecraft:overworld if block -11 215 -135 #minecraft:air run setblock -11 215 -135 minecraft:light[level=12]
execute in minecraft:overworld if block -11 215 -132 #minecraft:air run setblock -11 215 -132 minecraft:light[level=12]
execute in minecraft:overworld if block -9 215 -134 #minecraft:air run setblock -9 215 -134 minecraft:light[level=12]
execute in minecraft:overworld if block -9 215 -131 #minecraft:air run setblock -9 215 -131 minecraft:light[level=12]
execute in minecraft:overworld if block -7 215 -132 #minecraft:air run setblock -7 215 -132 minecraft:light[level=12]
execute in minecraft:overworld if block -6 214 -138 #minecraft:air run setblock -6 214 -138 minecraft:light[level=12]
execute in minecraft:overworld if block -6 214 -135 #minecraft:air run setblock -6 214 -135 minecraft:light[level=12]
execute in minecraft:overworld if block -3 214 -134 #minecraft:air run setblock -3 214 -134 minecraft:light[level=12]
execute in minecraft:overworld if block -3 215 -129 #minecraft:air run setblock -3 215 -129 minecraft:light[level=12]
execute in minecraft:overworld if block -1 214 -135 #minecraft:air run setblock -1 214 -135 minecraft:light[level=12]
execute in minecraft:overworld if block -1 215 -131 #minecraft:air run setblock -1 215 -131 minecraft:light[level=12]
execute in minecraft:overworld run forceload remove -32 -160 -1 -129
schedule function lumieres:poser/48 2t replace
