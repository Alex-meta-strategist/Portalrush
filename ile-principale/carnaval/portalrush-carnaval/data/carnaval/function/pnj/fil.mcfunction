execute store result score #a carnaval.var run random value 0..2
playsound minecraft:entity.villager.ambient neutral @s ~ ~ ~ .5 .7
execute if score #a carnaval.var matches 0 run tellraw @s ["",{text:"Fil : ",color:"#9fe0b0",bold:true},{text:"Mille mercis de votre visite ! Trois dagues pour vous. Elles sont vraies : les fausses font de si vilains bruits.",color:"#fff3df"}]
execute if score #a carnaval.var matches 1 run tellraw @s ["",{text:"Fil : ",color:"#9fe0b0",bold:true},{text:"Restez bien droit, je vous prie. Je ne vise jamais les clients. Jamais ceux qui ont payé, en tout cas.",color:"#fff3df"}]
execute if score #a carnaval.var matches 2 run tellraw @s ["",{text:"Fil : ",color:"#9fe0b0",bold:true},{text:"Mon dernier assistant ? Il a pris sa retraite. Très vite. Très bas.",color:"#fff3df"}]
