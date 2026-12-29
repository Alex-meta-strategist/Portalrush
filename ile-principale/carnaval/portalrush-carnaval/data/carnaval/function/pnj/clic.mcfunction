data modify storage carnaval:tmp u set from entity @s interaction.player
data remove entity @s interaction
execute if entity @s[tag=carnaval.grelotin] run data modify storage carnaval:tmp q set value "grelotin"
execute if entity @s[tag=carnaval.fil] run data modify storage carnaval:tmp q set value "fil"
execute if entity @s[tag=carnaval.soupir] run data modify storage carnaval:tmp q set value "soupir"
execute if entity @s[tag=carnaval.murmure] run data modify storage carnaval:tmp q set value "murmure"
execute if entity @s[tag=carnaval.reverence] run data modify storage carnaval:tmp q set value "reverence"
execute if entity @s[tag=carnaval.cloche] run data modify storage carnaval:tmp q set value "cloche"
execute as @a[distance=..12] at @s run function carnaval:pnj/est_ce_lui
