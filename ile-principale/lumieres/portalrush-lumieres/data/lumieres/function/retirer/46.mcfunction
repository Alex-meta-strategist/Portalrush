execute in minecraft:overworld run forceload add -64 192 -33 223
execute in minecraft:overworld unless loaded -64 300 192 run return run schedule function lumieres:retirer/46 10t replace
execute in minecraft:overworld unless loaded -64 300 223 run return run schedule function lumieres:retirer/46 10t replace
execute in minecraft:overworld unless loaded -33 300 192 run return run schedule function lumieres:retirer/46 10t replace
execute in minecraft:overworld unless loaded -33 300 223 run return run schedule function lumieres:retirer/46 10t replace
execute in minecraft:overworld if block -35 203 195 minecraft:light[level=12] run setblock -35 203 195 minecraft:air
execute in minecraft:overworld if block -33 202 192 minecraft:light[level=12] run setblock -33 202 192 minecraft:air
execute in minecraft:overworld run forceload remove -64 192 -33 223
schedule function lumieres:retirer/47 2t replace
