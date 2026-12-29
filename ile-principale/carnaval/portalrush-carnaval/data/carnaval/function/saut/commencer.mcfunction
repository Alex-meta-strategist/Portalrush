tag @s add carnaval.saut
scoreboard players set @s carnaval.nacelle 0
scoreboard players set @s carnaval.etape -1
scoreboard players set @s carnaval.bas 246
attribute @s minecraft:safe_fall_distance modifier add carnaval:saut 100 add_value
title @s times 5 40 10
title @s subtitle [{text:"Trois nacelles, puis l'autre rive",color:"#ffe9b0"}]
title @s title [{text:"Le Saut du Fou",color:"#ff7a6b",bold:true}]
playsound minecraft:block.bell.use neutral @s ~ ~ ~ 1 1.4
