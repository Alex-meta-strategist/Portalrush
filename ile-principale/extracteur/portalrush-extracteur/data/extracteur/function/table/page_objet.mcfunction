data modify storage extracteur:tmp d set value {"type":"minecraft:multi_action","title":{"text":"Table de sertissage","color":"#FFD76A","bold":true},"external_title":"Table de sertissage","body":[{"type":"minecraft:item","item":{"id":"minecraft:stick","count":1},"show_tooltip":true,"show_decorations":false,"width":32,"height":32}],"actions":[],"columns":1,"can_close_with_escape":true,"pause":false,"after_action":"none"}
data modify storage extracteur:tmp d.body[0].item set from storage extracteur:tmp i
data remove storage extracteur:tmp d.body[0].item.Slot
data modify storage extracteur:tmp q set value {}
execute store result storage extracteur:tmp q.n int 1 run scoreboard players get #niveau ext.var
execute store result storage extracteur:tmp q.c int 1 run scoreboard players get #cout ext.var
function extracteur:table/niveau with storage extracteur:tmp q
execute if score #niveau ext.var matches 3.. run return 0
execute if score #nether ext.var matches 1.. run function extracteur:table/ligne/nether
execute if score #end ext.var matches 1.. run function extracteur:table/ligne/end
execute if score #sift ext.var matches 1.. run function extracteur:table/ligne/sift
execute if score #sculk ext.var matches 1.. run function extracteur:table/ligne/sculk
