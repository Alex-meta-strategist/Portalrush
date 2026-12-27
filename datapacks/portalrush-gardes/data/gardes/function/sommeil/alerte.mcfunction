# Frappé dans son sommeil : il se réveille et réveille ses voisins.
function gardes:sommeil/reveiller
execute as @e[type=minecraft:item_display,tag=moteur.racine,tag=gardes.poste,scores={moteur.dort=1,moteur.mort=0},distance=..12] at @s run function gardes:sommeil/reveiller
