execute unless score @s carnaval.nacelle matches 3 run return run function carnaval:saut/finir
function carnaval:saut/finir
scoreboard players add @s carnaval.reussites 1
title @s times 5 60 20
title @s subtitle [{text:"Le vide est très déçu.",color:"#ffe9b0"}]
title @s title [{text:"Tu as survécu !",color:"#ffd76a",bold:true}]
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 1 1
tellraw @a ["",{selector:"@s",color:"#ffd76a",bold:true},{text:" a réussi le Saut du Fou ! Grelotin applaudit, puis raye un nom.",color:"#fff3df"}]
execute in minecraft:overworld run summon minecraft:firework_rocket -307.5 216 144.5 {LifeTime:22,FireworksItem:{id:"minecraft:firework_rocket",count:1,components:{"minecraft:fireworks":{flight_duration:1,explosions:[{shape:"star",colors:[I;11743532,16766794],has_twinkle:1b}]}}}}
execute in minecraft:overworld run summon minecraft:firework_rocket -319.5 216 153.5 {LifeTime:22,FireworksItem:{id:"minecraft:firework_rocket",count:1,components:{"minecraft:fireworks":{flight_duration:1,explosions:[{shape:"large_ball",colors:[I;11743532,16766794],has_twinkle:1b}]}}}}
execute in minecraft:overworld run summon minecraft:firework_rocket -307.5 216 153.5 {LifeTime:22,FireworksItem:{id:"minecraft:firework_rocket",count:1,components:{"minecraft:fireworks":{flight_duration:1,explosions:[{shape:"burst",colors:[I;4312372,16766794],has_twinkle:1b}]}}}}
