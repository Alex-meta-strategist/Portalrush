execute if score @s carnaval.etape matches 16 run return 0
scoreboard players set @s carnaval.etape 16
scoreboard players set @s carnaval.bas 221
execute if score @s carnaval.nacelle matches 1 run function carnaval:saut/nacelle/2
