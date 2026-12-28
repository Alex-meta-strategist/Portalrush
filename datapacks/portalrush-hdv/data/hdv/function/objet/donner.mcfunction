# Range l'objet de hdv:tmp don dans la première case libre.
summon minecraft:item_display ~ ~ ~ {Tags:["hdv.main"],view_range:0f}
data modify entity @n[type=minecraft:item_display,tag=hdv.main] item set from storage hdv:tmp don
function hdv:objet/ranger
kill @e[type=minecraft:item_display,tag=hdv.main]
