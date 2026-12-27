# Exécutée par la racine du modèle (l'item_display qui porte toutes les pièces), à sa position.
execute if score @s moteur.mort matches 0 run function moteur:monstre/orienter
execute if score @s moteur.suite <= #t moteur.var run function moteur:animation/avancer
