particle minecraft:smoke -155.884 303.369 34.312 .05 .1 .05 0.02 2 force @a[distance=..64]
particle minecraft:flame -155.884 303.369 34.312 .02 .02 .02 0.01 1 force @a[distance=..64]
execute if score #t canon.var matches 1 run title @s times 0 14 4
execute if score #t canon.var matches 1 run title @s title {"text": "3", "color": "gold"}
execute if score #t canon.var matches 1 at @s run playsound minecraft:block.note_block.hat master @a[distance=..32] ~ ~ ~ 1 0.8
execute if score #t canon.var matches 21 run title @s times 0 14 4
execute if score #t canon.var matches 21 run title @s title {"text": "2", "color": "gold"}
execute if score #t canon.var matches 21 at @s run playsound minecraft:block.note_block.hat master @a[distance=..32] ~ ~ ~ 1 1.0
execute if score #t canon.var matches 41 run title @s times 0 14 4
execute if score #t canon.var matches 41 run title @s title {"text": "1", "color": "gold"}
execute if score #t canon.var matches 41 at @s run playsound minecraft:block.note_block.hat master @a[distance=..32] ~ ~ ~ 1 1.2000000000000002
execute if score #t canon.var matches 1 at @s run playsound minecraft:entity.tnt.primed master @a[distance=..32] ~ ~ ~ 1 1
execute if score #t canon.var matches 60 at @s run function canon:vol/feu
