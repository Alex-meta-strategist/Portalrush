execute in minecraft:overworld run forceload add 96 15 108 31
execute in minecraft:overworld unless loaded 96 300 15 run return run schedule function chemins:installer/16 10t replace
execute in minecraft:overworld unless loaded 96 300 31 run return run schedule function chemins:installer/16 10t replace
execute in minecraft:overworld unless loaded 108 300 15 run return run schedule function chemins:installer/16 10t replace
execute in minecraft:overworld unless loaded 108 300 31 run return run schedule function chemins:installer/16 10t replace
execute in minecraft:overworld run place template chemins:pose/3_0 96 299 15
execute in minecraft:overworld run forceload remove 96 15 108 31
schedule function chemins:installer/17 3t replace
