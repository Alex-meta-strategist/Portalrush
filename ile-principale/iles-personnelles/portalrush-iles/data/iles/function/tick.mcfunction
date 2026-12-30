scoreboard players add #h iles.var 1
scoreboard players operation #m iles.var = #h iles.var
scoreboard players operation #m iles.var %= #10 iles.var
execute as @a[scores={iles.clic=1..}] at @s run function iles:objet/clic
execute as @a[scores={iles=1..}] at @s run function iles:clic
execute in minecraft:overworld positioned -3.5 300.0 209.5 if entity @a[distance=..12] as @e[type=minecraft:interaction,tag=iles.pnj,distance=..2] if data entity @s interaction at @s run function iles:pnj/clic
execute in minecraft:overworld positioned -3.5 300.0 209.5 if entity @a[distance=..64] as @e[type=minecraft:item_display,tag=iles.tourne,distance=..40] at @s run rotate @s ~1.5 ~
execute if score #m iles.var matches 0 as @a at @s run function iles:joueur/suivre
execute if score #m iles.var matches 2 in iles:ciel as @a[distance=0..] at @s run function iles:joueur/sur_ile
execute if score #m iles.var matches 4 run function iles:tick_ville
execute if score #m iles.var matches 6 at @a as @e[type=minecraft:item,distance=..10] if items entity @s contents minecraft:carrot_on_a_stick[minecraft:custom_data~{iles_poche:1b}] run kill @s
execute if score #m iles.var matches 6 at @a as @e[type=minecraft:item,distance=..10] if items entity @s contents minecraft:chest[minecraft:custom_name={text:"Générateur"}] run kill @s
execute if score #m iles.var matches 8 run function iles:tick_generateur
