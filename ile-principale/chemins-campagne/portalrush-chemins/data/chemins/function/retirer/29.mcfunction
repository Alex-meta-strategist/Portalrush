execute in minecraft:overworld run forceload add -64 96 -33 103
execute in minecraft:overworld unless loaded -64 300 96 run return run schedule function chemins:retirer/29 10t replace
execute in minecraft:overworld unless loaded -64 300 103 run return run schedule function chemins:retirer/29 10t replace
execute in minecraft:overworld unless loaded -48 300 96 run return run schedule function chemins:retirer/29 10t replace
execute in minecraft:overworld unless loaded -48 300 103 run return run schedule function chemins:retirer/29 10t replace
execute in minecraft:overworld unless loaded -33 300 96 run return run schedule function chemins:retirer/29 10t replace
execute in minecraft:overworld unless loaded -33 300 103 run return run schedule function chemins:retirer/29 10t replace
execute in minecraft:overworld run place template chemins:origine/m2_3 -64 285 96
execute in minecraft:overworld run place template chemins:origine/m2_3 -64 285 96
execute in minecraft:overworld run forceload remove -64 96 -33 103
schedule function chemins:retirer/30 3t replace
