# Cliquer sur la catégorie déjà choisie la retire.
scoreboard players remove #c hdv.var 10
scoreboard players set @s hdv.page 0
execute if score #c hdv.var = @s hdv.cat run scoreboard players set #c hdv.var 0
scoreboard players operation @s hdv.cat = #c hdv.var
function hdv:page/achat
