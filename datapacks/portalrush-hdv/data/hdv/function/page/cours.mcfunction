execute store result score #p hdv.var run data get storage hdv:tmp y.cours
function hdv:texte/nombre
data modify storage hdv:tmp d.actions[14] set value {"label":{"text":"","font":"hdv:ui","color":"white","shadow_color":0,"extra":["",{"text":"Prix moyen ×1 :","color":"#8A6A58"},""]},"width":80}
function hdv:page/cours_poser with storage hdv:tmp z
