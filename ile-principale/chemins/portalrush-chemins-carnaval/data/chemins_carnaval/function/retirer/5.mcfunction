execute in minecraft:overworld run forceload add -233 0 -225 3
execute in minecraft:overworld unless loaded -233 260 0 run return run schedule function chemins_carnaval:retirer/5 10t replace
execute in minecraft:overworld unless loaded -233 260 3 run return run schedule function chemins_carnaval:retirer/5 10t replace
execute in minecraft:overworld unless loaded -225 260 0 run return run schedule function chemins_carnaval:retirer/5 10t replace
execute in minecraft:overworld unless loaded -225 260 3 run return run schedule function chemins_carnaval:retirer/5 10t replace
execute in minecraft:overworld run place template chemins_carnaval:origine/m8_0 -233 250 0
execute in minecraft:overworld run place template chemins_carnaval:origine/m8_0 -233 250 0
schedule function chemins_carnaval:retirer/6 3t replace
