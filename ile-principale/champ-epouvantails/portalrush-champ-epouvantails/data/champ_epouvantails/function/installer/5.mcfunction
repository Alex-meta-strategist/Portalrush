execute in minecraft:overworld run forceload add -224 8 -210 31
execute in minecraft:overworld unless loaded -224 260 8 run return run schedule function champ_epouvantails:installer/5 10t replace
execute in minecraft:overworld unless loaded -224 260 24 run return run schedule function champ_epouvantails:installer/5 10t replace
execute in minecraft:overworld unless loaded -224 260 31 run return run schedule function champ_epouvantails:installer/5 10t replace
execute in minecraft:overworld unless loaded -210 260 8 run return run schedule function champ_epouvantails:installer/5 10t replace
execute in minecraft:overworld unless loaded -210 260 24 run return run schedule function champ_epouvantails:installer/5 10t replace
execute in minecraft:overworld unless loaded -210 260 31 run return run schedule function champ_epouvantails:installer/5 10t replace
execute in minecraft:overworld run place template champ_epouvantails:pose/m7_0 -224 252 8
schedule function champ_epouvantails:installer/6 3t replace
