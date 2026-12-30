execute in minecraft:overworld run forceload add -64 64 -33 95
execute in minecraft:overworld unless loaded -64 300 64 run return run schedule function chemins:retirer/26 10t replace
execute in minecraft:overworld unless loaded -64 300 80 run return run schedule function chemins:retirer/26 10t replace
execute in minecraft:overworld unless loaded -64 300 95 run return run schedule function chemins:retirer/26 10t replace
execute in minecraft:overworld unless loaded -48 300 64 run return run schedule function chemins:retirer/26 10t replace
execute in minecraft:overworld unless loaded -48 300 80 run return run schedule function chemins:retirer/26 10t replace
execute in minecraft:overworld unless loaded -48 300 95 run return run schedule function chemins:retirer/26 10t replace
execute in minecraft:overworld unless loaded -33 300 64 run return run schedule function chemins:retirer/26 10t replace
execute in minecraft:overworld unless loaded -33 300 80 run return run schedule function chemins:retirer/26 10t replace
execute in minecraft:overworld unless loaded -33 300 95 run return run schedule function chemins:retirer/26 10t replace
execute in minecraft:overworld run place template chemins:origine/m2_2 -64 289 64
execute in minecraft:overworld run place template chemins:origine/m2_2 -64 289 64
execute in minecraft:overworld run forceload remove -64 64 -33 95
schedule function chemins:retirer/27 3t replace
