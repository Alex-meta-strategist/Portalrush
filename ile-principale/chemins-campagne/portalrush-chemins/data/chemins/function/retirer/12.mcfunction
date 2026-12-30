execute in minecraft:overworld run forceload add 64 -4 75 -1
execute in minecraft:overworld unless loaded 64 300 -4 run return run schedule function chemins:retirer/12 10t replace
execute in minecraft:overworld unless loaded 64 300 -1 run return run schedule function chemins:retirer/12 10t replace
execute in minecraft:overworld unless loaded 75 300 -4 run return run schedule function chemins:retirer/12 10t replace
execute in minecraft:overworld unless loaded 75 300 -1 run return run schedule function chemins:retirer/12 10t replace
execute in minecraft:overworld run place template chemins:origine/2_m1 64 299 -4
execute in minecraft:overworld run place template chemins:origine/2_m1 64 299 -4
execute in minecraft:overworld run forceload remove 64 -4 75 -1
schedule function chemins:retirer/13 3t replace
