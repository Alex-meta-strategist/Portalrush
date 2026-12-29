data modify storage iles:tmp d set value {"type":"minecraft:multi_action","title":{"text":"Rejoindre une île","color":"#FFD76A","bold":true},"external_title":"Mon île","body":[{"type":"minecraft:plain_message","contents":{"text":"\n\n\n\n\n\n","font":"iles:ui","color":"white","shadow_color":0},"width":280}],"actions":[],"columns":1,"can_close_with_escape":true,"pause":false,"after_action":"none"}
scoreboard players set #l iles.var 0
execute store result storage iles:tmp q.j int 1 run scoreboard players get @s iles.id
function iles:page/invitations with storage iles:tmp q
execute as @a[scores={iles.role=2}] if score #l iles.var matches ..19 run function iles:page/rejoindre_un
execute if score #l iles.var matches 0 run data modify storage iles:tmp d.body append value {"type":"minecraft:plain_message","contents":["",{"text":"Aucun propriétaire d'île n'est connecté. Reviens plus tard, ou crée la tienne !","color":"#E8EEF6"}],"width":310}
execute if score #l iles.var matches 1.. run data modify storage iles:tmp d.body append value {"type":"minecraft:plain_message","contents":["",{"text":"Choisis une île. Son propriétaire recevra ta demande et pourra l'accepter.","color":"#E8EEF6"}],"width":310}
data modify storage iles:tmp d.actions append value {"label":{"text":"","extra":[{"text":"","font":"iles:ui","color":"white","shadow_color":0},{"text":"Retour","color":"#FFF6E0"},{"text":"","font":"iles:ui","color":"white","shadow_color":0}]},"width":196,"action":{"type":"minecraft:run_command","command":"trigger iles set 1"}}
function iles:page/montrer
