execute as @a unless score @s hdv.id matches 1.. run function hdv:joueur/nouveau
execute as @a[scores={hdv.quitte=1..}] run function hdv:joueur/retour
execute as @e[type=minecraft:interaction,tag=hdv.comptoir] if data entity @s interaction at @s run function hdv:marchand/clic
execute as @a[scores={hdv=1..}] at @s run function hdv:clic
execute as @a[scores={hdv.vendre1=1..}] at @s run function hdv:vente/essayer {l:1}
execute as @a[scores={hdv.vendre10=1..}] at @s run function hdv:vente/essayer {l:10}
execute as @a[scores={hdv.vendre64=1..}] at @s run function hdv:vente/essayer {l:64}
scoreboard players add #horloge hdv.var 1
execute if score #horloge hdv.var matches 5.. run function hdv:quart
