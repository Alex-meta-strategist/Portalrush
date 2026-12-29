scoreboard players operation #g iles.var = #h iles.var
scoreboard players operation #g iles.var %= #20 iles.var
execute if score #g iles.var matches 8 in iles:ciel as @e[type=minecraft:marker,tag=iles.generateur,distance=0..] at @s if entity @a[distance=..200,gamemode=!spectator] run function iles:generateur/case
