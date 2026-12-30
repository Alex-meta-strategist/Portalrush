execute in minecraft:overworld run forceload add -32 69 -18 95
execute in minecraft:overworld unless loaded -32 300 69 run return run schedule function chemins:retirer/27 10t replace
execute in minecraft:overworld unless loaded -32 300 85 run return run schedule function chemins:retirer/27 10t replace
execute in minecraft:overworld unless loaded -32 300 95 run return run schedule function chemins:retirer/27 10t replace
execute in minecraft:overworld unless loaded -18 300 69 run return run schedule function chemins:retirer/27 10t replace
execute in minecraft:overworld unless loaded -18 300 85 run return run schedule function chemins:retirer/27 10t replace
execute in minecraft:overworld unless loaded -18 300 95 run return run schedule function chemins:retirer/27 10t replace
execute in minecraft:overworld run place template chemins:origine/m1_2 -32 290 69
execute in minecraft:overworld run place template chemins:origine/m1_2 -32 290 69
execute in minecraft:overworld run forceload remove -32 69 -18 95
schedule function chemins:retirer/28 3t replace
