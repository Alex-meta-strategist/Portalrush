execute store result score #a carnaval.var run random value 0..2
playsound minecraft:entity.villager.ambient neutral @s ~ ~ ~ .5 1.4
execute if score #a carnaval.var matches 0 run tellraw @s ["",{text:"Dame Soupir : ",color:"#ffb0d0",bold:true},{text:"Une pomme, mon trésor ? Oh, pas la verte. La verte est pour quelqu'un.",color:"#fff3df"}]
execute if score #a carnaval.var matches 1 run tellraw @s ["",{text:"Dame Soupir : ",color:"#ffb0d0",bold:true},{text:"Le goût d'amande ? C'est la recette. Vous êtes le premier à pouvoir m'en reparler.",color:"#fff3df"}]
execute if score #a carnaval.var matches 2 run tellraw @s ["",{text:"Dame Soupir : ",color:"#ffb0d0",bold:true},{text:"Vous avez une mine superbe. Profitez-en, c'est fragile.",color:"#fff3df"}]
