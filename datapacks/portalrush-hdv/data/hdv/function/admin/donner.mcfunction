# /function hdv:admin/donner {joueur:"Pseudo",montant:500}   (un montant négatif retire)
$scoreboard players add $(joueur) skycoins 0
$scoreboard players set #g hdv.var $(montant)
$execute if score #g hdv.var matches 0.. run scoreboard players operation $(joueur) skycoins += #g hdv.var
$execute if score #g hdv.var matches ..-1 run scoreboard players operation $(joueur) skycoins += #g hdv.var
$execute if score $(joueur) skycoins matches ..-1 run scoreboard players set $(joueur) skycoins 0
$tellraw @s [{text:"$(joueur) a maintenant "},{score:{name:"$(joueur)",objective:"skycoins"}},{text:" Skycoins."}]
