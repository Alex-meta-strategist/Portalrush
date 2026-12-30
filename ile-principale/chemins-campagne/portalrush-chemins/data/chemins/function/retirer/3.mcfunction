execute in minecraft:overworld run forceload add -139 -48 -129 -34
execute in minecraft:overworld unless loaded -139 300 -48 run return run schedule function chemins:retirer/3 10t replace
execute in minecraft:overworld unless loaded -139 300 -34 run return run schedule function chemins:retirer/3 10t replace
execute in minecraft:overworld unless loaded -129 300 -48 run return run schedule function chemins:retirer/3 10t replace
execute in minecraft:overworld unless loaded -129 300 -34 run return run schedule function chemins:retirer/3 10t replace
execute in minecraft:overworld run place template chemins:origine/m5_m2 -139 297 -48
execute in minecraft:overworld run place template chemins:origine/m5_m2 -139 297 -48
execute in minecraft:overworld run forceload remove -139 -48 -129 -34
schedule function chemins:retirer/4 3t replace
