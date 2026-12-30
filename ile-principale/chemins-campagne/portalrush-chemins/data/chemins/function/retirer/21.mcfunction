execute in minecraft:overworld run forceload add 32 32 39 47
execute in minecraft:overworld unless loaded 32 300 32 run return run schedule function chemins:retirer/21 10t replace
execute in minecraft:overworld unless loaded 32 300 47 run return run schedule function chemins:retirer/21 10t replace
execute in minecraft:overworld unless loaded 39 300 32 run return run schedule function chemins:retirer/21 10t replace
execute in minecraft:overworld unless loaded 39 300 47 run return run schedule function chemins:retirer/21 10t replace
execute in minecraft:overworld run place template chemins:origine/1_1 32 295 32
execute in minecraft:overworld run place template chemins:origine/1_1 32 295 32
execute in minecraft:overworld run forceload remove 32 32 39 47
schedule function chemins:retirer/22 3t replace
