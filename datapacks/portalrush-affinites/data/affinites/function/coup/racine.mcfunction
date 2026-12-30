# Exécutée par la racine du monstre. Dégâts du coup = vie d'avant - vie de maintenant.
scoreboard players operation #base affinites.var = @s moteur.vie
# deux coups de suite : la vie d'avant est celle d'après le premier
scoreboard players operation #recent affinites.var = #t affinites.var
scoreboard players remove #recent affinites.var 2
execute if score @s affinites.instant >= #recent affinites.var run scoreboard players operation #base affinites.var = @s affinites.vie
scoreboard players operation #base affinites.var -= #vie affinites.var
execute if score #base affinites.var matches ..0 run return 0
scoreboard players operation #m_nether affinites.var = @s affinites.nether
scoreboard players operation #m_end affinites.var = @s affinites.end
scoreboard players operation #m_sift affinites.var = @s affinites.sift
scoreboard players operation #m_sculk affinites.var = @s affinites.sculk
function affinites:coup/calculer
# la part physique passe par l'armure du monstre. On repart de sa vie d'avant le coup
scoreboard players operation #resistance affinites.var = @s affinites.armure
function affinites:formule
scoreboard players operation #vie affinites.var += #base affinites.var
scoreboard players operation #d affinites.var = #base affinites.var
# un arc ou une arbalète frappe sans risque : 7 dixièmes de ses dégâts
scoreboard players set #arc affinites.var 0
execute as @p[tag=affinites.frappeur] if items entity @s weapon.mainhand minecraft:bow run scoreboard players set #arc affinites.var 1
execute as @p[tag=affinites.frappeur] if items entity @s weapon.mainhand minecraft:crossbow run scoreboard players set #arc affinites.var 1
execute if score #arc affinites.var matches 1 run scoreboard players set #sur_dix affinites.var 7
execute if score #arc affinites.var matches 1 run scoreboard players operation #d affinites.var *= #sur_dix affinites.var
execute if score #arc affinites.var matches 1 run scoreboard players operation #d affinites.var /= #10 affinites.var
scoreboard players operation #d affinites.var *= #facteur affinites.var
scoreboard players operation #d affinites.var /= #1000 affinites.var
scoreboard players operation #vie affinites.var -= #d affinites.var
scoreboard players operation #vie affinites.var -= #bonus affinites.var
scoreboard players operation @s affinites.vie = #vie affinites.var
scoreboard players operation @s affinites.instant = #t affinites.var
execute if score #bonus affinites.var matches 1.. positioned ~ ~.1 ~ run function affinites:coup/montrer
execute on vehicle run function affinites:coup/blesser
