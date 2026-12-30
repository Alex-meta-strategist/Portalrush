# #p (points) donne les chiffres à afficher.
# temps de vie : 1 + p / 100, écrit #vi,#vt#vu
scoreboard players operation #n affinites.var = #p affinites.var
execute if score #n affinites.var matches 900.. run scoreboard players set #n affinites.var 899
scoreboard players operation #vi affinites.var = #n affinites.var
scoreboard players operation #vi affinites.var /= #100 affinites.var
scoreboard players add #vi affinites.var 1
scoreboard players operation #vu affinites.var = #n affinites.var
scoreboard players operation #vu affinites.var %= #10 affinites.var
scoreboard players operation #vt affinites.var = #n affinites.var
scoreboard players operation #vt affinites.var /= #10 affinites.var
scoreboard players operation #vt affinites.var %= #10 affinites.var
# points, rangés à gauche : #pa #pb #pc
scoreboard players operation #n affinites.var = #p affinites.var
execute if score #n affinites.var matches 1000.. run scoreboard players set #n affinites.var 999
scoreboard players set #pa affinites.var -1
scoreboard players set #pb affinites.var -1
scoreboard players set #pc affinites.var -1
function affinites:fiche/calculer_colonnes
# dégâts en plus, avec le signe + (10) : #da #db #dc
scoreboard players operation #g affinites.var = #p affinites.var
scoreboard players operation #g affinites.var *= #50 affinites.var
scoreboard players operation #g affinites.var /= #100 affinites.var
scoreboard players set #da affinites.var 10
scoreboard players set #db affinites.var 10
scoreboard players operation #dc affinites.var = #g affinites.var
scoreboard players operation #dc affinites.var %= #10 affinites.var
execute if score #g affinites.var matches ..9 run scoreboard players set #da affinites.var -1
scoreboard players operation #n affinites.var = #g affinites.var
scoreboard players operation #n affinites.var /= #10 affinites.var
scoreboard players operation #n affinites.var %= #10 affinites.var
execute if score #g affinites.var matches 10.. run scoreboard players operation #db affinites.var = #n affinites.var
scoreboard players operation #n affinites.var = #g affinites.var
scoreboard players operation #n affinites.var /= #100 affinites.var
scoreboard players operation #n affinites.var %= #10 affinites.var
execute if score #g affinites.var matches 100.. run scoreboard players operation #da affinites.var = #n affinites.var
# barre : part de dégâts bloquée, p / (100 + p), sur 36 pixels
scoreboard players operation #barre affinites.var = #p affinites.var
scoreboard players set #n affinites.var 36
scoreboard players operation #barre affinites.var *= #n affinites.var
scoreboard players operation #n affinites.var = #p affinites.var
scoreboard players operation #n affinites.var += #100 affinites.var
scoreboard players operation #barre affinites.var /= #n affinites.var
