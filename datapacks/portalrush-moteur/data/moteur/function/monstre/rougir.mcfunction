execute if score @s moteur.rouge matches 0 on passengers run data modify entity @s item.components."minecraft:custom_model_data" set value {colors:[16739179]}
scoreboard players set @s moteur.rouge 1
scoreboard players operation @s moteur.rouge_fin = #t moteur.var
scoreboard players operation @s moteur.rouge_fin += #6 moteur.var
function #moteur:crier
