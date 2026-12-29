# Le joueur glisse encore un peu en arrivant : on coupe à nouveau l'annonce une fois arrêté.
execute as @a[tag=iles.quai] at @s unless dimension iles:ciel run function iles:couper
