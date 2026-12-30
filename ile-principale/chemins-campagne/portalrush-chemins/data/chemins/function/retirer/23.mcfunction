execute in minecraft:overworld run forceload add 96 32 116 38
execute in minecraft:overworld unless loaded 96 300 32 run return run schedule function chemins:retirer/23 10t replace
execute in minecraft:overworld unless loaded 96 300 38 run return run schedule function chemins:retirer/23 10t replace
execute in minecraft:overworld unless loaded 112 300 32 run return run schedule function chemins:retirer/23 10t replace
execute in minecraft:overworld unless loaded 112 300 38 run return run schedule function chemins:retirer/23 10t replace
execute in minecraft:overworld unless loaded 116 300 32 run return run schedule function chemins:retirer/23 10t replace
execute in minecraft:overworld unless loaded 116 300 38 run return run schedule function chemins:retirer/23 10t replace
execute in minecraft:overworld run place template chemins:origine/3_1 96 298 32
execute in minecraft:overworld run place template chemins:origine/3_1 96 298 32
execute in minecraft:overworld run forceload remove 96 32 116 38
schedule function chemins:retirer/24 3t replace
