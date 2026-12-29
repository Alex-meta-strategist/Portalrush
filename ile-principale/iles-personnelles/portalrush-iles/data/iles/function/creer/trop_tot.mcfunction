scoreboard players operation #d iles.var = @s iles.attente
scoreboard players operation #d iles.var -= #t iles.var
scoreboard players operation #d iles.var /= #1200 iles.var
scoreboard players add #d iles.var 1
data modify storage iles:tmp e set value {}
execute store result storage iles:tmp e.d int 1 run scoreboard players get #d iles.var
function iles:creer/trop_tot_dire with storage iles:tmp e
playsound minecraft:block.note_block.bass master @s ~ ~ ~ .7 .7
