# Un bouton gardé enfoncé clique sans arrêt : seul le premier clic compte.
scoreboard players operation #ecart ext.var = #h ext.var
scoreboard players operation #ecart ext.var -= @s ext.vu
scoreboard players operation @s ext.vu = #h ext.var
execute if score #ecart ext.var matches 0..9 run return 0
execute unless score @s skycoins >= #prix ext.var run return run function extracteur:pnj/sans_argent
execute if entity @s[tag=ext.pret] if score @s ext.fin >= #h ext.var run return run function extracteur:pnj/payer
tag @s add ext.pret
scoreboard players operation @s ext.fin = #h ext.var
scoreboard players add @s ext.fin 300
tellraw @s ["",{"text":"Facette : ","color":"#C58BFF","bold":true},{"text":"Mon extracteur change l'équipement à affinités en cristaux. Lance-le sur ton île personnelle, il s'installe tout seul. Il coûte ","color":"#D8DDE6"},{"text":"10 000 Skycoins","color":"#FFD76A"},{"text":". Clique encore une fois sur moi pour l'acheter.","color":"#D8DDE6"}]
playsound minecraft:entity.villager.yes master @s ~ ~ ~ 1 1.2
