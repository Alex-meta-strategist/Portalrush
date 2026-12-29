execute in minecraft:overworld run forceload add -257 -1 -257 -1
execute in minecraft:overworld unless loaded -257 260 -1 run return run schedule function champ_epouvantails:retirer/1 10t replace
execute in minecraft:overworld run fill -257 250 -1 -257 256 -1 air replace #champ_epouvantails:cultures strict
execute in minecraft:overworld run place template champ_epouvantails:origine/m9_m1 -257 253 -1
execute in minecraft:overworld run place template champ_epouvantails:origine/m9_m1 -257 253 -1
schedule function champ_epouvantails:retirer/2 3t replace
