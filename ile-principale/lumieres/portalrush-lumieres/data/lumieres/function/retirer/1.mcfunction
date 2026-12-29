execute in minecraft:overworld run forceload add -320 -160 -289 -129
execute in minecraft:overworld unless loaded -320 300 -160 run return run schedule function lumieres:retirer/1 10t replace
execute in minecraft:overworld unless loaded -320 300 -129 run return run schedule function lumieres:retirer/1 10t replace
execute in minecraft:overworld unless loaded -289 300 -160 run return run schedule function lumieres:retirer/1 10t replace
execute in minecraft:overworld unless loaded -289 300 -129 run return run schedule function lumieres:retirer/1 10t replace
execute in minecraft:overworld if block -307 128 -130 minecraft:light[level=12] run setblock -307 128 -130 minecraft:air
execute in minecraft:overworld if block -304 128 -130 minecraft:light[level=12] run setblock -304 128 -130 minecraft:air
execute in minecraft:overworld if block -298 128 -129 minecraft:light[level=12] run setblock -298 128 -129 minecraft:air
execute in minecraft:overworld if block -289 127 -158 minecraft:light[level=12] run setblock -289 127 -158 minecraft:air
execute in minecraft:overworld run forceload remove -320 -160 -289 -129
schedule function lumieres:retirer/2 2t replace
