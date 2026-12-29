execute in minecraft:overworld run forceload add -265 0 -257 31
execute in minecraft:overworld unless loaded -265 260 0 run return run schedule function champ_epouvantails:installer/3 10t replace
execute in minecraft:overworld unless loaded -265 260 16 run return run schedule function champ_epouvantails:installer/3 10t replace
execute in minecraft:overworld unless loaded -265 260 31 run return run schedule function champ_epouvantails:installer/3 10t replace
execute in minecraft:overworld unless loaded -257 260 0 run return run schedule function champ_epouvantails:installer/3 10t replace
execute in minecraft:overworld unless loaded -257 260 16 run return run schedule function champ_epouvantails:installer/3 10t replace
execute in minecraft:overworld unless loaded -257 260 31 run return run schedule function champ_epouvantails:installer/3 10t replace
execute in minecraft:overworld run place template champ_epouvantails:pose/m9_0 -265 251 0
schedule function champ_epouvantails:installer/4 3t replace
