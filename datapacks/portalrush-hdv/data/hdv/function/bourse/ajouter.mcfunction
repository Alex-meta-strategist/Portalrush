# Ajoute #g à la bourse du joueur, sans jamais dépasser deux milliards.
scoreboard players operation @s skycoins += #g hdv.var
execute if score @s skycoins matches ..-1 run scoreboard players set @s skycoins 2000000000
execute if score @s skycoins matches 2000000000.. run scoreboard players set @s skycoins 2000000000
