$data modify storage iles:tmp d.actions append value {"label":{"text":"","extra":[{"text":"","font":"iles:ui","color":"white","shadow_color":0},{"text":"$(nom)","color":"#FFF6E0"},{"text":" t'invite","color":"#FFF6E0"},{"text":"$(nom)","font":"iles:recul"},{"text":"","font":"iles:ui","color":"white","shadow_color":0}]},"width":196,"action":{"type":"minecraft:run_command","command":"trigger iles set $(n)25"},"tooltip":"Accepter l'invitation"}
scoreboard players add #l iles.var 1
data remove storage iles:tmp l[0]
execute if data storage iles:tmp l[0] run function iles:page/invitation_un with storage iles:tmp l[0]
