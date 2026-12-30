execute in minecraft:overworld run forceload add -432 -32 -417 -28
execute in minecraft:overworld unless loaded -432 260 -32 run return run schedule function carriere:retirer/36 10t replace
execute in minecraft:overworld unless loaded -432 260 -28 run return run schedule function carriere:retirer/36 10t replace
execute in minecraft:overworld unless loaded -417 260 -32 run return run schedule function carriere:retirer/36 10t replace
execute in minecraft:overworld unless loaded -417 260 -28 run return run schedule function carriere:retirer/36 10t replace
execute in minecraft:overworld run place template carriere:origine/m14_m1 -432 236 -32
execute in minecraft:overworld run place template carriere:origine/m14_m1 -432 236 -32
schedule function carriere:retirer/37 3t replace
