execute unless score @s iles.role matches 2 run return run function iles:page/accueil
data modify storage iles:tmp d set value {"type":"minecraft:multi_action","title":{"text":"Inviter un joueur","color":"#FFD76A","bold":true},"external_title":"Mon île","body":[{"type":"minecraft:plain_message","contents":{"text":"\n\n\n\n\n\n","font":"iles:ui","color":"white","shadow_color":0},"width":280}],"actions":[],"columns":1,"can_close_with_escape":true,"pause":false,"after_action":"none"}
scoreboard players set #l iles.var 0
execute as @a[scores={iles.role=0,iles.id=1..}] if score #l iles.var matches ..19 run function iles:page/inviter_un
execute if score #l iles.var matches 0 run data modify storage iles:tmp d.body append value {"type":"minecraft:plain_message","contents":["",{"text":"Tous les joueurs connectés ont déjà une île.","color":"#E8EEF6"}],"width":310}
execute if score #l iles.var matches 1.. run data modify storage iles:tmp d.body append value {"type":"minecraft:plain_message","contents":["",{"text":"Un invité devient membre dès qu'il accepte. Il pourra construire ; tu peux l'en empêcher dans « Membres ».","color":"#E8EEF6"}],"width":310}
data modify storage iles:tmp d.actions append value {"label":{"text":"","extra":[{"text":"","font":"iles:ui","color":"white","shadow_color":0},{"text":"Retour","color":"#FFF6E0"},{"text":"","font":"iles:ui","color":"white","shadow_color":0}]},"width":196,"action":{"type":"minecraft:run_command","command":"trigger iles set 1"}}
function iles:page/montrer
