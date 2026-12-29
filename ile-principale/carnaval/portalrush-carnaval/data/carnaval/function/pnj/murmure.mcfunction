execute store result score #a carnaval.var run random value 0..2
playsound minecraft:entity.villager.ambient neutral @s ~ ~ ~ .5 .7
execute if score #a carnaval.var matches 0 run tellraw @s ["",{text:"Mère Murmure : ",color:"#c8b8ff",bold:true},{text:"Je vois... un long voyage. Vertical, le voyage.",color:"#fff3df"}]
execute if score #a carnaval.var matches 1 run tellraw @s ["",{text:"Mère Murmure : ",color:"#c8b8ff",bold:true},{text:"Votre nom ? Inutile, mon enfant. Il est déjà sur la liste.",color:"#fff3df"}]
execute if score #a carnaval.var matches 2 run tellraw @s ["",{text:"Mère Murmure : ",color:"#c8b8ff",bold:true},{text:"Les cartes disent toujours vrai. C'est nous qui les aidons un peu.",color:"#fff3df"}]
