# Exécutée par le corps : un pas dans la direction d'exécution. L'île donne la vitesse, avec un repère moteur.vecteur.
rotate @s ~ ~
function #gardes:pas
data modify entity @s Motion[0] set from entity @e[type=minecraft:marker,tag=moteur.vecteur,limit=1] Pos[0]
data modify entity @s Motion[2] set from entity @e[type=minecraft:marker,tag=moteur.vecteur,limit=1] Pos[2]
kill @e[type=minecraft:marker,tag=moteur.vecteur]
