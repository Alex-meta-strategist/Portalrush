# Un bouton de la fenêtre vient d'être pressé. Il faut être devant le marchand : la commande /trigger ne suffit pas.
scoreboard players operation #c hdv.var = @s hdv
scoreboard players set @s hdv 0
scoreboard players set #m hdv.var 0
execute unless entity @e[type=minecraft:interaction,tag=hdv.comptoir,distance=..12] run return run function hdv:trop_loin
function hdv:activer
function hdv:discret/couper
execute if score #c hdv.var matches 1 run return run function hdv:page/achat_accueil
execute if score #c hdv.var matches 2 run return run function hdv:page/vente
execute if score #c hdv.var matches 3 run return run function hdv:page/miennes_accueil
execute if score #c hdv.var matches 4 run return run function hdv:page/achat_suite
execute if score #c hdv.var matches 5 run return run function hdv:page/miennes_suite
execute if score #c hdv.var matches 9 run return run function hdv:fermer
execute if score #c hdv.var matches 21 run return run function hdv:achat/choisir {l:1}
execute if score #c hdv.var matches 22 run return run function hdv:achat/choisir {l:10}
execute if score #c hdv.var matches 23 run return run function hdv:achat/choisir {l:64}
execute if score #c hdv.var matches 30 run return run function hdv:achat/conclure
execute if score #c hdv.var matches 10..16 run return run function hdv:page/categorie
execute if score #c hdv.var matches 100..135 run return run function hdv:vente/choisir
execute if score #c hdv.var matches 1000000..499999999 run return run function hdv:page/type
execute if score #c hdv.var matches 500000000.. run function hdv:retrait/demander
