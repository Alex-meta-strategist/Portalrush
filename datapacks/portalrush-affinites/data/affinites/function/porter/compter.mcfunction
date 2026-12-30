# Additionne les points des armures portées et de l'arme en main.
scoreboard players set #nether affinites.var 0
scoreboard players set #end affinites.var 0
scoreboard players set #sift affinites.var 0
scoreboard players set #sculk affinites.var 0
execute if items entity @s armor.head *[minecraft:custom_data~{affinites:{}}] run function affinites:porter/piece {ou:"equipment.head"}
execute if items entity @s armor.chest *[minecraft:custom_data~{affinites:{}}] run function affinites:porter/piece {ou:"equipment.chest"}
execute if items entity @s armor.legs *[minecraft:custom_data~{affinites:{}}] run function affinites:porter/piece {ou:"equipment.legs"}
execute if items entity @s armor.feet *[minecraft:custom_data~{affinites:{}}] run function affinites:porter/piece {ou:"equipment.feet"}
# une armure tenue en main ne compte pas
execute if items entity @s weapon.mainhand *[minecraft:custom_data~{affinites:{}},!minecraft:equippable] run function affinites:porter/piece {ou:"SelectedItem"}
