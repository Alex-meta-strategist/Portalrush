scoreboard players add #dernier_id hdv.id 1
scoreboard players operation @s hdv.id = #dernier_id hdv.id
scoreboard players set @s hdv.quitte 0
execute unless score @s skycoins matches 0.. run scoreboard players operation @s skycoins = #depart hdv.var
scoreboard players set @s hdv.cat 0
scoreboard players set @s hdv.page 0
scoreboard players set @s hdv.type 0
scoreboard players set @s hdv.lot 0
scoreboard players set @s hdv.offre 0
scoreboard players set @s hdv.accord 0
scoreboard players set @s hdv.gagne 0
scoreboard players set @s hdv.prix 100
