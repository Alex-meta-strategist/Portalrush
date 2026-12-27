# Rentre à pied. Le corps est guidé vers son poste, sans IA de combat.
scoreboard players set @s moteur.rentre 1
scoreboard players set @s gardes.absence 0
scoreboard players set @s gardes.detour 0
scoreboard players set #g moteur.var 1
function moteur:deplacement/allure
function #gardes:fin_combat
