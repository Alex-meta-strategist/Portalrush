scoreboard players set @s ext.t 0
data modify storage extracteur:tmp o set from storage extracteur:tmp l[0].components."minecraft:custom_data"
function extracteur:compter
data modify storage extracteur:tmp s set value {}
data modify storage extracteur:tmp s.s set from storage extracteur:tmp l[0].Slot
function extracteur:machine/retirer with storage extracteur:tmp s
scoreboard players add #nether ext.var 2
scoreboard players operation #nether ext.var /= #pts ext.var
execute store result storage extracteur:tmp g.n int 1 run scoreboard players get #nether ext.var
execute if score #nether ext.var matches 1.. run function extracteur:machine/donner/nether with storage extracteur:tmp g
scoreboard players add #end ext.var 2
scoreboard players operation #end ext.var /= #pts ext.var
execute store result storage extracteur:tmp g.n int 1 run scoreboard players get #end ext.var
execute if score #end ext.var matches 1.. run function extracteur:machine/donner/end with storage extracteur:tmp g
scoreboard players add #sift ext.var 2
scoreboard players operation #sift ext.var /= #pts ext.var
execute store result storage extracteur:tmp g.n int 1 run scoreboard players get #sift ext.var
execute if score #sift ext.var matches 1.. run function extracteur:machine/donner/sift with storage extracteur:tmp g
scoreboard players add #sculk ext.var 2
scoreboard players operation #sculk ext.var /= #pts ext.var
execute store result storage extracteur:tmp g.n int 1 run scoreboard players get #sculk ext.var
execute if score #sculk ext.var matches 1.. run function extracteur:machine/donner/sculk with storage extracteur:tmp g
execute positioned ~ ~1 ~ as @e[type=minecraft:text_display,tag=ext.texte,distance=..3] if score @s ext.m = #m ext.var run data modify entity @s text set value [{"text":"Extracteur\n","color":"#E8B060","bold":true},{"text":"Cristaux prêts dans la sortie","color":"#9BE070"}]
playsound minecraft:block.amethyst_block.break master @a[distance=..16] ~ ~ ~ 1 1.2
playsound minecraft:block.amethyst_block.resonate master @a[distance=..16] ~ ~ ~ 1 1.3
