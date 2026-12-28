# Le prix moyen à la pièce, pour les objets ordinaires seulement.
execute if data storage hdv:tmp y.objet.components run return 0
scoreboard players operation #u hdv.var = #prix hdv.var
scoreboard players operation #u hdv.var /= @s hdv.lot
execute if score #u hdv.var matches ..0 run scoreboard players set #u hdv.var 1
function hdv:marche/cours_ecrire with storage hdv:tmp y.objet
