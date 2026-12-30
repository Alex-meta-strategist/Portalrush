execute in minecraft:overworld run forceload add -192 -96 -161 -65
execute in minecraft:overworld unless loaded -192 300 -96 run return run schedule function lumieres:retirer/5 10t replace
execute in minecraft:overworld unless loaded -192 300 -65 run return run schedule function lumieres:retirer/5 10t replace
execute in minecraft:overworld unless loaded -161 300 -96 run return run schedule function lumieres:retirer/5 10t replace
execute in minecraft:overworld unless loaded -161 300 -65 run return run schedule function lumieres:retirer/5 10t replace
execute in minecraft:overworld if block -180 171 -66 minecraft:light[level=12] run setblock -180 171 -66 minecraft:air
execute in minecraft:overworld if block -177 171 -68 minecraft:light[level=12] run setblock -177 171 -68 minecraft:air
execute in minecraft:overworld if block -176 171 -66 minecraft:light[level=12] run setblock -176 171 -66 minecraft:air
execute in minecraft:overworld run forceload remove -192 -96 -161 -65
schedule function lumieres:retirer/6 2t replace
