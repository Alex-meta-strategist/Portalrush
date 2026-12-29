execute in minecraft:overworld run forceload add 160 32 191 63
execute in minecraft:overworld unless loaded 160 300 32 run return run schedule function lumieres:retirer/121 10t replace
execute in minecraft:overworld unless loaded 160 300 63 run return run schedule function lumieres:retirer/121 10t replace
execute in minecraft:overworld unless loaded 191 300 32 run return run schedule function lumieres:retirer/121 10t replace
execute in minecraft:overworld unless loaded 191 300 63 run return run schedule function lumieres:retirer/121 10t replace
execute in minecraft:overworld if block 160 133 58 minecraft:light[level=12] run setblock 160 133 58 minecraft:air
execute in minecraft:overworld if block 163 133 55 minecraft:light[level=12] run setblock 163 133 55 minecraft:air
execute in minecraft:overworld if block 164 134 56 minecraft:light[level=12] run setblock 164 134 56 minecraft:air
execute in minecraft:overworld if block 165 135 57 minecraft:light[level=12] run setblock 165 135 57 minecraft:air
execute in minecraft:overworld if block 165 135 60 minecraft:light[level=12] run setblock 165 135 60 minecraft:air
execute in minecraft:overworld if block 166 134 55 minecraft:light[level=12] run setblock 166 134 55 minecraft:air
execute in minecraft:overworld if block 167 135 58 minecraft:light[level=12] run setblock 167 135 58 minecraft:air
execute in minecraft:overworld if block 167 136 63 minecraft:light[level=12] run setblock 167 136 63 minecraft:air
execute in minecraft:overworld if block 168 133 52 minecraft:light[level=12] run setblock 168 133 52 minecraft:air
execute in minecraft:overworld if block 169 135 57 minecraft:light[level=12] run setblock 169 135 57 minecraft:air
execute in minecraft:overworld run forceload remove 160 32 191 63
schedule function lumieres:retirer/122 2t replace
