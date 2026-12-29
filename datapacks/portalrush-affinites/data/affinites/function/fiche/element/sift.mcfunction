scoreboard players operation #p affinites.var = @s affinites.sift
function affinites:fiche/calculer
execute store result storage affinites:fiche d[20] float 1 run scoreboard players get #barre affinites.var
execute store result storage affinites:fiche d[21] float 1 run scoreboard players get #vi affinites.var
execute store result storage affinites:fiche d[22] float 1 run scoreboard players get #vt affinites.var
execute store result storage affinites:fiche d[23] float 1 run scoreboard players get #vu affinites.var
execute store result storage affinites:fiche d[24] float 1 run scoreboard players get #pa affinites.var
execute store result storage affinites:fiche d[25] float 1 run scoreboard players get #pb affinites.var
execute store result storage affinites:fiche d[26] float 1 run scoreboard players get #pc affinites.var
execute store result storage affinites:fiche d[27] float 1 run scoreboard players get #da affinites.var
execute store result storage affinites:fiche d[28] float 1 run scoreboard players get #db affinites.var
execute store result storage affinites:fiche d[29] float 1 run scoreboard players get #dc affinites.var
execute store result storage affinites:fiche o.p int 1 run scoreboard players get #p affinites.var
execute store result storage affinites:fiche o.vi int 1 run scoreboard players get #vi affinites.var
execute store result storage affinites:fiche o.vt int 1 run scoreboard players get #vt affinites.var
execute store result storage affinites:fiche o.vu int 1 run scoreboard players get #vu affinites.var
execute store result storage affinites:fiche o.g int 1 run scoreboard players get #g affinites.var
function affinites:fiche/element/sift_ligne with storage affinites:fiche o
