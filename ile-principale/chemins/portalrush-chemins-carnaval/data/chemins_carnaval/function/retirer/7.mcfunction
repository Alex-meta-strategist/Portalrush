execute in minecraft:overworld run forceload add -200 32 -193 48
execute in minecraft:overworld unless loaded -200 260 32 run return run schedule function chemins_carnaval:retirer/7 10t replace
execute in minecraft:overworld unless loaded -200 260 48 run return run schedule function chemins_carnaval:retirer/7 10t replace
execute in minecraft:overworld unless loaded -193 260 32 run return run schedule function chemins_carnaval:retirer/7 10t replace
execute in minecraft:overworld unless loaded -193 260 48 run return run schedule function chemins_carnaval:retirer/7 10t replace
execute in minecraft:overworld run place template chemins_carnaval:origine/m7_1 -200 249 32
execute in minecraft:overworld run place template chemins_carnaval:origine/m7_1 -200 249 32
schedule function chemins_carnaval:retirer/8 3t replace
