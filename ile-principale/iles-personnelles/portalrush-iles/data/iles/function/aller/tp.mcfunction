effect give @s minecraft:resistance 4 4 true
effect give @s minecraft:slow_falling 3 0 true
$execute in iles:ciel run tp @s $(x).5 $(y) $(z).5 $(r) 0
$execute in iles:ciel run spawnpoint @s $(x) $(y) $(z) $(r) 0
# Si le sol de l'arrivée a disparu, une planche évite de tomber sans fin.
$execute in iles:ciel positioned $(x) $(y) $(z) if loaded ~ ~ ~ if block ~ ~-1 ~ #minecraft:air run setblock ~ ~-1 ~ minecraft:oak_planks
