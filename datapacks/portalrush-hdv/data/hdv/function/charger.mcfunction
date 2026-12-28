# Au démarrage du serveur et après chaque /reload.
scoreboard objectives add skycoins dummy "Skycoins"
scoreboard objectives add hdv trigger
scoreboard objectives add hdv.vendre1 trigger
scoreboard objectives add hdv.vendre10 trigger
scoreboard objectives add hdv.vendre64 trigger
scoreboard objectives add hdv.var dummy
scoreboard objectives add hdv.id dummy
scoreboard objectives add hdv.cat dummy
scoreboard objectives add hdv.page dummy
scoreboard objectives add hdv.type dummy
scoreboard objectives add hdv.lot dummy
scoreboard objectives add hdv.offre dummy
scoreboard objectives add hdv.accord dummy
scoreboard objectives add hdv.prix dummy
scoreboard objectives add hdv.gagne dummy
scoreboard objectives add hdv.quitte minecraft.custom:minecraft.leave_game
scoreboard objectives add hdv.px dummy
scoreboard objectives add hdv.py dummy
scoreboard objectives add hdv.pz dummy
scoreboard objectives add hdv.pr dummy
scoreboard players set #4 hdv.var 4
scoreboard players set #6 hdv.var 6
scoreboard players set #8 hdv.var 8
scoreboard players set #9 hdv.var 9
scoreboard players set #10 hdv.var 10
scoreboard players set #11 hdv.var 11
scoreboard players set #64 hdv.var 64
scoreboard players set #100 hdv.var 100
scoreboard players set #1000 hdv.var 1000
scoreboard players set #commission hdv.var 2
scoreboard players set #maximum hdv.var 20
scoreboard players set #depart hdv.var 100
execute unless data storage hdv:marche types run data modify storage hdv:marche types set value []
execute unless score #dernier_id hdv.id matches 0.. run scoreboard players set #dernier_id hdv.id 0
function hdv:donnees/tout
execute if score #discret hdv.var matches 1 run function hdv:discret/rendre
execute unless data storage hdv:marche marchand run function hdv:marchand/premiere_fois
