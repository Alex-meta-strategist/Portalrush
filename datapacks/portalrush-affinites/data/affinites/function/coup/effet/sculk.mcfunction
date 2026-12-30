data modify storage affinites:tmp c.i set value ""
data modify storage affinites:tmp c.c set value "#2fd6dc"
particle minecraft:dust{color:[0.184,0.839,0.863],scale:1.1} ~ ~-.5 ~ .35 .45 .35 0 8 normal @a[distance=..48]
execute if score #effet affinites.var matches 1100.. run particle minecraft:dust{color:[0.184,0.839,0.863],scale:1.8} ~ ~-.5 ~ .5 .6 .5 0 16 normal @a[distance=..48]
execute if score #effet affinites.var matches 1100.. run playsound minecraft:block.sculk.spread player @a[distance=..24] ~ ~ ~ 0.9 1.2
