execute in minecraft:overworld run forceload add -167 96 -161 97
execute in minecraft:overworld unless loaded -167 260 96 run return run schedule function chemins_carnaval:installer/13 10t replace
execute in minecraft:overworld unless loaded -167 260 97 run return run schedule function chemins_carnaval:installer/13 10t replace
execute in minecraft:overworld unless loaded -161 260 96 run return run schedule function chemins_carnaval:installer/13 10t replace
execute in minecraft:overworld unless loaded -161 260 97 run return run schedule function chemins_carnaval:installer/13 10t replace
execute in minecraft:overworld run place template chemins_carnaval:pose/m6_3 -167 250 96
schedule function chemins_carnaval:installer/14 3t replace
