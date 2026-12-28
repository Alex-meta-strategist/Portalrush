execute store result storage hdv:tmp a.t int 1 run scoreboard players get @s hdv.type
data remove storage hdv:tmp y
function hdv:page/lots_lire with storage hdv:tmp a
execute unless data storage hdv:tmp y run return 0
data modify storage hdv:tmp d.actions[5] set value {"label":{"text":"","font":"hdv:ui","color":"white","shadow_color":0,"extra":["",{"text":"×1","color":"#B89868"},"",{"text":"—","color":"#B89868"},""]},"width":80}
execute if data storage hdv:tmp y.p1[0] run function hdv:page/lot_1
data modify storage hdv:tmp d.actions[8] set value {"label":{"text":"","font":"hdv:ui","color":"white","shadow_color":0,"extra":["",{"text":"×10","color":"#B89868"},"",{"text":"—","color":"#B89868"},""]},"width":80}
execute if data storage hdv:tmp y.p10[0] run function hdv:page/lot_10
data modify storage hdv:tmp d.actions[11] set value {"label":{"text":"","font":"hdv:ui","color":"white","shadow_color":0,"extra":["",{"text":"×64","color":"#B89868"},"",{"text":"—","color":"#B89868"},""]},"width":80}
execute if data storage hdv:tmp y.p64[0] run function hdv:page/lot_64
execute if data storage hdv:tmp y.cours run function hdv:page/cours
