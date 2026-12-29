execute if score @s carnaval.etape matches 24 run return 0
scoreboard players set @s carnaval.etape 24
scoreboard players set @s carnaval.bas 206
execute if score @s carnaval.nacelle matches 2 run function carnaval:saut/nacelle/3
