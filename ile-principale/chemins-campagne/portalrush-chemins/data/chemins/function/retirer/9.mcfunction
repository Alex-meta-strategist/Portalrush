execute in minecraft:overworld run forceload add 32 -64 45 -51
execute in minecraft:overworld unless loaded 32 300 -64 run return run schedule function chemins:retirer/9 10t replace
execute in minecraft:overworld unless loaded 32 300 -51 run return run schedule function chemins:retirer/9 10t replace
execute in minecraft:overworld unless loaded 45 300 -64 run return run schedule function chemins:retirer/9 10t replace
execute in minecraft:overworld unless loaded 45 300 -51 run return run schedule function chemins:retirer/9 10t replace
execute in minecraft:overworld run place template chemins:origine/1_m2 32 298 -64
execute in minecraft:overworld run place template chemins:origine/1_m2 32 298 -64
execute in minecraft:overworld run forceload remove 32 -64 45 -51
schedule function chemins:retirer/10 3t replace
