execute if score @s carnaval.marotte matches 1 if score @s affinites.sift >= #seuil carnaval.var run return run function carnaval:saut/commencer
tp @s -220.8 252 90.8 -60 0
playsound minecraft:entity.villager.no neutral @s ~ ~ ~ .7 1.6
execute unless score @s carnaval.marotte matches 1 run return run tellraw @s ["",{text:"Grelotin : ",color:"#ff7a6b",bold:true},{text:"Hop hop hop ! On ne saute pas les mains vides. Viens d'abord parler à Grelotin.",color:"#fff3df"}]
tellraw @s ["",{text:"Grelotin : ",color:"#ff7a6b",bold:true},{text:"Ah non ! Ton Sift : ",color:"#fff3df"},{score:{name:"@s",objective:"affinites.sift"},color:"#ff8fa8",bold:true},{text:". Il en faut 50. Grelotin vient à peine de nettoyer en bas.",color:"#fff3df"}]
