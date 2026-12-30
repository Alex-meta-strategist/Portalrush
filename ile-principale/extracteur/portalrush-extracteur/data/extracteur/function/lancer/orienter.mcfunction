# #dir : 0 sud, 1 ouest, 2 nord, 3 est ; là où le joueur regarde.
execute store result score #dir ext.var run data get entity @s Rotation[0]
scoreboard players add #dir ext.var 765
scoreboard players operation #dir ext.var /= #90 ext.var
scoreboard players operation #dir ext.var %= #4 ext.var
