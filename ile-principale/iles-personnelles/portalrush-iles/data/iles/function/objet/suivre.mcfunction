# Toujours une seule, toujours au 9e emplacement.
scoreboard players set @s iles.n 0
execute store result score @s iles.n run clear @s minecraft:carrot_on_a_stick[minecraft:custom_data~{iles_poche:1b}] 0
execute if score @s iles.n matches 1 if items entity @s hotbar.8 minecraft:carrot_on_a_stick[minecraft:custom_data~{iles_poche:1b}] run return 0
execute if data entity @s {Health:0.0f} run return 0
execute if score @s iles.n matches 1.. run clear @s minecraft:carrot_on_a_stick[minecraft:custom_data~{iles_poche:1b}]
scoreboard players set #place iles.var 1
execute if items entity @s hotbar.8 * run function iles:objet/pousser
execute if score #place iles.var matches 0 run return run title @s actionbar {"text":"Libère une case : ton Île de poche attend sa place","color":"#FFD76A"}
item replace entity @s hotbar.8 with minecraft:carrot_on_a_stick[minecraft:item_model="iles:ile_de_poche",minecraft:max_stack_size=1,minecraft:custom_data={iles_poche:1b},minecraft:rarity="rare",minecraft:custom_name={"text":"Île de poche","color":"#9BE070","bold":true,"italic":false},minecraft:lore=[{"text":"Clic droit : gérer mon île, y aller, revenir.","color":"#D8DDE6","italic":false},{"text":"Liée à toi. Ne marche pas dans un donjon.","color":"#9AA3B2","italic":false}],minecraft:enchantments={"minecraft:vanishing_curse":1},minecraft:enchantment_glint_override=false,minecraft:unbreakable={},minecraft:tooltip_display={"hidden_components":["minecraft:enchantments","minecraft:unbreakable"]}]
