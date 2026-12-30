execute in minecraft:overworld run forceload add 96 -192 127 -161
execute in minecraft:overworld unless loaded 96 300 -192 run return run schedule function lumieres:retirer/100 10t replace
execute in minecraft:overworld unless loaded 96 300 -161 run return run schedule function lumieres:retirer/100 10t replace
execute in minecraft:overworld unless loaded 127 300 -192 run return run schedule function lumieres:retirer/100 10t replace
execute in minecraft:overworld unless loaded 127 300 -161 run return run schedule function lumieres:retirer/100 10t replace
execute in minecraft:overworld if block 96 185 -175 minecraft:light[level=12] run setblock 96 185 -175 minecraft:air
execute in minecraft:overworld if block 97 184 -174 minecraft:light[level=12] run setblock 97 184 -174 minecraft:air
execute in minecraft:overworld run forceload remove 96 -192 127 -161
schedule function lumieres:retirer/101 2t replace
