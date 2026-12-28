$execute unless data storage hdv:joueurs dus.j$(j) run return 0
$execute store result score #g hdv.var run data get storage hdv:joueurs dus.j$(j).s
$execute store result score #n hdv.var run data get storage hdv:joueurs dus.j$(j).n
$data remove storage hdv:joueurs dus.j$(j)
function hdv:bourse/ajouter
scoreboard players operation @s hdv.gagne += #g hdv.var
tellraw @s ["",{text:"Hôtel des ventes : ",color:"light_purple"},{text:"pendant ton absence, "},{score:{name:"#n",objective:"hdv.var"}},{text:" lot(s) vendu(s). "},{text:"+",color:"gold"},{score:{name:"#g",objective:"hdv.var"},color:"gold"},{text:" Skycoins",color:"gold"}]
