# Une créature ordinaire de Minecraft : son affinité dépend de son monde d'origine.
scoreboard players set #moi affinites.var 0
execute on attacker if entity @s[tag=affinites.frappeur] run scoreboard players set #moi affinites.var 1
execute if score #moi affinites.var matches 0 run return 0
tag @s remove affinites.touchee
execute store result score #vie affinites.var run data get entity @s Health 100
execute if score #vie affinites.var matches ..0 run return 0
scoreboard players operation #base affinites.var = #frappe affinites.var
scoreboard players set #10 affinites.var 10
scoreboard players operation #base affinites.var *= #10 affinites.var
scoreboard players set #m_nether affinites.var 0
execute if entity @s[type=#affinites:creatures/nether] run scoreboard players set #m_nether affinites.var 25
scoreboard players set #m_end affinites.var 0
execute if entity @s[type=#affinites:creatures/end] run scoreboard players set #m_end affinites.var 25
scoreboard players set #m_sift affinites.var 0
execute if entity @s[type=#affinites:creatures/sift] run scoreboard players set #m_sift affinites.var 25
scoreboard players set #m_sculk affinites.var 0
execute if entity @s[type=#affinites:creatures/sculk] run scoreboard players set #m_sculk affinites.var 25
function affinites:coup/calculer
scoreboard players operation #vie affinites.var -= #bonus affinites.var
execute if score #bonus affinites.var matches ..0 run return 0
execute positioned ~ ~1.9 ~ run function affinites:coup/montrer
function affinites:coup/blesser
