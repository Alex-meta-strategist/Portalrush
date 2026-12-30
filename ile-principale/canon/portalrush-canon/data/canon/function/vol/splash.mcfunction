particle minecraft:item_slime ~ ~.2 ~ .8 .2 .8 0.2 60 force @a[distance=..96]
particle minecraft:poof ~ ~.2 ~ .8 .1 .8 0.05 25 force @a[distance=..96]
playsound minecraft:entity.slime.squish master @a[distance=..48] ~ ~ ~ 1.5 0.7
playsound minecraft:block.slime_block.fall master @a[distance=..48] ~ ~ ~ 1.5 0.7
title @s actionbar {"text":"Atterrissage en douceur, merci le lubrifiant","color":"green"}
