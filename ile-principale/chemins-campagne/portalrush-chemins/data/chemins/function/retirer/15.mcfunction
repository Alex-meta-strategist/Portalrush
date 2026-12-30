execute in minecraft:overworld run forceload add 64 0 95 31
execute in minecraft:overworld unless loaded 64 300 0 run return run schedule function chemins:retirer/15 10t replace
execute in minecraft:overworld unless loaded 64 300 16 run return run schedule function chemins:retirer/15 10t replace
execute in minecraft:overworld unless loaded 64 300 31 run return run schedule function chemins:retirer/15 10t replace
execute in minecraft:overworld unless loaded 80 300 0 run return run schedule function chemins:retirer/15 10t replace
execute in minecraft:overworld unless loaded 80 300 16 run return run schedule function chemins:retirer/15 10t replace
execute in minecraft:overworld unless loaded 80 300 31 run return run schedule function chemins:retirer/15 10t replace
execute in minecraft:overworld unless loaded 95 300 0 run return run schedule function chemins:retirer/15 10t replace
execute in minecraft:overworld unless loaded 95 300 16 run return run schedule function chemins:retirer/15 10t replace
execute in minecraft:overworld unless loaded 95 300 31 run return run schedule function chemins:retirer/15 10t replace
execute in minecraft:overworld run place template chemins:origine/2_0 64 291 0
execute in minecraft:overworld run place template chemins:origine/2_0 64 291 0
execute in minecraft:overworld run forceload remove 64 0 95 31
schedule function chemins:retirer/16 3t replace
