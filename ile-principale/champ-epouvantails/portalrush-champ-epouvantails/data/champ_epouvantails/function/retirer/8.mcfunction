execute in minecraft:overworld run forceload add -224 32 -213 38
execute in minecraft:overworld unless loaded -224 260 32 run return run schedule function champ_epouvantails:retirer/8 10t replace
execute in minecraft:overworld unless loaded -224 260 38 run return run schedule function champ_epouvantails:retirer/8 10t replace
execute in minecraft:overworld unless loaded -213 260 32 run return run schedule function champ_epouvantails:retirer/8 10t replace
execute in minecraft:overworld unless loaded -213 260 38 run return run schedule function champ_epouvantails:retirer/8 10t replace
execute in minecraft:overworld run fill -224 250 32 -213 256 38 air replace #champ_epouvantails:cultures strict
execute in minecraft:overworld run place template champ_epouvantails:origine/m7_1 -224 252 32
execute in minecraft:overworld run place template champ_epouvantails:origine/m7_1 -224 252 32
schedule function champ_epouvantails:retirer/fin 3t replace
