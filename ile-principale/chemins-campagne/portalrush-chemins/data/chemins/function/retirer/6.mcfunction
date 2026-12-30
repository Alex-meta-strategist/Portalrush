execute in minecraft:overworld run forceload add -64 -64 -33 -54
execute in minecraft:overworld unless loaded -64 300 -64 run return run schedule function chemins:retirer/6 10t replace
execute in minecraft:overworld unless loaded -64 300 -54 run return run schedule function chemins:retirer/6 10t replace
execute in minecraft:overworld unless loaded -48 300 -64 run return run schedule function chemins:retirer/6 10t replace
execute in minecraft:overworld unless loaded -48 300 -54 run return run schedule function chemins:retirer/6 10t replace
execute in minecraft:overworld unless loaded -33 300 -64 run return run schedule function chemins:retirer/6 10t replace
execute in minecraft:overworld unless loaded -33 300 -54 run return run schedule function chemins:retirer/6 10t replace
execute in minecraft:overworld run place template chemins:origine/m2_m2 -64 297 -64
execute in minecraft:overworld run place template chemins:origine/m2_m2 -64 297 -64
execute in minecraft:overworld run forceload remove -64 -64 -33 -54
schedule function chemins:retirer/7 3t replace
