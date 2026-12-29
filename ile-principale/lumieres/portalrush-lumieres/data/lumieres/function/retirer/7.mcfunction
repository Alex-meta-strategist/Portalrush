execute in minecraft:overworld run forceload add -192 -32 -161 -1
execute in minecraft:overworld unless loaded -192 300 -32 run return run schedule function lumieres:retirer/7 10t replace
execute in minecraft:overworld unless loaded -192 300 -1 run return run schedule function lumieres:retirer/7 10t replace
execute in minecraft:overworld unless loaded -161 300 -32 run return run schedule function lumieres:retirer/7 10t replace
execute in minecraft:overworld unless loaded -161 300 -1 run return run schedule function lumieres:retirer/7 10t replace
execute in minecraft:overworld if block -170 257 -14 minecraft:light[level=12] run setblock -170 257 -14 minecraft:air
execute in minecraft:overworld if block -170 257 -1 minecraft:light[level=12] run setblock -170 257 -1 minecraft:air
execute in minecraft:overworld if block -167 257 -31 minecraft:light[level=12] run setblock -167 257 -31 minecraft:air
execute in minecraft:overworld if block -167 257 -8 minecraft:light[level=12] run setblock -167 257 -8 minecraft:air
execute in minecraft:overworld if block -166 257 -19 minecraft:light[level=12] run setblock -166 257 -19 minecraft:air
execute in minecraft:overworld if block -166 257 -15 minecraft:light[level=12] run setblock -166 257 -15 minecraft:air
execute in minecraft:overworld if block -166 257 -10 minecraft:light[level=12] run setblock -166 257 -10 minecraft:air
execute in minecraft:overworld if block -165 257 -25 minecraft:light[level=12] run setblock -165 257 -25 minecraft:air
execute in minecraft:overworld if block -165 257 -21 minecraft:light[level=12] run setblock -165 257 -21 minecraft:air
execute in minecraft:overworld if block -165 257 -17 minecraft:light[level=12] run setblock -165 257 -17 minecraft:air
execute in minecraft:overworld if block -165 257 -13 minecraft:light[level=12] run setblock -165 257 -13 minecraft:air
execute in minecraft:overworld if block -164 257 -23 minecraft:light[level=12] run setblock -164 257 -23 minecraft:air
execute in minecraft:overworld if block -164 257 -11 minecraft:light[level=12] run setblock -164 257 -11 minecraft:air
execute in minecraft:overworld if block -163 257 -30 minecraft:light[level=12] run setblock -163 257 -30 minecraft:air
execute in minecraft:overworld if block -163 257 -18 minecraft:light[level=12] run setblock -163 257 -18 minecraft:air
execute in minecraft:overworld if block -163 257 -9 minecraft:light[level=12] run setblock -163 257 -9 minecraft:air
execute in minecraft:overworld if block -163 258 -28 minecraft:light[level=12] run setblock -163 258 -28 minecraft:air
execute in minecraft:overworld if block -162 257 -3 minecraft:light[level=12] run setblock -162 257 -3 minecraft:air
execute in minecraft:overworld if block -162 258 -26 minecraft:light[level=12] run setblock -162 258 -26 minecraft:air
execute in minecraft:overworld if block -161 257 -11 minecraft:light[level=12] run setblock -161 257 -11 minecraft:air
execute in minecraft:overworld if block -161 257 -6 minecraft:light[level=12] run setblock -161 257 -6 minecraft:air
execute in minecraft:overworld if block -161 257 -1 minecraft:light[level=12] run setblock -161 257 -1 minecraft:air
execute in minecraft:overworld run forceload remove -192 -32 -161 -1
schedule function lumieres:retirer/8 2t replace
