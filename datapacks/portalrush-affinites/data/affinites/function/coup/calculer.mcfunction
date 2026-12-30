# #base (dégâts x 100), #<element> (points du joueur) et #m_<element> (points du monstre) donnent #bonus.
scoreboard players set #bonus affinites.var 0
scoreboard players set #plus_fort affinites.var 0
scoreboard players set #montre affinites.var -1
scoreboard players set #effet affinites.var 1000
execute if score #base affinites.var matches ..0 run return 0
execute if score #nether affinites.var matches 1.. run function affinites:coup/element/nether
execute if score #end affinites.var matches 1.. run function affinites:coup/element/end
execute if score #sift affinites.var matches 1.. run function affinites:coup/element/sift
execute if score #sculk affinites.var matches 1.. run function affinites:coup/element/sculk
