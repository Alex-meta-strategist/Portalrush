execute in minecraft:overworld run forceload add -128 96 -100 109
execute in minecraft:overworld unless loaded -128 260 96 run return run schedule function chemins_carnaval:retirer/15 10t replace
execute in minecraft:overworld unless loaded -128 260 109 run return run schedule function chemins_carnaval:retirer/15 10t replace
execute in minecraft:overworld unless loaded -112 260 96 run return run schedule function chemins_carnaval:retirer/15 10t replace
execute in minecraft:overworld unless loaded -112 260 109 run return run schedule function chemins_carnaval:retirer/15 10t replace
execute in minecraft:overworld unless loaded -100 260 96 run return run schedule function chemins_carnaval:retirer/15 10t replace
execute in minecraft:overworld unless loaded -100 260 109 run return run schedule function chemins_carnaval:retirer/15 10t replace
execute in minecraft:overworld run place template chemins_carnaval:origine/m4_3 -128 250 96
execute in minecraft:overworld run place template chemins_carnaval:origine/m4_3 -128 250 96
schedule function chemins_carnaval:retirer/fin 3t replace
