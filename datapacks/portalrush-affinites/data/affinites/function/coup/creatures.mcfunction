# Exécutée par un joueur qui vient de frapper à la main. affinites.frappe : ses dégâts x 10.
function affinites:porter/compter
scoreboard players operation #frappe affinites.var = @s affinites.frappe
scoreboard players set @s affinites.frappe 0
tag @s add affinites.frappeur
execute as @e[type=#affinites:creatures,tag=affinites.touchee,distance=..10] at @s run function affinites:coup/creature
tag @s remove affinites.frappeur
