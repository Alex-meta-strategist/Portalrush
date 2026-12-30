execute in minecraft:overworld run forceload add 96 -64 127 -33
execute in minecraft:overworld unless loaded 96 300 -64 run return run schedule function lumieres:retirer/104 10t replace
execute in minecraft:overworld unless loaded 96 300 -33 run return run schedule function lumieres:retirer/104 10t replace
execute in minecraft:overworld unless loaded 127 300 -64 run return run schedule function lumieres:retirer/104 10t replace
execute in minecraft:overworld unless loaded 127 300 -33 run return run schedule function lumieres:retirer/104 10t replace
execute in minecraft:overworld if block 98 210 -40 minecraft:light[level=12] run setblock 98 210 -40 minecraft:air
execute in minecraft:overworld run forceload remove 96 -64 127 -33
schedule function lumieres:retirer/105 2t replace
