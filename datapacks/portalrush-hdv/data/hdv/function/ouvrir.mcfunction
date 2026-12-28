execute unless score @s hdv.id matches 1.. run function hdv:joueur/nouveau
scoreboard players set @s hdv 0
scoreboard players set @s hdv.cat 0
scoreboard players set @s hdv.page 0
scoreboard players set @s hdv.type 0
scoreboard players set @s hdv.vendre1 0
scoreboard players set @s hdv.vendre10 0
scoreboard players set @s hdv.vendre64 0
scoreboard players set #m hdv.var 0
function hdv:activer
function hdv:discret/couper
playsound minecraft:item.book.page_turn master @s ~ ~ ~ .7 1
function hdv:page/achat
