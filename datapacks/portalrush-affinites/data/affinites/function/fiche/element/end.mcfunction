scoreboard players operation #p affinites.var = @s affinites.end
function affinites:fiche/calculer
execute store result storage affinites:fiche d[10] float 1 run scoreboard players get #barre affinites.var
execute store result storage affinites:fiche d[11] float 1 run scoreboard players get #vi affinites.var
execute store result storage affinites:fiche d[12] float 1 run scoreboard players get #vt affinites.var
execute store result storage affinites:fiche d[13] float 1 run scoreboard players get #vu affinites.var
execute store result storage affinites:fiche d[14] float 1 run scoreboard players get #pa affinites.var
execute store result storage affinites:fiche d[15] float 1 run scoreboard players get #pb affinites.var
execute store result storage affinites:fiche d[16] float 1 run scoreboard players get #pc affinites.var
execute store result storage affinites:fiche d[17] float 1 run scoreboard players get #da affinites.var
execute store result storage affinites:fiche d[18] float 1 run scoreboard players get #db affinites.var
execute store result storage affinites:fiche d[19] float 1 run scoreboard players get #dc affinites.var
execute store result storage affinites:fiche o.p int 1 run scoreboard players get #p affinites.var
execute store result storage affinites:fiche o.vi int 1 run scoreboard players get #vi affinites.var
execute store result storage affinites:fiche o.vt int 1 run scoreboard players get #vt affinites.var
execute store result storage affinites:fiche o.vu int 1 run scoreboard players get #vu affinites.var
execute store result storage affinites:fiche o.g int 1 run scoreboard players get #g affinites.var
function affinites:fiche/element/end_ligne with storage affinites:fiche o
