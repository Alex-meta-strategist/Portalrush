# Se place entre le monstre et le joueur, un peu au hasard, pour rester lisible.
tag @s remove affinites.neuf
tag @s add affinites.immobile
scoreboard players operation @s affinites.fin = #fin affinites.var
execute store result storage affinites:tmp x float 0.01 run random value -45..45
function affinites:coup/chiffre_decaler with storage affinites:tmp
