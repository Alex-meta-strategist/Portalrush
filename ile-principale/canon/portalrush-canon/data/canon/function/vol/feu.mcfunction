title @s clear
playsound minecraft:entity.generic.explode master @a[distance=..96] ~ ~ ~ 2 0.8
playsound minecraft:entity.slime.squish master @a[distance=..48] ~ ~ ~ 1.5 0.6
playsound minecraft:item.trident.riptide_3 master @s ~ ~ ~ 0.8 1
particle minecraft:explosion -160.208 306.653 35.04 .3 .3 .3 0 4 force @a[distance=..128]
particle minecraft:campfire_cosy_smoke -160.208 306.653 35.04 .5 .5 .5 0.04 30 force @a[distance=..128]
particle minecraft:item_slime -160.208 306.653 35.04 .6 .6 .6 0.2 50 force @a[distance=..128]
execute as @e[type=minecraft:block_display,tag=canon.tube] run tp @s -156.686 303.082 34.447
scoreboard players set #recul canon.var 5
