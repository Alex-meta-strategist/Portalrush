# Appelée par le moteur à la mort d'un monstre.
execute unless entity @s[tag=gardes.poste] run return 0
function #gardes:vaincu
tag @s remove gardes.poste
