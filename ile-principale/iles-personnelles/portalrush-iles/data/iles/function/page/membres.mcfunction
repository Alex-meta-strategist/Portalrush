execute unless score @s iles.ile matches 1.. run return run function iles:page/accueil
data modify storage iles:tmp q set value {}
execute store result storage iles:tmp q.n int 1 run scoreboard players get @s iles.ile
function iles:page/membres_ici with storage iles:tmp q
data modify storage iles:tmp d.actions append value {"label":{"text":"","extra":[{"text":"","font":"iles:ui","color":"white","shadow_color":0},{"text":"Retour","color":"#FFF6E0"},{"text":"","font":"iles:ui","color":"white","shadow_color":0}]},"width":150,"action":{"type":"minecraft:run_command","command":"trigger iles set 1"}}
data modify storage iles:tmp d.actions append value {"label":{"text":"","extra":[{"text":"","font":"iles:ui","color":"white","shadow_color":0},{"text":"","font":"iles:ui","color":"white","shadow_color":0}]},"width":100}
data modify storage iles:tmp d.actions append value {"label":{"text":"","extra":[{"text":"","font":"iles:ui","color":"white","shadow_color":0},{"text":"","font":"iles:ui","color":"white","shadow_color":0}]},"width":100}
function iles:page/montrer
