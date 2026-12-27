# Joue la pose suivante. Le numéro passe par la mémoire moteur:tmp, et le datapack du monstre fait le reste.
execute if score @s moteur.suite < #t moteur.var run scoreboard players operation @s moteur.suite = #t moteur.var
execute store result storage moteur:tmp pose int 1 run scoreboard players get @s moteur.pose
function #moteur:pose
