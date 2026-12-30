execute in minecraft:overworld run forceload add -64 -66 -40 -65
execute in minecraft:overworld unless loaded -64 300 -66 run return run schedule function chemins:installer/1 10t replace
execute in minecraft:overworld unless loaded -64 300 -65 run return run schedule function chemins:installer/1 10t replace
execute in minecraft:overworld unless loaded -48 300 -66 run return run schedule function chemins:installer/1 10t replace
execute in minecraft:overworld unless loaded -48 300 -65 run return run schedule function chemins:installer/1 10t replace
execute in minecraft:overworld unless loaded -40 300 -66 run return run schedule function chemins:installer/1 10t replace
execute in minecraft:overworld unless loaded -40 300 -65 run return run schedule function chemins:installer/1 10t replace
execute in minecraft:overworld run place template chemins:pose/m2_m3 -64 300 -66
execute in minecraft:overworld run forceload remove -64 -66 -40 -65
schedule function chemins:installer/2 3t replace
