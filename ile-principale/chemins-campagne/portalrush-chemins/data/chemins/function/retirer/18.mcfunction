execute in minecraft:overworld run forceload add -64 52 -33 63
execute in minecraft:overworld unless loaded -64 300 52 run return run schedule function chemins:retirer/18 10t replace
execute in minecraft:overworld unless loaded -64 300 63 run return run schedule function chemins:retirer/18 10t replace
execute in minecraft:overworld unless loaded -48 300 52 run return run schedule function chemins:retirer/18 10t replace
execute in minecraft:overworld unless loaded -48 300 63 run return run schedule function chemins:retirer/18 10t replace
execute in minecraft:overworld unless loaded -33 300 52 run return run schedule function chemins:retirer/18 10t replace
execute in minecraft:overworld unless loaded -33 300 63 run return run schedule function chemins:retirer/18 10t replace
execute in minecraft:overworld run place template chemins:origine/m2_1 -64 296 52
execute in minecraft:overworld run place template chemins:origine/m2_1 -64 296 52
execute in minecraft:overworld run forceload remove -64 52 -33 63
schedule function chemins:retirer/19 3t replace
