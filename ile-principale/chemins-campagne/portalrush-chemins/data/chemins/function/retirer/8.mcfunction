execute in minecraft:overworld run forceload add 0 -60 31 -33
execute in minecraft:overworld unless loaded 0 300 -60 run return run schedule function chemins:retirer/8 10t replace
execute in minecraft:overworld unless loaded 0 300 -44 run return run schedule function chemins:retirer/8 10t replace
execute in minecraft:overworld unless loaded 0 300 -33 run return run schedule function chemins:retirer/8 10t replace
execute in minecraft:overworld unless loaded 16 300 -60 run return run schedule function chemins:retirer/8 10t replace
execute in minecraft:overworld unless loaded 16 300 -44 run return run schedule function chemins:retirer/8 10t replace
execute in minecraft:overworld unless loaded 16 300 -33 run return run schedule function chemins:retirer/8 10t replace
execute in minecraft:overworld unless loaded 31 300 -60 run return run schedule function chemins:retirer/8 10t replace
execute in minecraft:overworld unless loaded 31 300 -44 run return run schedule function chemins:retirer/8 10t replace
execute in minecraft:overworld unless loaded 31 300 -33 run return run schedule function chemins:retirer/8 10t replace
execute in minecraft:overworld run place template chemins:origine/0_m2 0 297 -60
execute in minecraft:overworld run place template chemins:origine/0_m2 0 297 -60
execute in minecraft:overworld run forceload remove 0 -60 31 -33
schedule function chemins:retirer/9 3t replace
