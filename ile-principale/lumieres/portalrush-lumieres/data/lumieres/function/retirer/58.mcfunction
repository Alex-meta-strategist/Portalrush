execute in minecraft:overworld run forceload add -32 192 -1 223
execute in minecraft:overworld unless loaded -32 300 192 run return run schedule function lumieres:retirer/58 10t replace
execute in minecraft:overworld unless loaded -32 300 223 run return run schedule function lumieres:retirer/58 10t replace
execute in minecraft:overworld unless loaded -1 300 192 run return run schedule function lumieres:retirer/58 10t replace
execute in minecraft:overworld unless loaded -1 300 223 run return run schedule function lumieres:retirer/58 10t replace
execute in minecraft:overworld if block -31 202 194 minecraft:light[level=12] run setblock -31 202 194 minecraft:air
execute in minecraft:overworld if block -30 202 192 minecraft:light[level=12] run setblock -30 202 192 minecraft:air
execute in minecraft:overworld if block -30 202 196 minecraft:light[level=12] run setblock -30 202 196 minecraft:air
execute in minecraft:overworld if block -29 206 201 minecraft:light[level=12] run setblock -29 206 201 minecraft:air
execute in minecraft:overworld if block -27 203 197 minecraft:light[level=12] run setblock -27 203 197 minecraft:air
execute in minecraft:overworld if block -26 202 194 minecraft:light[level=12] run setblock -26 202 194 minecraft:air
execute in minecraft:overworld if block -24 203 193 minecraft:light[level=12] run setblock -24 203 193 minecraft:air
execute in minecraft:overworld if block -22 203 196 minecraft:light[level=12] run setblock -22 203 196 minecraft:air
execute in minecraft:overworld if block -20 206 199 minecraft:light[level=12] run setblock -20 206 199 minecraft:air
execute in minecraft:overworld if block -20 207 194 minecraft:light[level=12] run setblock -20 207 194 minecraft:air
execute in minecraft:overworld if block -18 209 203 minecraft:light[level=12] run setblock -18 209 203 minecraft:air
execute in minecraft:overworld if block -18 210 199 minecraft:light[level=12] run setblock -18 210 199 minecraft:air
execute in minecraft:overworld if block -15 210 203 minecraft:light[level=12] run setblock -15 210 203 minecraft:air
execute in minecraft:overworld if block -14 211 195 minecraft:light[level=12] run setblock -14 211 195 minecraft:air
execute in minecraft:overworld if block -12 210 200 minecraft:light[level=12] run setblock -12 210 200 minecraft:air
execute in minecraft:overworld if block -12 211 194 minecraft:light[level=12] run setblock -12 211 194 minecraft:air
execute in minecraft:overworld if block -12 211 197 minecraft:light[level=12] run setblock -12 211 197 minecraft:air
execute in minecraft:overworld if block -10 211 195 minecraft:light[level=12] run setblock -10 211 195 minecraft:air
execute in minecraft:overworld if block -5 210 196 minecraft:light[level=12] run setblock -5 210 196 minecraft:air
execute in minecraft:overworld if block -5 211 192 minecraft:light[level=12] run setblock -5 211 192 minecraft:air
execute in minecraft:overworld if block -3 211 193 minecraft:light[level=12] run setblock -3 211 193 minecraft:air
execute in minecraft:overworld if block -2 124 192 minecraft:light[level=12] run setblock -2 124 192 minecraft:air
execute in minecraft:overworld if block -2 211 195 minecraft:light[level=12] run setblock -2 211 195 minecraft:air
execute in minecraft:overworld if block -1 211 192 minecraft:light[level=12] run setblock -1 211 192 minecraft:air
execute in minecraft:overworld run forceload remove -32 192 -1 223
schedule function lumieres:retirer/59 2t replace
