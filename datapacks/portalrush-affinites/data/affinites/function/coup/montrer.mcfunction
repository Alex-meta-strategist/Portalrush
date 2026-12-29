# Un chiffre de la couleur de l'élément s'envole. Gros : le monstre craint cet élément. Petit : il lui résiste.
# arrondi au-dessus, pour ne jamais montrer 0
scoreboard players operation #n affinites.var = #bonus affinites.var
scoreboard players add #n affinites.var 99
scoreboard players operation #n affinites.var /= #100 affinites.var
execute store result storage affinites:tmp c.n int 1 run scoreboard players get #n affinites.var
data modify storage affinites:tmp c.s set value "0.9f"
data modify storage affinites:tmp c.fin set value ""
execute if score #effet affinites.var matches 1100.. run data modify storage affinites:tmp c.s set value "1.35f"
execute if score #effet affinites.var matches 1100.. run data modify storage affinites:tmp c.fin set value " !"
execute if score #effet affinites.var matches ..900 run data modify storage affinites:tmp c.s set value "0.65f"
execute if score #montre affinites.var matches 0 run function affinites:coup/effet/nether
execute if score #montre affinites.var matches 1 run function affinites:coup/effet/end
execute if score #montre affinites.var matches 2 run function affinites:coup/effet/sift
execute if score #montre affinites.var matches 3 run function affinites:coup/effet/sculk
function affinites:coup/chiffre with storage affinites:tmp c
