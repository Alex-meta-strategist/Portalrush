execute in minecraft:overworld run forceload add -260 32 -257 38
execute in minecraft:overworld unless loaded -260 260 32 run return run schedule function champ_epouvantails:installer/6 10t replace
execute in minecraft:overworld unless loaded -260 260 38 run return run schedule function champ_epouvantails:installer/6 10t replace
execute in minecraft:overworld unless loaded -257 260 32 run return run schedule function champ_epouvantails:installer/6 10t replace
execute in minecraft:overworld unless loaded -257 260 38 run return run schedule function champ_epouvantails:installer/6 10t replace
execute in minecraft:overworld run place template champ_epouvantails:pose/m9_1 -260 252 32
schedule function champ_epouvantails:installer/7 3t replace
