data modify storage affinites:tmp c.i set value ""
data modify storage affinites:tmp c.c set value "#ff8fa8"
particle minecraft:dust{color:[1.0,0.561,0.659],scale:1.1} ~ ~-.5 ~ .35 .45 .35 0 8 normal @a[distance=..48]
execute if score #effet affinites.var matches 1100.. run particle minecraft:dust{color:[1.0,0.561,0.659],scale:1.8} ~ ~-.5 ~ .5 .6 .5 0 16 normal @a[distance=..48]
execute if score #effet affinites.var matches 1100.. run playsound minecraft:block.amethyst_block.chime player @a[distance=..24] ~ ~ ~ 0.9 1.5
