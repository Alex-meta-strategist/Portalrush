execute in minecraft:overworld run forceload add -224 32 -213 38
execute in minecraft:overworld unless loaded -224 260 32 run return run schedule function champ_epouvantails:installer/8 10t replace
execute in minecraft:overworld unless loaded -224 260 38 run return run schedule function champ_epouvantails:installer/8 10t replace
execute in minecraft:overworld unless loaded -213 260 32 run return run schedule function champ_epouvantails:installer/8 10t replace
execute in minecraft:overworld unless loaded -213 260 38 run return run schedule function champ_epouvantails:installer/8 10t replace
execute in minecraft:overworld run place template champ_epouvantails:pose/m7_1 -224 252 32
schedule function champ_epouvantails:installer/fin 3t replace
