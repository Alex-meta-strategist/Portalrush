$execute in iles:ciel positioned $(x) 0 $(z) run forceload add ~-24 ~-24 ~24 ~24
$execute in iles:ciel positioned $(x) 100 $(z) unless loaded ~-22 ~ ~-22 run return 0
$execute in iles:ciel positioned $(x) 100 $(z) unless loaded ~-22 ~ ~-8 run return 0
$execute in iles:ciel positioned $(x) 100 $(z) unless loaded ~-22 ~ ~8 run return 0
$execute in iles:ciel positioned $(x) 100 $(z) unless loaded ~-22 ~ ~22 run return 0
$execute in iles:ciel positioned $(x) 100 $(z) unless loaded ~-8 ~ ~-22 run return 0
$execute in iles:ciel positioned $(x) 100 $(z) unless loaded ~-8 ~ ~-8 run return 0
$execute in iles:ciel positioned $(x) 100 $(z) unless loaded ~-8 ~ ~8 run return 0
$execute in iles:ciel positioned $(x) 100 $(z) unless loaded ~-8 ~ ~22 run return 0
$execute in iles:ciel positioned $(x) 100 $(z) unless loaded ~8 ~ ~-22 run return 0
$execute in iles:ciel positioned $(x) 100 $(z) unless loaded ~8 ~ ~-8 run return 0
$execute in iles:ciel positioned $(x) 100 $(z) unless loaded ~8 ~ ~8 run return 0
$execute in iles:ciel positioned $(x) 100 $(z) unless loaded ~8 ~ ~22 run return 0
$execute in iles:ciel positioned $(x) 100 $(z) unless loaded ~22 ~ ~-22 run return 0
$execute in iles:ciel positioned $(x) 100 $(z) unless loaded ~22 ~ ~-8 run return 0
$execute in iles:ciel positioned $(x) 100 $(z) unless loaded ~22 ~ ~8 run return 0
$execute in iles:ciel positioned $(x) 100 $(z) unless loaded ~22 ~ ~22 run return 0
$execute in iles:ciel positioned $(x) 100 $(z) run function iles:ile/poser
$execute unless data storage iles:base joueurs.j$(j).coffre in iles:ciel positioned $(x) 100 $(z) run function iles:ile/cadeau
$data modify storage iles:base joueurs.j$(j).coffre set value 1b
$execute in iles:ciel positioned $(x) 0 $(z) run forceload remove ~-24 ~-24 ~24 ~24
data remove storage iles:base chantiers[0]
$execute as @a[scores={iles.id=$(j)}] at @s run function iles:creer/fini
