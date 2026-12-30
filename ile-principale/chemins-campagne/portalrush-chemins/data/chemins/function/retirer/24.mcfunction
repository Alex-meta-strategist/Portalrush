execute in minecraft:overworld run forceload add -111 78 -97 86
execute in minecraft:overworld unless loaded -111 300 78 run return run schedule function chemins:retirer/24 10t replace
execute in minecraft:overworld unless loaded -111 300 86 run return run schedule function chemins:retirer/24 10t replace
execute in minecraft:overworld unless loaded -97 300 78 run return run schedule function chemins:retirer/24 10t replace
execute in minecraft:overworld unless loaded -97 300 86 run return run schedule function chemins:retirer/24 10t replace
execute in minecraft:overworld run place template chemins:origine/m4_2 -111 295 78
execute in minecraft:overworld run place template chemins:origine/m4_2 -111 295 78
execute in minecraft:overworld run forceload remove -111 78 -97 86
schedule function chemins:retirer/25 3t replace
