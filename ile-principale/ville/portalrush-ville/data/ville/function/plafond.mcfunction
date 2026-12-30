# Sans le datapack de hauteur, les tours seraient coupées à 319 : on attend le prochain démarrage.
execute in minecraft:overworld run forceload remove 20 51 29 63
tellraw @a {text:"La ville attend un redémarrage du serveur : le plafond du monde n'est pas encore relevé.",color:"gold"}
