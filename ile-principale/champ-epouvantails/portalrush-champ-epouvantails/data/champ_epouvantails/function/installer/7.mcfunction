execute in minecraft:overworld run forceload add -256 32 -225 44
execute in minecraft:overworld unless loaded -256 260 32 run return run schedule function champ_epouvantails:installer/7 10t replace
execute in minecraft:overworld unless loaded -256 260 44 run return run schedule function champ_epouvantails:installer/7 10t replace
execute in minecraft:overworld unless loaded -240 260 32 run return run schedule function champ_epouvantails:installer/7 10t replace
execute in minecraft:overworld unless loaded -240 260 44 run return run schedule function champ_epouvantails:installer/7 10t replace
execute in minecraft:overworld unless loaded -225 260 32 run return run schedule function champ_epouvantails:installer/7 10t replace
execute in minecraft:overworld unless loaded -225 260 44 run return run schedule function champ_epouvantails:installer/7 10t replace
execute in minecraft:overworld run place template champ_epouvantails:pose/m8_1 -256 252 32
schedule function champ_epouvantails:installer/8 3t replace
