# La formule de League of Legends : #resistance donne #facteur (x 1000). 0 donne 1000, 100 donne 500, -100 donne 1500.
scoreboard players operation #diviseur affinites.var = #resistance affinites.var
execute if score #resistance affinites.var matches ..-1 run scoreboard players operation #diviseur affinites.var *= #-1 affinites.var
scoreboard players operation #diviseur affinites.var += #100 affinites.var
scoreboard players operation #facteur affinites.var = #100000 affinites.var
scoreboard players operation #facteur affinites.var /= #diviseur affinites.var
execute if score #resistance affinites.var matches 0.. run return 0
scoreboard players operation #facteur affinites.var *= #-1 affinites.var
scoreboard players add #facteur affinites.var 2000
