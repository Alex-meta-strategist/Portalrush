execute if entity @s[tag=canon.vol] run return 0
# Un bouton gardé enfoncé clique sans arrêt : on ne compte que le premier clic, sinon il paierait sans le vouloir.
scoreboard players operation #ecart canon.var = #h canon.var
scoreboard players operation #ecart canon.var -= @s canon.vu
scoreboard players operation @s canon.vu = #h canon.var
execute if score #ecart canon.var matches 0..9 run return 0
scoreboard players set #tube canon.var 0
execute if items entity @s container.* *[minecraft:custom_data~{arme:"gloutonnoir:tube_lubrifiant"}] run scoreboard players set #tube canon.var 1
execute if items entity @s weapon.offhand *[minecraft:custom_data~{arme:"gloutonnoir:tube_lubrifiant"}] run scoreboard players set #tube canon.var 1
execute if score #tube canon.var matches 0 run return run function canon:pnj/sans_tube
execute unless score @s skycoins >= #prix canon.var run return run function canon:pnj/sans_argent
execute if entity @a[tag=canon.vol,scores={canon.t=..70}] run return run function canon:pnj/occupe
execute if entity @s[tag=canon.pret] if score @s canon.fin >= #h canon.var run return run function canon:payer
tag @s add canon.pret
scoreboard players operation @s canon.fin = #h canon.var
scoreboard players add @s canon.fin 300
tellraw @s ["", {"text": "Boutefeu : ", "color": "#FFB45A", "bold": true}, {"text": "Tu as ton tube de lubrifiant, parfait : tu glisseras tout seul. Le tir coûte "}, {"text": "500 Skycoins", "color": "gold"}, {"text": ". Clique encore une fois sur moi et je t'envoie dans la plaine !"}]
playsound minecraft:entity.villager.yes master @s ~ ~ ~ 1 0.8
