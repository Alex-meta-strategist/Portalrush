data remove storage hdv:tmp b
$data modify storage hdv:tmp b set from entity @s Inventory[{Slot:$(s)b}]
execute if data storage hdv:tmp b.components."minecraft:custom_data"{affinites_fiche:1b} run data remove storage hdv:tmp b
execute if data storage hdv:tmp b.components."minecraft:custom_data"{carnaval_marotte:1b} run data remove storage hdv:tmp b
execute if data storage hdv:tmp b.components."minecraft:custom_data"{iles_poche:1b} run data remove storage hdv:tmp b
