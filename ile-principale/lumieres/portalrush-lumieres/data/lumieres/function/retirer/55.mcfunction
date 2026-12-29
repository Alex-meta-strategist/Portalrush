execute in minecraft:overworld run forceload add -32 96 -1 127
execute in minecraft:overworld unless loaded -32 300 96 run return run schedule function lumieres:retirer/55 10t replace
execute in minecraft:overworld unless loaded -32 300 127 run return run schedule function lumieres:retirer/55 10t replace
execute in minecraft:overworld unless loaded -1 300 96 run return run schedule function lumieres:retirer/55 10t replace
execute in minecraft:overworld unless loaded -1 300 127 run return run schedule function lumieres:retirer/55 10t replace
execute in minecraft:overworld if block -32 305 116 minecraft:light[level=12] run setblock -32 305 116 minecraft:air
execute in minecraft:overworld if block -32 305 119 minecraft:light[level=12] run setblock -32 305 119 minecraft:air
execute in minecraft:overworld if block -31 305 121 minecraft:light[level=12] run setblock -31 305 121 minecraft:air
execute in minecraft:overworld if block -30 305 115 minecraft:light[level=12] run setblock -30 305 115 minecraft:air
execute in minecraft:overworld if block -30 305 118 minecraft:light[level=12] run setblock -30 305 118 minecraft:air
execute in minecraft:overworld if block -28 210 115 minecraft:light[level=12] run setblock -28 210 115 minecraft:air
execute in minecraft:overworld if block -28 212 121 minecraft:light[level=12] run setblock -28 212 121 minecraft:air
execute in minecraft:overworld if block -28 305 117 minecraft:light[level=12] run setblock -28 305 117 minecraft:air
execute in minecraft:overworld if block -26 305 116 minecraft:light[level=12] run setblock -26 305 116 minecraft:air
execute in minecraft:overworld if block -25 211 118 minecraft:light[level=12] run setblock -25 211 118 minecraft:air
execute in minecraft:overworld if block -25 211 122 minecraft:light[level=12] run setblock -25 211 122 minecraft:air
execute in minecraft:overworld if block -25 212 127 minecraft:light[level=12] run setblock -25 212 127 minecraft:air
execute in minecraft:overworld if block -23 211 123 minecraft:light[level=12] run setblock -23 211 123 minecraft:air
execute in minecraft:overworld if block -22 210 125 minecraft:light[level=12] run setblock -22 210 125 minecraft:air
execute in minecraft:overworld if block -22 211 119 minecraft:light[level=12] run setblock -22 211 119 minecraft:air
execute in minecraft:overworld if block -21 210 123 minecraft:light[level=12] run setblock -21 210 123 minecraft:air
execute in minecraft:overworld if block -20 210 121 minecraft:light[level=12] run setblock -20 210 121 minecraft:air
execute in minecraft:overworld if block -20 210 126 minecraft:light[level=12] run setblock -20 210 126 minecraft:air
execute in minecraft:overworld if block -17 210 127 minecraft:light[level=12] run setblock -17 210 127 minecraft:air
execute in minecraft:overworld if block -16 210 120 minecraft:light[level=12] run setblock -16 210 120 minecraft:air
execute in minecraft:overworld if block -15 210 122 minecraft:light[level=12] run setblock -15 210 122 minecraft:air
execute in minecraft:overworld if block -14 210 124 minecraft:light[level=12] run setblock -14 210 124 minecraft:air
execute in minecraft:overworld if block -13 210 121 minecraft:light[level=12] run setblock -13 210 121 minecraft:air
execute in minecraft:overworld if block -13 211 117 minecraft:light[level=12] run setblock -13 211 117 minecraft:air
execute in minecraft:overworld if block -12 210 125 minecraft:light[level=12] run setblock -12 210 125 minecraft:air
execute in minecraft:overworld if block -11 210 123 minecraft:light[level=12] run setblock -11 210 123 minecraft:air
execute in minecraft:overworld if block -9 212 115 minecraft:light[level=12] run setblock -9 212 115 minecraft:air
execute in minecraft:overworld if block -8 211 124 minecraft:light[level=12] run setblock -8 211 124 minecraft:air
execute in minecraft:overworld if block -7 211 121 minecraft:light[level=12] run setblock -7 211 121 minecraft:air
execute in minecraft:overworld if block -6 212 117 minecraft:light[level=12] run setblock -6 212 117 minecraft:air
execute in minecraft:overworld if block -4 211 123 minecraft:light[level=12] run setblock -4 211 123 minecraft:air
execute in minecraft:overworld if block -3 213 115 minecraft:light[level=12] run setblock -3 213 115 minecraft:air
execute in minecraft:overworld if block -2 212 116 minecraft:light[level=12] run setblock -2 212 116 minecraft:air
execute in minecraft:overworld if block -1 211 125 minecraft:light[level=12] run setblock -1 211 125 minecraft:air
execute in minecraft:overworld run forceload remove -32 96 -1 127
schedule function lumieres:retirer/56 2t replace
