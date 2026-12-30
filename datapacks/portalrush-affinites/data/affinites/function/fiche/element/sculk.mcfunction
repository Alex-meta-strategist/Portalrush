scoreboard players operation #p affinites.var = @s affinites.sculk
function affinites:fiche/calculer
execute store result storage affinites:fiche d[30] float 1 run scoreboard players get #barre affinites.var
execute store result storage affinites:fiche d[31] float 1 run scoreboard players get #vi affinites.var
execute store result storage affinites:fiche d[32] float 1 run scoreboard players get #vt affinites.var
execute store result storage affinites:fiche d[33] float 1 run scoreboard players get #vu affinites.var
execute store result storage affinites:fiche d[34] float 1 run scoreboard players get #pa affinites.var
execute store result storage affinites:fiche d[35] float 1 run scoreboard players get #pb affinites.var
execute store result storage affinites:fiche d[36] float 1 run scoreboard players get #pc affinites.var
execute store result storage affinites:fiche d[37] float 1 run scoreboard players get #da affinites.var
execute store result storage affinites:fiche d[38] float 1 run scoreboard players get #db affinites.var
execute store result storage affinites:fiche d[39] float 1 run scoreboard players get #dc affinites.var
execute store result storage affinites:fiche o.p int 1 run scoreboard players get #p affinites.var
execute store result storage affinites:fiche o.vi int 1 run scoreboard players get #vi affinites.var
execute store result storage affinites:fiche o.vt int 1 run scoreboard players get #vt affinites.var
execute store result storage affinites:fiche o.vu int 1 run scoreboard players get #vu affinites.var
execute store result storage affinites:fiche o.g int 1 run scoreboard players get #g affinites.var
function affinites:fiche/element/sculk_ligne with storage affinites:fiche o
