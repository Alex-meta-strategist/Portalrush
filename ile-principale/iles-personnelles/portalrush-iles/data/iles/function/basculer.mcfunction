# Construire ou seulement regarder.
execute unless score @s iles.role matches 2 run return run function iles:page/accueil
function iles:basculer_ici with storage iles:tmp a
playsound minecraft:entity.experience_orb.pickup master @s ~ ~ ~ .6 1.2
function iles:page/membres
