data modify storage extracteur:tmp v set from storage extracteur:tmp u
execute store success score #d ext.var run data modify storage extracteur:tmp v set from entity @s UUID
execute if score #d ext.var matches 1 run return 0
playsound minecraft:block.smithing_table.use master @s ~ ~ ~ 0.5 1.4
function hdv:discret/couper
function extracteur:table/page
