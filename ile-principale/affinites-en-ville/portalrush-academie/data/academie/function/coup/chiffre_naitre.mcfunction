tag @s remove academie.neuf
scoreboard players operation @s academie.fin = #fin academie.var
execute facing entity @p eyes rotated ~ 0 run tp @s ^ ^ ^.8
execute store result score #n academie.var run random value 0..2
execute if score #n academie.var matches 0 at @s run tp @s ~ ~ ~.45
execute if score #n academie.var matches 1 at @s run tp @s ~ ~ ~-.45
schedule function academie:coup/monter 2t append
