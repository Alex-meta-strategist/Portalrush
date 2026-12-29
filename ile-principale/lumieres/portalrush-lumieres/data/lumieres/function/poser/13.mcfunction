execute in minecraft:overworld run forceload add -160 0 -129 31
execute in minecraft:overworld unless loaded -160 300 0 run return run schedule function lumieres:poser/13 10t replace
execute in minecraft:overworld unless loaded -160 300 31 run return run schedule function lumieres:poser/13 10t replace
execute in minecraft:overworld unless loaded -129 300 0 run return run schedule function lumieres:poser/13 10t replace
execute in minecraft:overworld unless loaded -129 300 31 run return run schedule function lumieres:poser/13 10t replace
execute in minecraft:overworld if block -135 113 0 #minecraft:air run setblock -135 113 0 minecraft:light[level=12]
execute in minecraft:overworld if block -134 106 0 #minecraft:air run setblock -134 106 0 minecraft:light[level=12]
execute in minecraft:overworld if block -133 111 4 #minecraft:air run setblock -133 111 4 minecraft:light[level=12]
execute in minecraft:overworld if block -132 112 7 #minecraft:air run setblock -132 112 7 minecraft:light[level=12]
execute in minecraft:overworld if block -131 103 26 #minecraft:air run setblock -131 103 26 minecraft:light[level=12]
execute in minecraft:overworld if block -131 105 3 #minecraft:air run setblock -131 105 3 minecraft:light[level=12]
execute in minecraft:overworld if block -131 112 9 #minecraft:air run setblock -131 112 9 minecraft:light[level=12]
execute in minecraft:overworld if block -130 97 30 #minecraft:air run setblock -130 97 30 minecraft:light[level=12]
execute in minecraft:overworld if block -130 100 0 #minecraft:air run setblock -130 100 0 minecraft:light[level=12]
execute in minecraft:overworld if block -130 100 28 #minecraft:air run setblock -130 100 28 minecraft:light[level=12]
execute in minecraft:overworld if block -130 103 2 #minecraft:air run setblock -130 103 2 minecraft:light[level=12]
execute in minecraft:overworld if block -129 94 31 #minecraft:air run setblock -129 94 31 minecraft:light[level=12]
execute in minecraft:overworld if block -129 102 24 #minecraft:air run setblock -129 102 24 minecraft:light[level=12]
execute in minecraft:overworld if block -129 103 11 #minecraft:air run setblock -129 103 11 minecraft:light[level=12]
execute in minecraft:overworld if block -129 106 16 #minecraft:air run setblock -129 106 16 minecraft:light[level=12]
execute in minecraft:overworld run forceload remove -160 0 -129 31
schedule function lumieres:poser/14 2t replace
