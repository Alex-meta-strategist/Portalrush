execute store result score #a carnaval.var run random value 0..2
playsound minecraft:entity.villager.ambient neutral @s ~ ~ ~ .5 .7
execute if score #a carnaval.var matches 0 run tellraw @s ["",{text:"Monsieur Révérence : ",color:"#ffd76a",bold:true},{text:"Bienvenue, bienvenue ! Chez nous, on rit jusqu'au dernier. Ensuite, on compte.",color:"#fff3df"}]
execute if score #a carnaval.var matches 1 run tellraw @s ["",{text:"Monsieur Révérence : ",color:"#ffd76a",bold:true},{text:"Il nous manque un volontaire pour la malle. Le précédent était très... partagé.",color:"#fff3df"}]
execute if score #a carnaval.var matches 2 run tellraw @s ["",{text:"Monsieur Révérence : ",color:"#ffd76a",bold:true},{text:"Nos artistes ne ratent jamais leur sortie. Ni celle des autres.",color:"#fff3df"}]
