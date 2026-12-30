execute in minecraft:overworld run forceload add 38 -91 62 -65
execute in minecraft:overworld unless loaded 38 300 -91 run return run schedule function chemins:retirer/2 10t replace
execute in minecraft:overworld unless loaded 38 300 -75 run return run schedule function chemins:retirer/2 10t replace
execute in minecraft:overworld unless loaded 38 300 -65 run return run schedule function chemins:retirer/2 10t replace
execute in minecraft:overworld unless loaded 54 300 -91 run return run schedule function chemins:retirer/2 10t replace
execute in minecraft:overworld unless loaded 54 300 -75 run return run schedule function chemins:retirer/2 10t replace
execute in minecraft:overworld unless loaded 54 300 -65 run return run schedule function chemins:retirer/2 10t replace
execute in minecraft:overworld unless loaded 62 300 -91 run return run schedule function chemins:retirer/2 10t replace
execute in minecraft:overworld unless loaded 62 300 -75 run return run schedule function chemins:retirer/2 10t replace
execute in minecraft:overworld unless loaded 62 300 -65 run return run schedule function chemins:retirer/2 10t replace
execute in minecraft:overworld run place template chemins:origine/1_m3 38 297 -91
execute in minecraft:overworld run place template chemins:origine/1_m3 38 297 -91
execute in minecraft:overworld run forceload remove 38 -91 62 -65
schedule function chemins:retirer/3 3t replace
