scoreboard players operation #c ext.var = @s ext
scoreboard players set @s ext 0
execute unless score #c ext.var matches 1..4 run return run dialog clear @s
# Trop loin de la table : la fenêtre ne sert plus.
scoreboard players set #pres ext.var 0
execute in minecraft:overworld positioned -10.500 300.0 173.500 if entity @s[distance=..8] run scoreboard players set #pres ext.var 1
execute if score #pres ext.var matches 0 run return run dialog clear @s
scoreboard players enable @s ext
function extracteur:table/lire
execute if score #tenu ext.var matches 0 run return run function extracteur:table/page
execute if score #niveau ext.var matches 3.. run return run function extracteur:table/page
execute if score #c ext.var matches 1 run return run function extracteur:table/sertir/nether
execute if score #c ext.var matches 2 run return run function extracteur:table/sertir/end
execute if score #c ext.var matches 3 run return run function extracteur:table/sertir/sift
execute if score #c ext.var matches 4 run return run function extracteur:table/sertir/sculk
