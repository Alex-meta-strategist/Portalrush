scoreboard players add #h canon.var 1
execute as @e[type=minecraft:interaction,tag=canon.clic] if data entity @s interaction at @s run function canon:pnj/clic
execute as @a[tag=canon.vol] run function canon:vol/tour
# Un siège que plus personne n'occupe disparaît.
kill @e[type=minecraft:item_display,tag=canon.siege,tag=!canon.pris]
tag @e[type=minecraft:item_display,tag=canon.pris] remove canon.pris
execute if score #recul canon.var matches 1.. run function canon:recul
scoreboard players add #q canon.var 1
execute if score #q canon.var matches 5.. run function canon:pnj/regarder
