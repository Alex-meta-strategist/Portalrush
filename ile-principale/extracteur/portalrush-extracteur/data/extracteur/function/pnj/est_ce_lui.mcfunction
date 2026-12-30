data modify storage extracteur:tmp v set from storage extracteur:tmp u
execute store success score #d ext.var run data modify storage extracteur:tmp v set from entity @s UUID
execute if score #d ext.var matches 0 run function extracteur:pnj/parler
