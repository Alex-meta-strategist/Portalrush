scoreboard players add #t coffres.var 1
execute if score #t coffres.var matches ..9 run return 0
scoreboard players set #t coffres.var 0
execute unless data storage donjons:etat actifs[0] run return 0
execute store result score #niveau coffres.var run difficulty
data modify storage coffres:t l set from storage donjons:etat actifs
function coffres:copie
