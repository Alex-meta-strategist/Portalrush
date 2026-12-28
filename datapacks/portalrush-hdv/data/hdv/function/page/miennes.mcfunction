data modify storage hdv:tmp d set from storage hdv:modeles miennes
function hdv:page/entete
function hdv:page/nb_ventes
function hdv:page/miennes_nb
scoreboard players operation #p hdv.var = @s hdv.gagne
function hdv:texte/nombre
function hdv:page/miennes_gain with storage hdv:tmp z
data modify storage hdv:tmp l set value []
function hdv:page/miennes_lire with storage hdv:tmp a
execute store result score #n hdv.var run data get storage hdv:tmp l
function hdv:page/feuilleter
execute if score #pages hdv.var matches 2.. run function hdv:page/miennes_pied with storage hdv:tmp a
execute store result storage hdv:tmp a.n int 1 run scoreboard players get #i hdv.var
data modify storage hdv:tmp a.b set value 1
data modify storage hdv:tmp a.d set value 2
function hdv:page/miennes_ligne with storage hdv:tmp a
scoreboard players add #i hdv.var 1
execute store result storage hdv:tmp a.n int 1 run scoreboard players get #i hdv.var
data modify storage hdv:tmp a.b set value 4
data modify storage hdv:tmp a.d set value 5
function hdv:page/miennes_ligne with storage hdv:tmp a
scoreboard players add #i hdv.var 1
execute store result storage hdv:tmp a.n int 1 run scoreboard players get #i hdv.var
data modify storage hdv:tmp a.b set value 7
data modify storage hdv:tmp a.d set value 8
function hdv:page/miennes_ligne with storage hdv:tmp a
scoreboard players add #i hdv.var 1
execute store result storage hdv:tmp a.n int 1 run scoreboard players get #i hdv.var
data modify storage hdv:tmp a.b set value 10
data modify storage hdv:tmp a.d set value 11
function hdv:page/miennes_ligne with storage hdv:tmp a
scoreboard players add #i hdv.var 1
execute store result storage hdv:tmp a.n int 1 run scoreboard players get #i hdv.var
data modify storage hdv:tmp a.b set value 13
data modify storage hdv:tmp a.d set value 14
function hdv:page/miennes_ligne with storage hdv:tmp a
scoreboard players add #i hdv.var 1
execute store result storage hdv:tmp a.n int 1 run scoreboard players get #i hdv.var
data modify storage hdv:tmp a.b set value 16
data modify storage hdv:tmp a.d set value 17
function hdv:page/miennes_ligne with storage hdv:tmp a
scoreboard players add #i hdv.var 1
execute if score #n hdv.var matches 0 run data modify storage hdv:tmp d.actions[1].label set value {"text":"","font":"hdv:ui","color":"white","shadow_color":0,"extra":["",{"text":"Tu ne vends rien pour le moment.","color":"#8A6A58"},""]}
function hdv:montrer with storage hdv:tmp
