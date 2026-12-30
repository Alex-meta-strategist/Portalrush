execute in minecraft:overworld run forceload add -256 -5 -230 -1
execute in minecraft:overworld unless loaded -256 260 -5 run return run schedule function champ_epouvantails:retirer/2 10t replace
execute in minecraft:overworld unless loaded -256 260 -1 run return run schedule function champ_epouvantails:retirer/2 10t replace
execute in minecraft:overworld unless loaded -240 260 -5 run return run schedule function champ_epouvantails:retirer/2 10t replace
execute in minecraft:overworld unless loaded -240 260 -1 run return run schedule function champ_epouvantails:retirer/2 10t replace
execute in minecraft:overworld unless loaded -230 260 -5 run return run schedule function champ_epouvantails:retirer/2 10t replace
execute in minecraft:overworld unless loaded -230 260 -1 run return run schedule function champ_epouvantails:retirer/2 10t replace
execute in minecraft:overworld run fill -256 250 -5 -230 256 -1 air replace #champ_epouvantails:cultures strict
execute in minecraft:overworld run place template champ_epouvantails:origine/m8_m1 -256 252 -5
execute in minecraft:overworld run place template champ_epouvantails:origine/m8_m1 -256 252 -5
schedule function champ_epouvantails:retirer/3 3t replace
