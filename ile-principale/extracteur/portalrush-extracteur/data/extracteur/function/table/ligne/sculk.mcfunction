execute store result score #a ext.var run clear @s minecraft:amethyst_shard[minecraft:custom_data~{cristal:"sculk"}] 0
execute store result storage extracteur:tmp q.a int 1 run scoreboard players get #a ext.var
function extracteur:table/ligne/sculk_mettre with storage extracteur:tmp q
