data modify storage affinites:tmp c.i set value ""
data modify storage affinites:tmp c.c set value "#c58bff"
particle minecraft:dust{color:[0.773,0.545,1.0],scale:1.1} ~ ~-.5 ~ .35 .45 .35 0 8 normal @a[distance=..48]
execute if score #effet affinites.var matches 1100.. run particle minecraft:dust{color:[0.773,0.545,1.0],scale:1.8} ~ ~-.5 ~ .5 .6 .5 0 16 normal @a[distance=..48]
execute if score #effet affinites.var matches 1100.. run playsound minecraft:entity.enderman.teleport player @a[distance=..24] ~ ~ ~ 0.3 1.6
