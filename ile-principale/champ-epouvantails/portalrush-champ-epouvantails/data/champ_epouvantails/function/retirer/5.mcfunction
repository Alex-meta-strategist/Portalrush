execute in minecraft:overworld run forceload add -224 8 -210 31
execute in minecraft:overworld unless loaded -224 260 8 run return run schedule function champ_epouvantails:retirer/5 10t replace
execute in minecraft:overworld unless loaded -224 260 24 run return run schedule function champ_epouvantails:retirer/5 10t replace
execute in minecraft:overworld unless loaded -224 260 31 run return run schedule function champ_epouvantails:retirer/5 10t replace
execute in minecraft:overworld unless loaded -210 260 8 run return run schedule function champ_epouvantails:retirer/5 10t replace
execute in minecraft:overworld unless loaded -210 260 24 run return run schedule function champ_epouvantails:retirer/5 10t replace
execute in minecraft:overworld unless loaded -210 260 31 run return run schedule function champ_epouvantails:retirer/5 10t replace
execute in minecraft:overworld run fill -224 250 8 -210 256 31 air replace #champ_epouvantails:cultures strict
execute in minecraft:overworld run place template champ_epouvantails:origine/m7_0 -224 252 8
execute in minecraft:overworld run place template champ_epouvantails:origine/m7_0 -224 252 8
schedule function champ_epouvantails:retirer/6 3t replace
