execute in minecraft:overworld run forceload add -85 96 -65 99
execute in minecraft:overworld unless loaded -85 300 96 run return run schedule function chemins:retirer/28 10t replace
execute in minecraft:overworld unless loaded -85 300 99 run return run schedule function chemins:retirer/28 10t replace
execute in minecraft:overworld unless loaded -69 300 96 run return run schedule function chemins:retirer/28 10t replace
execute in minecraft:overworld unless loaded -69 300 99 run return run schedule function chemins:retirer/28 10t replace
execute in minecraft:overworld unless loaded -65 300 96 run return run schedule function chemins:retirer/28 10t replace
execute in minecraft:overworld unless loaded -65 300 99 run return run schedule function chemins:retirer/28 10t replace
execute in minecraft:overworld run place template chemins:origine/m3_3 -85 293 96
execute in minecraft:overworld run place template chemins:origine/m3_3 -85 293 96
execute in minecraft:overworld run forceload remove -85 96 -65 99
schedule function chemins:retirer/29 3t replace
