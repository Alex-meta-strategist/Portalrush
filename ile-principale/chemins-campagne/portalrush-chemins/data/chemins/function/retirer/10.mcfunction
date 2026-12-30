execute in minecraft:overworld run forceload add 8 -32 31 -1
execute in minecraft:overworld unless loaded 8 300 -32 run return run schedule function chemins:retirer/10 10t replace
execute in minecraft:overworld unless loaded 8 300 -16 run return run schedule function chemins:retirer/10 10t replace
execute in minecraft:overworld unless loaded 8 300 -1 run return run schedule function chemins:retirer/10 10t replace
execute in minecraft:overworld unless loaded 24 300 -32 run return run schedule function chemins:retirer/10 10t replace
execute in minecraft:overworld unless loaded 24 300 -16 run return run schedule function chemins:retirer/10 10t replace
execute in minecraft:overworld unless loaded 24 300 -1 run return run schedule function chemins:retirer/10 10t replace
execute in minecraft:overworld unless loaded 31 300 -32 run return run schedule function chemins:retirer/10 10t replace
execute in minecraft:overworld unless loaded 31 300 -16 run return run schedule function chemins:retirer/10 10t replace
execute in minecraft:overworld unless loaded 31 300 -1 run return run schedule function chemins:retirer/10 10t replace
execute in minecraft:overworld run place template chemins:origine/0_m1 8 298 -32
execute in minecraft:overworld run place template chemins:origine/0_m1 8 298 -32
execute in minecraft:overworld run forceload remove 8 -32 31 -1
schedule function chemins:retirer/11 3t replace
