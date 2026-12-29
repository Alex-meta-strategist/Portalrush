execute if score @s canon.mort matches 1.. run return run function canon:vol/annuler
execute at @s unless dimension minecraft:overworld run return run function canon:vol/annuler
scoreboard players add @s canon.t 1
scoreboard players operation #t canon.var = @s canon.t
execute if score #t canon.var matches 146.. run return run function canon:vol/arriver
scoreboard players set #assis canon.var 0
execute on vehicle if entity @s[tag=canon.siege] run scoreboard players set #assis canon.var 1
execute if score #assis canon.var matches 0 run function canon:vol/asseoir
execute on vehicle run function canon:vol/place
execute if score #t canon.var matches ..60 run return run function canon:vol/compte
execute at @s run particle minecraft:item_slime ~ ~.4 ~ .25 .25 .25 0 4 force @a[distance=..128]
execute at @s run particle minecraft:cloud ~ ~.4 ~ .1 .1 .1 0.01 3 force @a[distance=..128]
