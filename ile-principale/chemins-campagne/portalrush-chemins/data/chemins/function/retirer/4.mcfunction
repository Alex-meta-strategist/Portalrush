execute in minecraft:overworld run forceload add -128 -51 -97 -38
execute in minecraft:overworld unless loaded -128 300 -51 run return run schedule function chemins:retirer/4 10t replace
execute in minecraft:overworld unless loaded -128 300 -38 run return run schedule function chemins:retirer/4 10t replace
execute in minecraft:overworld unless loaded -112 300 -51 run return run schedule function chemins:retirer/4 10t replace
execute in minecraft:overworld unless loaded -112 300 -38 run return run schedule function chemins:retirer/4 10t replace
execute in minecraft:overworld unless loaded -97 300 -51 run return run schedule function chemins:retirer/4 10t replace
execute in minecraft:overworld unless loaded -97 300 -38 run return run schedule function chemins:retirer/4 10t replace
execute in minecraft:overworld run place template chemins:origine/m4_m2 -128 297 -51
execute in minecraft:overworld run place template chemins:origine/m4_m2 -128 297 -51
execute in minecraft:overworld run forceload remove -128 -51 -97 -38
schedule function chemins:retirer/5 3t replace
