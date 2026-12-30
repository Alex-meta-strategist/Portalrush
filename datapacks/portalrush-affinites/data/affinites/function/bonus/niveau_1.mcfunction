# 80 % de chances d'ajouter 1 à 10 points d'un élément au hasard à l'arme en main. 1 point a 10 tickets sur 55, 10 points un seul.
execute store result score #v affinites.var run random value 1..100
execute if score #v affinites.var matches 81.. run return 0
execute store result score #v affinites.var run random value 1..55
execute if score #v affinites.var matches 1..10 run data modify storage affinites:tmp b.n set value 1
execute if score #v affinites.var matches 11..19 run data modify storage affinites:tmp b.n set value 2
execute if score #v affinites.var matches 20..27 run data modify storage affinites:tmp b.n set value 3
execute if score #v affinites.var matches 28..34 run data modify storage affinites:tmp b.n set value 4
execute if score #v affinites.var matches 35..40 run data modify storage affinites:tmp b.n set value 5
execute if score #v affinites.var matches 41..45 run data modify storage affinites:tmp b.n set value 6
execute if score #v affinites.var matches 46..49 run data modify storage affinites:tmp b.n set value 7
execute if score #v affinites.var matches 50..52 run data modify storage affinites:tmp b.n set value 8
execute if score #v affinites.var matches 53..54 run data modify storage affinites:tmp b.n set value 9
execute if score #v affinites.var matches 55..55 run data modify storage affinites:tmp b.n set value 10
execute store result score #v affinites.var run random value 0..3
execute if score #v affinites.var matches 0 run return run function affinites:bonus/nether with storage affinites:tmp b
execute if score #v affinites.var matches 1 run return run function affinites:bonus/end with storage affinites:tmp b
execute if score #v affinites.var matches 2 run return run function affinites:bonus/sift with storage affinites:tmp b
execute if score #v affinites.var matches 3 run return run function affinites:bonus/sculk with storage affinites:tmp b
