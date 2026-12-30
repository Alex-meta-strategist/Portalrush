scoreboard players set @s carnaval.n 0
execute store result score @s carnaval.n run clear @s minecraft:stick[minecraft:custom_data~{carnaval_marotte:1b}] 0
execute if score @s carnaval.marotte matches 1 unless score @s carnaval.n matches 1 run function carnaval:marotte/rendre
execute unless score @s carnaval.marotte matches 1 if score @s carnaval.n matches 1.. run clear @s minecraft:stick[minecraft:custom_data~{carnaval_marotte:1b}]
execute unless score @s carnaval.sourit matches 1.. if items entity @s container.* minecraft:stick[minecraft:custom_data~{carnaval_marotte:1b},minecraft:custom_model_data] run function carnaval:marotte/calme
execute if score @s carnaval.marotte matches 1 if score @s affinites.sift >= #seuil carnaval.var run return run function carnaval:marotte/bonus
execute if score @s carnaval.bonus matches 1 run function carnaval:marotte/dort
