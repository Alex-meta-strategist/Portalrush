# Filet de sécurité : enlève tout chiffre dont le temps est passé, où qu'il soit.
execute unless entity @e[type=minecraft:text_display,tag=affinites.chiffre] run return 0
tag @e[type=minecraft:text_display,tag=affinites.chiffre] add affinites.passe
execute as @e[type=minecraft:text_display,tag=affinites.passe] if score @s affinites.fin > #t affinites.var run tag @s remove affinites.passe
kill @e[type=minecraft:text_display,tag=affinites.passe]
