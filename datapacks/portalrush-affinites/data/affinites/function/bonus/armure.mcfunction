# 80 % de chances d'ajouter 1 à 4 points d'un élément au hasard à une armure portée. 1 point a 4 tickets sur 10, 4 points un seul.   Argument : ou
$item modify entity @s $(ou) {type:"minecraft:set_custom_data",tag:{affinites_tire:1b}}
execute store result score #v affinites.var run random value 1..100
execute if score #v affinites.var matches 81.. run return 0
execute store result score #v affinites.var run random value 1..10
execute if score #v affinites.var matches 1..4 run data modify storage affinites:tmp b.n set value 1
execute if score #v affinites.var matches 5..7 run data modify storage affinites:tmp b.n set value 2
execute if score #v affinites.var matches 8..9 run data modify storage affinites:tmp b.n set value 3
execute if score #v affinites.var matches 10..10 run data modify storage affinites:tmp b.n set value 4
$data modify storage affinites:tmp b.ou set value "$(ou)"
execute store result score #v affinites.var run random value 0..3
execute if score #v affinites.var matches 0 run return run function affinites:bonus/armure/nether with storage affinites:tmp b
execute if score #v affinites.var matches 1 run return run function affinites:bonus/armure/end with storage affinites:tmp b
execute if score #v affinites.var matches 2 run return run function affinites:bonus/armure/sift with storage affinites:tmp b
execute if score #v affinites.var matches 3 run return run function affinites:bonus/armure/sculk with storage affinites:tmp b
