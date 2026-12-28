data modify storage hdv:tmp d set from storage hdv:modeles achat
function hdv:page/entete
execute if score @s hdv.cat matches 1 run data modify storage hdv:tmp d.actions[0].label.extra[0] set value ""
execute if score @s hdv.cat matches 2 run data modify storage hdv:tmp d.actions[3].label.extra[0] set value ""
execute if score @s hdv.cat matches 3 run data modify storage hdv:tmp d.actions[6].label.extra[0] set value ""
execute if score @s hdv.cat matches 4 run data modify storage hdv:tmp d.actions[9].label.extra[0] set value ""
execute if score @s hdv.cat matches 5 run data modify storage hdv:tmp d.actions[12].label.extra[0] set value ""
execute if score @s hdv.cat matches 6 run data modify storage hdv:tmp d.actions[15].label.extra[0] set value ""
data modify storage hdv:tmp l set value []
execute if score @s hdv.cat matches 0 run data modify storage hdv:tmp l set from storage hdv:marche types
execute if score @s hdv.cat matches 1 run data modify storage hdv:tmp l append from storage hdv:marche types[{c:1}]
execute if score @s hdv.cat matches 2 run data modify storage hdv:tmp l append from storage hdv:marche types[{c:2}]
execute if score @s hdv.cat matches 3 run data modify storage hdv:tmp l append from storage hdv:marche types[{c:3}]
execute if score @s hdv.cat matches 4 run data modify storage hdv:tmp l append from storage hdv:marche types[{c:4}]
execute if score @s hdv.cat matches 5 run data modify storage hdv:tmp l append from storage hdv:marche types[{c:5}]
execute if score @s hdv.cat matches 6 run data modify storage hdv:tmp l append from storage hdv:marche types[{c:6}]
execute store result score #n hdv.var run data get storage hdv:tmp l
function hdv:page/feuilleter
execute if score #pages hdv.var matches 2.. run function hdv:page/achat_pied with storage hdv:tmp a
execute store result storage hdv:tmp a.n int 1 run scoreboard players get #i hdv.var
data modify storage hdv:tmp a.b set value 1
function hdv:page/achat_ligne with storage hdv:tmp a
scoreboard players add #i hdv.var 1
execute store result storage hdv:tmp a.n int 1 run scoreboard players get #i hdv.var
data modify storage hdv:tmp a.b set value 4
function hdv:page/achat_ligne with storage hdv:tmp a
scoreboard players add #i hdv.var 1
execute store result storage hdv:tmp a.n int 1 run scoreboard players get #i hdv.var
data modify storage hdv:tmp a.b set value 7
function hdv:page/achat_ligne with storage hdv:tmp a
scoreboard players add #i hdv.var 1
execute store result storage hdv:tmp a.n int 1 run scoreboard players get #i hdv.var
data modify storage hdv:tmp a.b set value 10
function hdv:page/achat_ligne with storage hdv:tmp a
scoreboard players add #i hdv.var 1
execute store result storage hdv:tmp a.n int 1 run scoreboard players get #i hdv.var
data modify storage hdv:tmp a.b set value 13
function hdv:page/achat_ligne with storage hdv:tmp a
scoreboard players add #i hdv.var 1
execute store result storage hdv:tmp a.n int 1 run scoreboard players get #i hdv.var
data modify storage hdv:tmp a.b set value 16
function hdv:page/achat_ligne with storage hdv:tmp a
scoreboard players add #i hdv.var 1
execute if score #n hdv.var matches 0 run data modify storage hdv:tmp d.actions[1].label set value {"text":"","font":"hdv:ui","color":"white","shadow_color":0,"extra":["",{"text":"Rien à vendre ici pour le moment.","color":"#8A6A58"},""]}
execute if score @s hdv.type matches 1.. run function hdv:page/lots
function hdv:montrer with storage hdv:tmp
