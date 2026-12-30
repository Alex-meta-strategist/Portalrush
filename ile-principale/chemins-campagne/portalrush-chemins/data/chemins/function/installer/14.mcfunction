execute in minecraft:overworld run forceload add 32 0 63 31
execute in minecraft:overworld unless loaded 32 300 0 run return run schedule function chemins:installer/14 10t replace
execute in minecraft:overworld unless loaded 32 300 16 run return run schedule function chemins:installer/14 10t replace
execute in minecraft:overworld unless loaded 32 300 31 run return run schedule function chemins:installer/14 10t replace
execute in minecraft:overworld unless loaded 48 300 0 run return run schedule function chemins:installer/14 10t replace
execute in minecraft:overworld unless loaded 48 300 16 run return run schedule function chemins:installer/14 10t replace
execute in minecraft:overworld unless loaded 48 300 31 run return run schedule function chemins:installer/14 10t replace
execute in minecraft:overworld unless loaded 63 300 0 run return run schedule function chemins:installer/14 10t replace
execute in minecraft:overworld unless loaded 63 300 16 run return run schedule function chemins:installer/14 10t replace
execute in minecraft:overworld unless loaded 63 300 31 run return run schedule function chemins:installer/14 10t replace
execute in minecraft:overworld run place template chemins:pose/1_0 32 291 0
execute in minecraft:overworld run forceload remove 32 0 63 31
schedule function chemins:installer/15 3t replace
