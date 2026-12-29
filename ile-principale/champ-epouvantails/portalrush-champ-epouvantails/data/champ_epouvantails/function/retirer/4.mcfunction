execute in minecraft:overworld run forceload add -256 0 -225 31
execute in minecraft:overworld unless loaded -256 260 0 run return run schedule function champ_epouvantails:retirer/4 10t replace
execute in minecraft:overworld unless loaded -256 260 16 run return run schedule function champ_epouvantails:retirer/4 10t replace
execute in minecraft:overworld unless loaded -256 260 31 run return run schedule function champ_epouvantails:retirer/4 10t replace
execute in minecraft:overworld unless loaded -240 260 0 run return run schedule function champ_epouvantails:retirer/4 10t replace
execute in minecraft:overworld unless loaded -240 260 16 run return run schedule function champ_epouvantails:retirer/4 10t replace
execute in minecraft:overworld unless loaded -240 260 31 run return run schedule function champ_epouvantails:retirer/4 10t replace
execute in minecraft:overworld unless loaded -225 260 0 run return run schedule function champ_epouvantails:retirer/4 10t replace
execute in minecraft:overworld unless loaded -225 260 16 run return run schedule function champ_epouvantails:retirer/4 10t replace
execute in minecraft:overworld unless loaded -225 260 31 run return run schedule function champ_epouvantails:retirer/4 10t replace
execute in minecraft:overworld run fill -256 250 0 -225 256 31 air replace #champ_epouvantails:cultures strict
execute in minecraft:overworld run place template champ_epouvantails:origine/m8_0 -256 251 0
execute in minecraft:overworld run place template champ_epouvantails:origine/m8_0 -256 251 0
schedule function champ_epouvantails:retirer/5 3t replace
