execute in minecraft:overworld run forceload add -32 96 -31 97
execute in minecraft:overworld unless loaded -32 300 96 run return run schedule function chemins:installer/30 10t replace
execute in minecraft:overworld unless loaded -32 300 97 run return run schedule function chemins:installer/30 10t replace
execute in minecraft:overworld unless loaded -31 300 96 run return run schedule function chemins:installer/30 10t replace
execute in minecraft:overworld unless loaded -31 300 97 run return run schedule function chemins:installer/30 10t replace
execute in minecraft:overworld run place template chemins:pose/m1_3 -32 294 96
execute in minecraft:overworld run forceload remove -32 96 -31 97
schedule function chemins:installer/fin 3t replace
