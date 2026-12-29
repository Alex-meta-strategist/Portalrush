execute if score @s carnaval.etape matches 8 run return 0
scoreboard players set @s carnaval.etape 8
scoreboard players set @s carnaval.bas 235
execute if score @s carnaval.nacelle matches 0 run function carnaval:saut/nacelle/1
