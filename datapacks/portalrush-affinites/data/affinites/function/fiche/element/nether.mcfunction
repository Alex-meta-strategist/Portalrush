scoreboard players operation #p affinites.var = @s affinites.nether
function affinites:fiche/calculer
execute store result storage affinites:fiche d[0] float 1 run scoreboard players get #barre affinites.var
execute store result storage affinites:fiche d[1] float 1 run scoreboard players get #vi affinites.var
execute store result storage affinites:fiche d[2] float 1 run scoreboard players get #vt affinites.var
execute store result storage affinites:fiche d[3] float 1 run scoreboard players get #vu affinites.var
execute store result storage affinites:fiche d[4] float 1 run scoreboard players get #pa affinites.var
execute store result storage affinites:fiche d[5] float 1 run scoreboard players get #pb affinites.var
execute store result storage affinites:fiche d[6] float 1 run scoreboard players get #pc affinites.var
execute store result storage affinites:fiche d[7] float 1 run scoreboard players get #da affinites.var
execute store result storage affinites:fiche d[8] float 1 run scoreboard players get #db affinites.var
execute store result storage affinites:fiche d[9] float 1 run scoreboard players get #dc affinites.var
execute store result storage affinites:fiche o.p int 1 run scoreboard players get #p affinites.var
execute store result storage affinites:fiche o.vi int 1 run scoreboard players get #vi affinites.var
execute store result storage affinites:fiche o.vt int 1 run scoreboard players get #vt affinites.var
execute store result storage affinites:fiche o.vu int 1 run scoreboard players get #vu affinites.var
execute store result storage affinites:fiche o.g int 1 run scoreboard players get #g affinites.var
function affinites:fiche/element/nether_ligne with storage affinites:fiche o
