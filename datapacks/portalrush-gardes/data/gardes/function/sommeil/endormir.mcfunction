tag @s add gardes.poste
tag @s add gardes.nouveau
tag @s add moteur.permanent
tag @s add moteur.sommeil
scoreboard players set @s moteur.dort 1
scoreboard players set @s gardes.detour 0
scoreboard players set @s gardes.absence 0
scoreboard players operation @s gardes.poste = #poste moteur.var
execute on vehicle rotated as @s on passengers on passengers run rotate @s ~ 0
function #moteur:attente
