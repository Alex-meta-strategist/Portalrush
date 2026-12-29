execute in minecraft:overworld run forceload add -96 96 -65 127
execute in minecraft:overworld unless loaded -96 300 96 run return run schedule function lumieres:poser/34 10t replace
execute in minecraft:overworld unless loaded -96 300 127 run return run schedule function lumieres:poser/34 10t replace
execute in minecraft:overworld unless loaded -65 300 96 run return run schedule function lumieres:poser/34 10t replace
execute in minecraft:overworld unless loaded -65 300 127 run return run schedule function lumieres:poser/34 10t replace
execute in minecraft:overworld if block -96 211 105 #minecraft:air run setblock -96 211 105 minecraft:light[level=12]
execute in minecraft:overworld if block -95 211 96 #minecraft:air run setblock -95 211 96 minecraft:light[level=12]
execute in minecraft:overworld if block -95 211 102 #minecraft:air run setblock -95 211 102 minecraft:light[level=12]
execute in minecraft:overworld if block -95 256 102 #minecraft:air run setblock -95 256 102 minecraft:light[level=12]
execute in minecraft:overworld if block -94 211 99 #minecraft:air run setblock -94 211 99 minecraft:light[level=12]
execute in minecraft:overworld if block -94 211 108 #minecraft:air run setblock -94 211 108 minecraft:light[level=12]
execute in minecraft:overworld if block -94 252 103 #minecraft:air run setblock -94 252 103 minecraft:light[level=12]
execute in minecraft:overworld if block -92 211 96 #minecraft:air run setblock -92 211 96 minecraft:light[level=12]
execute in minecraft:overworld if block -92 211 100 #minecraft:air run setblock -92 211 100 minecraft:light[level=12]
execute in minecraft:overworld if block -92 211 104 #minecraft:air run setblock -92 211 104 minecraft:light[level=12]
execute in minecraft:overworld if block -91 140 100 #minecraft:air run setblock -91 140 100 minecraft:light[level=12]
execute in minecraft:overworld if block -90 146 102 #minecraft:air run setblock -90 146 102 minecraft:light[level=12]
execute in minecraft:overworld if block -89 138 96 #minecraft:air run setblock -89 138 96 minecraft:light[level=12]
execute in minecraft:overworld if block -89 146 106 #minecraft:air run setblock -89 146 106 minecraft:light[level=12]
execute in minecraft:overworld if block -89 211 100 #minecraft:air run setblock -89 211 100 minecraft:light[level=12]
execute in minecraft:overworld if block -88 142 96 #minecraft:air run setblock -88 142 96 minecraft:light[level=12]
execute in minecraft:overworld if block -88 146 108 #minecraft:air run setblock -88 146 108 minecraft:light[level=12]
execute in minecraft:overworld if block -88 148 98 #minecraft:air run setblock -88 148 98 minecraft:light[level=12]
execute in minecraft:overworld if block -88 149 105 #minecraft:air run setblock -88 149 105 minecraft:light[level=12]
execute in minecraft:overworld if block -87 146 110 #minecraft:air run setblock -87 146 110 minecraft:light[level=12]
execute in minecraft:overworld if block -87 211 99 #minecraft:air run setblock -87 211 99 minecraft:light[level=12]
execute in minecraft:overworld if block -85 211 100 #minecraft:air run setblock -85 211 100 minecraft:light[level=12]
execute in minecraft:overworld if block -83 211 97 #minecraft:air run setblock -83 211 97 minecraft:light[level=12]
execute in minecraft:overworld if block -68 145 99 #minecraft:air run setblock -68 145 99 minecraft:light[level=12]
execute in minecraft:overworld if block -67 138 97 #minecraft:air run setblock -67 138 97 minecraft:light[level=12]
execute in minecraft:overworld run forceload remove -96 96 -65 127
schedule function lumieres:poser/35 2t replace
