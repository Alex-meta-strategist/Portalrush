# Retire un monstre sans mort, sans butin et sans bruit.
scoreboard players reset @s
execute on passengers run kill @s
execute on vehicle run function moteur:monstre/effacer_corps
kill @s
