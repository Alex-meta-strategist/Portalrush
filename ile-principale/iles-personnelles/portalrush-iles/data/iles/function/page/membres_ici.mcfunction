data modify storage iles:tmp d set value {"type":"minecraft:multi_action","title":{"text":"Membres de l'île","color":"#FFD76A","bold":true},"external_title":"Mon île","body":[{"type":"minecraft:plain_message","contents":{"text":"\n\n\n\n\n\n","font":"iles:ui","color":"white","shadow_color":0},"width":280}],"actions":[],"columns":3,"can_close_with_escape":true,"pause":false,"after_action":"none"}
$data modify storage iles:tmp q.nom set from storage iles:base iles.i$(n).nom
function iles:page/membres_proprio with storage iles:tmp q
$data modify storage iles:tmp l set from storage iles:base iles.i$(n).dem
execute if score @s iles.role matches 2 if data storage iles:tmp l[0] run function iles:page/demande_un with storage iles:tmp l[0]
$data modify storage iles:tmp l set from storage iles:base iles.i$(n).membres
execute if data storage iles:tmp l[0] run function iles:page/membre_un with storage iles:tmp l[0]
