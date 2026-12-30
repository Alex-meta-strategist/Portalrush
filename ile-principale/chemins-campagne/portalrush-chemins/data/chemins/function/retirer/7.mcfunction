execute in minecraft:overworld run forceload add -32 -62 -1 -40
execute in minecraft:overworld unless loaded -32 300 -62 run return run schedule function chemins:retirer/7 10t replace
execute in minecraft:overworld unless loaded -32 300 -46 run return run schedule function chemins:retirer/7 10t replace
execute in minecraft:overworld unless loaded -32 300 -40 run return run schedule function chemins:retirer/7 10t replace
execute in minecraft:overworld unless loaded -16 300 -62 run return run schedule function chemins:retirer/7 10t replace
execute in minecraft:overworld unless loaded -16 300 -46 run return run schedule function chemins:retirer/7 10t replace
execute in minecraft:overworld unless loaded -16 300 -40 run return run schedule function chemins:retirer/7 10t replace
execute in minecraft:overworld unless loaded -1 300 -62 run return run schedule function chemins:retirer/7 10t replace
execute in minecraft:overworld unless loaded -1 300 -46 run return run schedule function chemins:retirer/7 10t replace
execute in minecraft:overworld unless loaded -1 300 -40 run return run schedule function chemins:retirer/7 10t replace
execute in minecraft:overworld run place template chemins:origine/m1_m2 -32 297 -62
execute in minecraft:overworld run place template chemins:origine/m1_m2 -32 297 -62
execute in minecraft:overworld run forceload remove -32 -62 -1 -40
schedule function chemins:retirer/8 3t replace
