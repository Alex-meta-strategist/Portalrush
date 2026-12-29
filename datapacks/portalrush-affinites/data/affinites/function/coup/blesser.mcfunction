# Donne sa nouvelle vie au corps. Un coup fatal passe par les vrais dégâts, pour que la mort et le butin suivent.
execute if score #vie affinites.var matches ..0 run return run damage @s 100000 affinites:element by @p[tag=affinites.frappeur]
execute store result storage affinites:tmp vie float 0.01 run scoreboard players get #vie affinites.var
data modify entity @s Health set from storage affinites:tmp vie
