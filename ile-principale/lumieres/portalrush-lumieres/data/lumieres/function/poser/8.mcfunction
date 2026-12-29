execute in minecraft:overworld run forceload add -192 0 -161 31
execute in minecraft:overworld unless loaded -192 300 0 run return run schedule function lumieres:poser/8 10t replace
execute in minecraft:overworld unless loaded -192 300 31 run return run schedule function lumieres:poser/8 10t replace
execute in minecraft:overworld unless loaded -161 300 0 run return run schedule function lumieres:poser/8 10t replace
execute in minecraft:overworld unless loaded -161 300 31 run return run schedule function lumieres:poser/8 10t replace
execute in minecraft:overworld run forceload remove -192 0 -161 31
schedule function lumieres:poser/9 2t replace
