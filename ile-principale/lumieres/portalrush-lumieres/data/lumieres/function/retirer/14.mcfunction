execute in minecraft:overworld run forceload add -160 32 -129 63
execute in minecraft:overworld unless loaded -160 300 32 run return run schedule function lumieres:retirer/14 10t replace
execute in minecraft:overworld unless loaded -160 300 63 run return run schedule function lumieres:retirer/14 10t replace
execute in minecraft:overworld unless loaded -129 300 32 run return run schedule function lumieres:retirer/14 10t replace
execute in minecraft:overworld unless loaded -129 300 63 run return run schedule function lumieres:retirer/14 10t replace
execute in minecraft:overworld if block -157 257 49 minecraft:light[level=12] run setblock -157 257 49 minecraft:air
execute in minecraft:overworld if block -157 258 36 minecraft:light[level=12] run setblock -157 258 36 minecraft:air
execute in minecraft:overworld if block -157 258 45 minecraft:light[level=12] run setblock -157 258 45 minecraft:air
execute in minecraft:overworld if block -155 257 50 minecraft:light[level=12] run setblock -155 257 50 minecraft:air
execute in minecraft:overworld if block -155 257 55 minecraft:light[level=12] run setblock -155 257 55 minecraft:air
execute in minecraft:overworld if block -154 257 33 minecraft:light[level=12] run setblock -154 257 33 minecraft:air
execute in minecraft:overworld if block -154 257 37 minecraft:light[level=12] run setblock -154 257 37 minecraft:air
execute in minecraft:overworld if block -154 257 41 minecraft:light[level=12] run setblock -154 257 41 minecraft:air
execute in minecraft:overworld if block -154 257 44 minecraft:light[level=12] run setblock -154 257 44 minecraft:air
execute in minecraft:overworld if block -154 257 52 minecraft:light[level=12] run setblock -154 257 52 minecraft:air
execute in minecraft:overworld if block -153 257 35 minecraft:light[level=12] run setblock -153 257 35 minecraft:air
execute in minecraft:overworld if block -153 257 39 minecraft:light[level=12] run setblock -153 257 39 minecraft:air
execute in minecraft:overworld if block -153 257 46 minecraft:light[level=12] run setblock -153 257 46 minecraft:air
execute in minecraft:overworld if block -153 257 49 minecraft:light[level=12] run setblock -153 257 49 minecraft:air
execute in minecraft:overworld if block -153 257 54 minecraft:light[level=12] run setblock -153 257 54 minecraft:air
execute in minecraft:overworld if block -152 95 63 minecraft:light[level=12] run setblock -152 95 63 minecraft:air
execute in minecraft:overworld if block -152 257 51 minecraft:light[level=12] run setblock -152 257 51 minecraft:air
execute in minecraft:overworld if block -151 257 37 minecraft:light[level=12] run setblock -151 257 37 minecraft:air
execute in minecraft:overworld if block -150 95 61 minecraft:light[level=12] run setblock -150 95 61 minecraft:air
execute in minecraft:overworld if block -149 257 36 minecraft:light[level=12] run setblock -149 257 36 minecraft:air
execute in minecraft:overworld if block -148 257 51 minecraft:light[level=12] run setblock -148 257 51 minecraft:air
execute in minecraft:overworld if block -147 257 48 minecraft:light[level=12] run setblock -147 257 48 minecraft:air
execute in minecraft:overworld if block -146 257 50 minecraft:light[level=12] run setblock -146 257 50 minecraft:air
execute in minecraft:overworld if block -146 257 59 minecraft:light[level=12] run setblock -146 257 59 minecraft:air
execute in minecraft:overworld if block -145 257 52 minecraft:light[level=12] run setblock -145 257 52 minecraft:air
execute in minecraft:overworld if block -144 257 48 minecraft:light[level=12] run setblock -144 257 48 minecraft:air
execute in minecraft:overworld if block -144 257 54 minecraft:light[level=12] run setblock -144 257 54 minecraft:air
execute in minecraft:overworld if block -144 257 58 minecraft:light[level=12] run setblock -144 257 58 minecraft:air
execute in minecraft:overworld if block -144 257 61 minecraft:light[level=12] run setblock -144 257 61 minecraft:air
execute in minecraft:overworld if block -143 257 56 minecraft:light[level=12] run setblock -143 257 56 minecraft:air
execute in minecraft:overworld run forceload remove -160 32 -129 63
schedule function lumieres:retirer/15 2t replace
