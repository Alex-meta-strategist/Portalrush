execute in minecraft:overworld run forceload add -256 -5 -230 -1
execute in minecraft:overworld unless loaded -256 260 -5 run return run schedule function champ_epouvantails:installer/2 10t replace
execute in minecraft:overworld unless loaded -256 260 -1 run return run schedule function champ_epouvantails:installer/2 10t replace
execute in minecraft:overworld unless loaded -240 260 -5 run return run schedule function champ_epouvantails:installer/2 10t replace
execute in minecraft:overworld unless loaded -240 260 -1 run return run schedule function champ_epouvantails:installer/2 10t replace
execute in minecraft:overworld unless loaded -230 260 -5 run return run schedule function champ_epouvantails:installer/2 10t replace
execute in minecraft:overworld unless loaded -230 260 -1 run return run schedule function champ_epouvantails:installer/2 10t replace
execute in minecraft:overworld run place template champ_epouvantails:pose/m8_m1 -256 252 -5
schedule function champ_epouvantails:installer/3 3t replace
