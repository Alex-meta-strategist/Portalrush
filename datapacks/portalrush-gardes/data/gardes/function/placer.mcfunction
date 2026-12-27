# Place un garde endormi ici, tourné dans la direction d'exécution.   Argument : monstre (exemple : pierrame:monstres/crocfauve)
# Avant : mettre le numéro du poste dans #poste moteur.var.  Après : l'île retire l'étiquette gardes.nouveau.
$function $(monstre)/creer
execute as @e[tag=moteur.monstre,tag=moteur.neuf,distance=..3] run data merge entity @s {NoAI:1b}
execute as @e[tag=moteur.monstre,tag=moteur.neuf,distance=..3] run rotate @s ~ ~
$execute as @e[type=minecraft:item_display,tag=moteur.racine,tag=moteur.neuf,distance=..8] at @s rotated ~ 0 run function $(monstre)/init
execute as @e[type=minecraft:item_display,tag=moteur.racine,tag=moteur.neuf,distance=..8] at @s rotated ~ 0 run function gardes:sommeil/endormir
tag @e[tag=moteur.neuf,distance=..8] remove moteur.neuf
