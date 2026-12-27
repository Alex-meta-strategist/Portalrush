# À chaque tick du retour : l'île donne la position du poste, par gardes:retour/vers_ici.
execute if score @s gardes.detour matches 1.. run scoreboard players remove @s gardes.detour 1
execute if score @s gardes.detour matches ..-1 run scoreboard players add @s gardes.detour 1
function #gardes:chemin
