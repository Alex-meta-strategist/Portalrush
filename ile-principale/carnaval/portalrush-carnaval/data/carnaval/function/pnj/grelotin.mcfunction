playsound minecraft:entity.witch.ambient neutral @s ~ ~ ~ .6 1.5
execute if score @s carnaval.marotte matches 1 run return run function carnaval:pnj/grelotin_apres
scoreboard players add @s carnaval.dit 1
execute if score @s carnaval.dit matches 1 run return run tellraw @s ["",{text:"Grelotin : ",color:"#ff7a6b",bold:true},{text:"Hi hi hi ! Un visiteur ! Grelotin adore les visiteurs. Ils arrivent sur deux jambes, si droits, si bavards...",color:"#fff3df"}]
execute if score @s carnaval.dit matches 2 run return run tellraw @s ["",{text:"Grelotin : ",color:"#ff7a6b",bold:true},{text:"Tu vois l'autre rive, là-bas, derrière les ballons ? Beaucoup ont sauté. Grelotin a compté. Grelotin a ",color:"#fff3df"},{text:"cessé",color:"#ff6b6b",bold:true},{text:" de compter.",color:"#fff3df"}]
execute if score @s carnaval.dit matches 3 run return run tellraw @s ["",{text:"Grelotin : ",color:"#ff7a6b",bold:true},{text:"Sans une bonne affinité au Sift, n'imagine ",color:"#fff3df"},{text:"même pas",color:"#ff6b6b",bold:true},{text:" réussir. ",color:"#fff3df"},{text:"50 ",color:"#ff8fa8",bold:true},{text:"",font:"affinites:icones",color:"white"},{text:", pas 49. 49, c'est un joli mot pour dire plouf. Toi, tu en as ",color:"#fff3df"},{score:{name:"@s",objective:"affinites.sift"},color:"#ff8fa8",bold:true},{text:".",color:"#fff3df"}]
tellraw @s ["",{text:"Grelotin : ",color:"#ff7a6b",bold:true},{text:"Tiens. Elle s'appelle la ",color:"#fff3df"},{text:"Marotte",color:"#ffd76a",bold:true},{text:". Elle est à toi, maintenant. Pour ",color:"#fff3df"},{text:"toujours",color:"#ff6b6b",bold:true},{text:". Quand ton Sift atteindra 50, elle rira, et tes jambes aussi !",color:"#fff3df"}]
scoreboard players set @s carnaval.marotte 1
function carnaval:marotte/suivre
playsound minecraft:entity.player.levelup neutral @s ~ ~ ~ .7 1.6
