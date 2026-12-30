scoreboard players set #rendu ext.var 1
give @s minecraft:carrot_on_a_stick[minecraft:item_model="extracteur:extracteur",minecraft:item_name={"text":"Extracteur","color":"#E8B060"},minecraft:lore=[{"text":"Clic droit sur ton île personnelle : le lancer.","color":"#D8DDE6","italic":false},{"text":"Il s'installe là où il tombe.","color":"#D8DDE6","italic":false},{"text":"Change l'équipement à affinités en cristaux.","color":"#D8DDE6","italic":false}],minecraft:custom_data={extracteur:1b},minecraft:max_stack_size=1,minecraft:rarity="epic",minecraft:unbreakable={},minecraft:tooltip_display={"hidden_components":["minecraft:unbreakable"]}]
execute if score #serre ext.var matches 1 run title @s actionbar {"text":"Pas assez de place : il faut 3 cases libres côte à côte","color":"#FF9080"}
execute if score #serre ext.var matches 0 run title @s actionbar {"text":"Ton extracteur t'est revenu","color":"#FFD76A"}
playsound minecraft:block.note_block.bass master @s ~ ~ ~ 0.7 0.7
