execute in minecraft:overworld run forceload add -128 95 -128 95
execute in minecraft:overworld unless loaded -128 260 95 run return run schedule function chemins_carnaval:installer/12 10t replace
execute in minecraft:overworld run place template chemins_carnaval:pose/m4_2 -128 251 95
schedule function chemins_carnaval:installer/13 3t replace
