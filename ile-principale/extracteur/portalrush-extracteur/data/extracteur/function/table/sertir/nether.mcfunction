execute unless score #nether ext.var matches 1.. run return run function extracteur:table/page
execute store result score #a ext.var run clear @s minecraft:amethyst_shard[minecraft:custom_data~{cristal:"nether"}] 0
execute if score #a ext.var < #cout ext.var run data modify storage extracteur:tmp msg set value {"text":"Il te manque des cristaux Nether.","color":"#FF9080"}
execute if score #a ext.var < #cout ext.var run return run function extracteur:table/refus
scoreboard players set #v ext.var 0
execute if data storage extracteur:tmp o.affinites_bonus.nether store result score #v ext.var run data get storage extracteur:tmp o.affinites_bonus.nether
scoreboard players add #v ext.var 1
scoreboard players add #niveau ext.var 1
data modify storage extracteur:tmp p set value {}
execute store result storage extracteur:tmp p.v int 1 run scoreboard players get #v ext.var
execute store result storage extracteur:tmp p.n int 1 run scoreboard players get #niveau ext.var
execute store result storage extracteur:tmp p.c int 1 run scoreboard players get #cout ext.var
function extracteur:table/ecrire/nether with storage extracteur:tmp p
data modify storage extracteur:tmp msg set value {"text":"+1 point Nether !","color":"#9BE070"}
playsound minecraft:block.amethyst_block.chime master @s ~ ~ ~ 1 1.3
playsound minecraft:block.smithing_table.use master @s ~ ~ ~ 0.8 1
function extracteur:table/page
execute in minecraft:overworld positioned -10.500 300.0 173.500 run particle minecraft:end_rod ~ ~1.2 ~ .3 .2 .3 0.03 15
