# Un joueur : a-t-il changé d'équipement ?
# une arme trouvée avant les affinités reçoit ses points ici
execute if items entity @s weapon.mainhand *[minecraft:custom_data,!minecraft:custom_data~{affinites:{}}] run function #affinites:ancienne_arme
# une armure des îles trouvée avant le bonus des armures est tirée ici, une seule fois
execute if items entity @s armor.head *[minecraft:custom_data~{affinites:{}},!minecraft:custom_data~{affinites_tire:1b}] run function affinites:bonus/armure {ou:"armor.head"}
execute if items entity @s armor.chest *[minecraft:custom_data~{affinites:{}},!minecraft:custom_data~{affinites_tire:1b}] run function affinites:bonus/armure {ou:"armor.chest"}
execute if items entity @s armor.legs *[minecraft:custom_data~{affinites:{}},!minecraft:custom_data~{affinites_tire:1b}] run function affinites:bonus/armure {ou:"armor.legs"}
execute if items entity @s armor.feet *[minecraft:custom_data~{affinites:{}},!minecraft:custom_data~{affinites_tire:1b}] run function affinites:bonus/armure {ou:"armor.feet"}
function affinites:porter/compter
scoreboard players set #change affinites.var 0
execute unless score #nether affinites.var = @s affinites.nether run scoreboard players set #change affinites.var 1
execute unless score #end affinites.var = @s affinites.end run scoreboard players set #change affinites.var 1
execute unless score #sift affinites.var = @s affinites.sift run scoreboard players set #change affinites.var 1
execute unless score #sculk affinites.var = @s affinites.sculk run scoreboard players set #change affinites.var 1
execute if score #change affinites.var matches 1 run function affinites:porter/noter
execute unless items entity @s inventory.8 *[minecraft:custom_data~{affinites_fiche:1b}] run return run function affinites:fiche/ranger
execute if score #change affinites.var matches 1 run function affinites:fiche/ecrire
