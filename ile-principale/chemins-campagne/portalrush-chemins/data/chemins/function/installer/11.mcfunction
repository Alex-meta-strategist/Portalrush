execute in minecraft:overworld run forceload add 32 -5 63 -1
execute in minecraft:overworld unless loaded 32 300 -5 run return run schedule function chemins:installer/11 10t replace
execute in minecraft:overworld unless loaded 32 300 -1 run return run schedule function chemins:installer/11 10t replace
execute in minecraft:overworld unless loaded 48 300 -5 run return run schedule function chemins:installer/11 10t replace
execute in minecraft:overworld unless loaded 48 300 -1 run return run schedule function chemins:installer/11 10t replace
execute in minecraft:overworld unless loaded 63 300 -5 run return run schedule function chemins:installer/11 10t replace
execute in minecraft:overworld unless loaded 63 300 -1 run return run schedule function chemins:installer/11 10t replace
execute in minecraft:overworld run place template chemins:pose/1_m1 32 299 -5
execute in minecraft:overworld run forceload remove 32 -5 63 -1
schedule function chemins:installer/12 3t replace
