execute in minecraft:overworld run forceload add -74 52 -65 63
execute in minecraft:overworld unless loaded -74 300 52 run return run schedule function chemins:retirer/17 10t replace
execute in minecraft:overworld unless loaded -74 300 63 run return run schedule function chemins:retirer/17 10t replace
execute in minecraft:overworld unless loaded -65 300 52 run return run schedule function chemins:retirer/17 10t replace
execute in minecraft:overworld unless loaded -65 300 63 run return run schedule function chemins:retirer/17 10t replace
execute in minecraft:overworld run place template chemins:origine/m3_1 -74 296 52
execute in minecraft:overworld run place template chemins:origine/m3_1 -74 296 52
execute in minecraft:overworld run forceload remove -74 52 -65 63
schedule function chemins:retirer/18 3t replace
