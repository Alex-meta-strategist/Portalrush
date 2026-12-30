execute in minecraft:overworld run forceload add 17 32 31 48
execute in minecraft:overworld unless loaded 17 300 32 run return run schedule function chemins:installer/20 10t replace
execute in minecraft:overworld unless loaded 17 300 48 run return run schedule function chemins:installer/20 10t replace
execute in minecraft:overworld unless loaded 31 300 32 run return run schedule function chemins:installer/20 10t replace
execute in minecraft:overworld unless loaded 31 300 48 run return run schedule function chemins:installer/20 10t replace
execute in minecraft:overworld run place template chemins:pose/0_1 17 295 32
execute in minecraft:overworld run forceload remove 17 32 31 48
schedule function chemins:installer/21 3t replace
