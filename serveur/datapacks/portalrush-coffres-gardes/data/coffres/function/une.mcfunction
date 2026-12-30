# Donjon fini ou difficulté paisible : tous les coffres sont ouverts.
scoreboard players set #tout coffres.var 0
execute if score #niveau coffres.var matches 0 run scoreboard players set #tout coffres.var 1
$execute if data storage donjons:etat actifs[{d:"$(d)",f:"$(ile)/tick_fini"}] run scoreboard players set #tout coffres.var 1
$execute in $(d) positioned 0 0 0 run function coffres:ile/$(ile)
