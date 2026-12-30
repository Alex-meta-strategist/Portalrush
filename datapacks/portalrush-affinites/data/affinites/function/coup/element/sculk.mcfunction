# Sculk : faible contre le Sculk, fort contre le Nether.
# résistance du monstre à cet élément, négative s'il le craint
scoreboard players operation #resistance affinites.var = #m_sculk affinites.var
scoreboard players operation #resistance affinites.var -= #m_nether affinites.var
function affinites:formule
scoreboard players operation #d affinites.var = #base affinites.var
scoreboard players operation #d affinites.var *= #sculk affinites.var
scoreboard players operation #d affinites.var /= #100 affinites.var
scoreboard players operation #d affinites.var *= #50 affinites.var
scoreboard players operation #d affinites.var /= #100 affinites.var
scoreboard players operation #d affinites.var *= #facteur affinites.var
scoreboard players operation #d affinites.var /= #1000 affinites.var
scoreboard players operation #bonus affinites.var += #d affinites.var
# l'élément qui a fait le plus de dégâts donne sa couleur au chiffre
execute if score #d affinites.var <= #plus_fort affinites.var run return 0
scoreboard players operation #plus_fort affinites.var = #d affinites.var
scoreboard players set #montre affinites.var 3
scoreboard players operation #effet affinites.var = #facteur affinites.var
