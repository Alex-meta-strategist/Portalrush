execute in minecraft:overworld run forceload add -160 -96 -129 -65
execute in minecraft:overworld unless loaded -160 300 -96 run return run schedule function lumieres:retirer/10 10t replace
execute in minecraft:overworld unless loaded -160 300 -65 run return run schedule function lumieres:retirer/10 10t replace
execute in minecraft:overworld unless loaded -129 300 -96 run return run schedule function lumieres:retirer/10 10t replace
execute in minecraft:overworld unless loaded -129 300 -65 run return run schedule function lumieres:retirer/10 10t replace
execute in minecraft:overworld if block -147 249 -72 minecraft:light[level=12] run setblock -147 249 -72 minecraft:air
execute in minecraft:overworld if block -144 248 -70 minecraft:light[level=12] run setblock -144 248 -70 minecraft:air
execute in minecraft:overworld if block -143 250 -68 minecraft:light[level=12] run setblock -143 250 -68 minecraft:air
execute in minecraft:overworld if block -141 249 -67 minecraft:light[level=12] run setblock -141 249 -67 minecraft:air
execute in minecraft:overworld if block -140 250 -66 minecraft:light[level=12] run setblock -140 250 -66 minecraft:air
execute in minecraft:overworld run forceload remove -160 -96 -129 -65
schedule function lumieres:retirer/11 2t replace
