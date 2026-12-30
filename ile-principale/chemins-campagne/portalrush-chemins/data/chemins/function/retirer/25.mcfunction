execute in minecraft:overworld run forceload add -96 64 -65 95
execute in minecraft:overworld unless loaded -96 300 64 run return run schedule function chemins:retirer/25 10t replace
execute in minecraft:overworld unless loaded -96 300 80 run return run schedule function chemins:retirer/25 10t replace
execute in minecraft:overworld unless loaded -96 300 95 run return run schedule function chemins:retirer/25 10t replace
execute in minecraft:overworld unless loaded -80 300 64 run return run schedule function chemins:retirer/25 10t replace
execute in minecraft:overworld unless loaded -80 300 80 run return run schedule function chemins:retirer/25 10t replace
execute in minecraft:overworld unless loaded -80 300 95 run return run schedule function chemins:retirer/25 10t replace
execute in minecraft:overworld unless loaded -65 300 64 run return run schedule function chemins:retirer/25 10t replace
execute in minecraft:overworld unless loaded -65 300 80 run return run schedule function chemins:retirer/25 10t replace
execute in minecraft:overworld unless loaded -65 300 95 run return run schedule function chemins:retirer/25 10t replace
execute in minecraft:overworld run place template chemins:origine/m3_2 -96 295 64
execute in minecraft:overworld run place template chemins:origine/m3_2 -96 295 64
execute in minecraft:overworld run forceload remove -96 64 -65 95
schedule function chemins:retirer/26 3t replace
