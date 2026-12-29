execute in minecraft:overworld run forceload add -260 -20 -257 -12
execute in minecraft:overworld unless loaded -260 260 -20 run return run schedule function chemins_carnaval:retirer/1 10t replace
execute in minecraft:overworld unless loaded -260 260 -12 run return run schedule function chemins_carnaval:retirer/1 10t replace
execute in minecraft:overworld unless loaded -257 260 -20 run return run schedule function chemins_carnaval:retirer/1 10t replace
execute in minecraft:overworld unless loaded -257 260 -12 run return run schedule function chemins_carnaval:retirer/1 10t replace
execute in minecraft:overworld run place template chemins_carnaval:origine/m9_m1 -260 251 -20
execute in minecraft:overworld run place template chemins_carnaval:origine/m9_m1 -260 251 -20
schedule function chemins_carnaval:retirer/2 3t replace
