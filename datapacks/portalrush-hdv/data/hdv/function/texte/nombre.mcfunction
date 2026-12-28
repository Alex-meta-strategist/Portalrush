# Entrée : #p. Sortie dans hdv:tmp z : p (le nombre), g (de quoi l'aligner à droite sur 60), gp (les deux).
scoreboard players operation #t0 hdv.var = #p hdv.var
data modify storage hdv:tmp z set value {a:0,b:0,c:0,e:0,yb:"",yc:"",ye:"",p:"0",g:""}
scoreboard players operation #t1 hdv.var = #t0 hdv.var
scoreboard players operation #t1 hdv.var %= #1000 hdv.var
execute store result storage hdv:tmp z.e int 1 run scoreboard players get #t1 hdv.var
execute if score #t1 hdv.var matches ..9 run data modify storage hdv:tmp z.ye set value "00"
execute if score #t1 hdv.var matches 10..99 run data modify storage hdv:tmp z.ye set value "0"
scoreboard players operation #t0 hdv.var /= #1000 hdv.var
scoreboard players operation #t1 hdv.var = #t0 hdv.var
scoreboard players operation #t1 hdv.var %= #1000 hdv.var
execute store result storage hdv:tmp z.c int 1 run scoreboard players get #t1 hdv.var
execute if score #t1 hdv.var matches ..9 run data modify storage hdv:tmp z.yc set value "00"
execute if score #t1 hdv.var matches 10..99 run data modify storage hdv:tmp z.yc set value "0"
scoreboard players operation #t0 hdv.var /= #1000 hdv.var
scoreboard players operation #t1 hdv.var = #t0 hdv.var
scoreboard players operation #t1 hdv.var %= #1000 hdv.var
execute store result storage hdv:tmp z.b int 1 run scoreboard players get #t1 hdv.var
execute if score #t1 hdv.var matches ..9 run data modify storage hdv:tmp z.yb set value "00"
execute if score #t1 hdv.var matches 10..99 run data modify storage hdv:tmp z.yb set value "0"
scoreboard players operation #t0 hdv.var /= #1000 hdv.var
scoreboard players operation #t1 hdv.var = #t0 hdv.var
scoreboard players operation #t1 hdv.var %= #1000 hdv.var
execute store result storage hdv:tmp z.a int 1 run scoreboard players get #t1 hdv.var
scoreboard players operation #t0 hdv.var /= #1000 hdv.var
execute if score #p hdv.var matches ..999 run function hdv:texte/nombre_1 with storage hdv:tmp z
execute if score #p hdv.var matches 1000..999999 run function hdv:texte/nombre_2 with storage hdv:tmp z
execute if score #p hdv.var matches 1000000..999999999 run function hdv:texte/nombre_3 with storage hdv:tmp z
execute if score #p hdv.var matches 1000000000.. run function hdv:texte/nombre_4 with storage hdv:tmp z
execute if score #p hdv.var matches 0..9 run data modify storage hdv:tmp z.g set value ""
execute if score #p hdv.var matches 10..99 run data modify storage hdv:tmp z.g set value ""
execute if score #p hdv.var matches 100..999 run data modify storage hdv:tmp z.g set value ""
execute if score #p hdv.var matches 1000..9999 run data modify storage hdv:tmp z.g set value ""
execute if score #p hdv.var matches 10000..99999 run data modify storage hdv:tmp z.g set value ""
execute if score #p hdv.var matches 100000..999999 run data modify storage hdv:tmp z.g set value ""
execute if score #p hdv.var matches 1000000..9999999 run data modify storage hdv:tmp z.g set value ""
execute if score #p hdv.var matches 10000000..99999999 run data modify storage hdv:tmp z.g set value ""
execute if score #p hdv.var matches 100000000..999999999 run data modify storage hdv:tmp z.g set value ""
execute if score #p hdv.var matches 1000000000.. run data modify storage hdv:tmp z.g set value ""
function hdv:texte/coller with storage hdv:tmp z
