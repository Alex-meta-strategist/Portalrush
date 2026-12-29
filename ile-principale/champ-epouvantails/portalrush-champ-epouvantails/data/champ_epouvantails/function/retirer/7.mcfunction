execute in minecraft:overworld run forceload add -256 32 -225 44
execute in minecraft:overworld unless loaded -256 260 32 run return run schedule function champ_epouvantails:retirer/7 10t replace
execute in minecraft:overworld unless loaded -256 260 44 run return run schedule function champ_epouvantails:retirer/7 10t replace
execute in minecraft:overworld unless loaded -240 260 32 run return run schedule function champ_epouvantails:retirer/7 10t replace
execute in minecraft:overworld unless loaded -240 260 44 run return run schedule function champ_epouvantails:retirer/7 10t replace
execute in minecraft:overworld unless loaded -225 260 32 run return run schedule function champ_epouvantails:retirer/7 10t replace
execute in minecraft:overworld unless loaded -225 260 44 run return run schedule function champ_epouvantails:retirer/7 10t replace
execute in minecraft:overworld run fill -256 250 32 -225 256 44 air replace #champ_epouvantails:cultures strict
execute in minecraft:overworld run place template champ_epouvantails:origine/m8_1 -256 252 32
execute in minecraft:overworld run place template champ_epouvantails:origine/m8_1 -256 252 32
schedule function champ_epouvantails:retirer/8 3t replace
