execute in minecraft:overworld run forceload add -224 -16 -193 -1
execute in minecraft:overworld unless loaded -224 260 -16 run return run schedule function chemins_carnaval:installer/3 10t replace
execute in minecraft:overworld unless loaded -224 260 -1 run return run schedule function chemins_carnaval:installer/3 10t replace
execute in minecraft:overworld unless loaded -208 260 -16 run return run schedule function chemins_carnaval:installer/3 10t replace
execute in minecraft:overworld unless loaded -208 260 -1 run return run schedule function chemins_carnaval:installer/3 10t replace
execute in minecraft:overworld unless loaded -193 260 -16 run return run schedule function chemins_carnaval:installer/3 10t replace
execute in minecraft:overworld unless loaded -193 260 -1 run return run schedule function chemins_carnaval:installer/3 10t replace
execute in minecraft:overworld run place template chemins_carnaval:pose/m7_m1 -224 250 -16
schedule function chemins_carnaval:installer/4 3t replace
