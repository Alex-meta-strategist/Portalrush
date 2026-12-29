scoreboard players add #h carnaval.var 1
execute as @a[scores={carnaval.mort=1..}] run function carnaval:saut/mort
scoreboard players operation #m carnaval.var = #h carnaval.var
scoreboard players set #10 carnaval.var 10
scoreboard players operation #m carnaval.var %= #10 carnaval.var
execute if score #m carnaval.var matches 0 as @a run function carnaval:marotte/suivre
execute as @a[scores={carnaval.marotte=1},gamemode=!spectator] run function carnaval:marotte/chute
execute if score #m carnaval.var matches 5 as @e[type=minecraft:item] if items entity @s contents *[minecraft:custom_data~{carnaval_marotte:1b}] run kill @s
execute unless data storage carnaval:etat {version:"f4032f02dd"} run return 0
execute as @e[type=minecraft:interaction,tag=carnaval.clic] if data entity @s interaction at @s run function carnaval:pnj/clic
execute in minecraft:overworld as @a[x=-320,y=196,z=82,dx=100,dy=72,dz=75,gamemode=!spectator] at @s run function carnaval:saut/joueur
execute as @a[tag=carnaval.saut] at @s unless entity @s[x=-320,y=196,z=82,dx=100,dy=72,dz=75] run function carnaval:saut/sorti
execute in minecraft:overworld if entity @a[x=-218.5,y=250,z=92.5,distance=..60] run function carnaval:vie
