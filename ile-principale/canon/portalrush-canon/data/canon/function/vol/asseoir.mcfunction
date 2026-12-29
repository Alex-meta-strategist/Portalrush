# Un siège invisible porte le joueur. Il est remis dessus s'il essaie d'en descendre.
summon minecraft:item_display -159.719 306.158 34.958 {Tags:["canon.siege","canon.neuf"],teleport_duration:2}
execute if score @s canon.t matches 0 run tp @s -159.719 305.558 34.958 80.446 -10
ride @s mount @e[type=minecraft:item_display,tag=canon.neuf,limit=1]
tag @e[type=minecraft:item_display,tag=canon.neuf] remove canon.neuf
