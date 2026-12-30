# Un autre datapack peut appliquer ses propres formules : il change #degats (dégâts x 100) et c.genre (type de dégâts).
execute store result score #degats moteur.var run data get storage moteur:coup c.degats 100
function #moteur:resister
execute store result storage moteur:coup c.degats float 0.01 run scoreboard players get #degats moteur.var
