execute in minecraft:overworld run forceload add -32 52 -27 53
execute in minecraft:overworld unless loaded -32 300 52 run return run schedule function chemins:retirer/19 10t replace
execute in minecraft:overworld unless loaded -32 300 53 run return run schedule function chemins:retirer/19 10t replace
execute in minecraft:overworld unless loaded -27 300 52 run return run schedule function chemins:retirer/19 10t replace
execute in minecraft:overworld unless loaded -27 300 53 run return run schedule function chemins:retirer/19 10t replace
execute in minecraft:overworld run place template chemins:origine/m1_1 -32 296 52
execute in minecraft:overworld run place template chemins:origine/m1_1 -32 296 52
execute in minecraft:overworld run forceload remove -32 52 -27 53
schedule function chemins:retirer/20 3t replace
