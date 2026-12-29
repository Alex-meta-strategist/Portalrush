execute in minecraft:overworld run forceload add -197 79 -193 87
execute in minecraft:overworld unless loaded -197 260 79 run return run schedule function chemins_carnaval:retirer/9 10t replace
execute in minecraft:overworld unless loaded -197 260 87 run return run schedule function chemins_carnaval:retirer/9 10t replace
execute in minecraft:overworld unless loaded -193 260 79 run return run schedule function chemins_carnaval:retirer/9 10t replace
execute in minecraft:overworld unless loaded -193 260 87 run return run schedule function chemins_carnaval:retirer/9 10t replace
execute in minecraft:overworld run place template chemins_carnaval:origine/m7_2 -197 249 79
execute in minecraft:overworld run place template chemins_carnaval:origine/m7_2 -197 249 79
schedule function chemins_carnaval:retirer/10 3t replace
