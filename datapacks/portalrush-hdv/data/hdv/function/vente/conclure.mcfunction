function hdv:marche/type
scoreboard players add #offres hdv.id 1
execute store result storage hdv:tmp a.t int 1 run scoreboard players get #t hdv.var
execute store result storage hdv:tmp a.l int 1 run scoreboard players get #lot hdv.var
execute store result storage hdv:tmp a.p int 1 run scoreboard players get #prix hdv.var
execute store result storage hdv:tmp a.o int 1 run scoreboard players get #offres hdv.id
scoreboard players operation #x hdv.var = #offres hdv.id
scoreboard players add #x hdv.var 500000000
execute store result storage hdv:tmp a.z int 1 run scoreboard players get #x hdv.var
function hdv:joueur/nommer
# L'objet quitte l'inventaire avant d'entrer au marché.
function hdv:vente/prendre with storage hdv:tmp a
execute if score #pris hdv.var matches 0 run return 0
function hdv:vente/ranger with storage hdv:tmp a
