# Avance vers la position d'exécution. Un obstacle se contourne par la droite ou par la gauche (gardes.detour).
scoreboard players set #arrive moteur.var 0
execute on vehicle if entity @s[distance=..1.4] run scoreboard players set #arrive moteur.var 1
execute if score #arrive moteur.var matches 1 run return run function gardes:retour/arriver
execute if score @s gardes.detour matches 0 on vehicle facing entity @s feet rotated ~180 0 run function gardes:retour/avancer
execute if score @s gardes.detour matches 1.. on vehicle facing entity @s feet rotated ~260 0 run function gardes:retour/avancer
execute if score @s gardes.detour matches ..-1 on vehicle facing entity @s feet rotated ~100 0 run function gardes:retour/avancer
