execute in minecraft:overworld run forceload add -192 0 -161 31
execute in minecraft:overworld unless loaded -192 300 0 run return run schedule function lumieres:retirer/8 10t replace
execute in minecraft:overworld unless loaded -192 300 31 run return run schedule function lumieres:retirer/8 10t replace
execute in minecraft:overworld unless loaded -161 300 0 run return run schedule function lumieres:retirer/8 10t replace
execute in minecraft:overworld unless loaded -161 300 31 run return run schedule function lumieres:retirer/8 10t replace
execute in minecraft:overworld if block -169 257 1 minecraft:light[level=12] run setblock -169 257 1 minecraft:air
execute in minecraft:overworld if block -168 256 2 minecraft:light[level=12] run setblock -168 256 2 minecraft:air
execute in minecraft:overworld if block -168 256 5 minecraft:light[level=12] run setblock -168 256 5 minecraft:air
execute in minecraft:overworld if block -167 256 7 minecraft:light[level=12] run setblock -167 256 7 minecraft:air
execute in minecraft:overworld if block -166 256 4 minecraft:light[level=12] run setblock -166 256 4 minecraft:air
execute in minecraft:overworld if block -164 257 10 minecraft:light[level=12] run setblock -164 257 10 minecraft:air
execute in minecraft:overworld if block -162 257 14 minecraft:light[level=12] run setblock -162 257 14 minecraft:air
execute in minecraft:overworld if block -161 257 2 minecraft:light[level=12] run setblock -161 257 2 minecraft:air
execute in minecraft:overworld if block -161 257 22 minecraft:light[level=12] run setblock -161 257 22 minecraft:air
execute in minecraft:overworld run forceload remove -192 0 -161 31
schedule function lumieres:retirer/9 2t replace
