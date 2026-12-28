# Le vendeur reçoit le prix moins la commission, tout de suite s'il est là, sinon à son retour.
scoreboard players operation #g hdv.var = #prix hdv.var
scoreboard players operation #g hdv.var *= #commission hdv.var
scoreboard players operation #g hdv.var /= #100 hdv.var
scoreboard players operation #x hdv.var = #prix hdv.var
scoreboard players operation #x hdv.var -= #g hdv.var
scoreboard players operation #g hdv.var = #x hdv.var
scoreboard players set #fait hdv.var 0
tag @s add hdv.acheteur
execute as @a if score @s hdv.id = #vendeur hdv.var run function hdv:achat/payer_present with storage hdv:tmp y
tag @s remove hdv.acheteur
execute if score #fait hdv.var matches 0 run function hdv:achat/payer_absent with storage hdv:tmp a
