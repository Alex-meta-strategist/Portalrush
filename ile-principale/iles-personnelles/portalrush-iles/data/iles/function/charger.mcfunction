# Au démarrage du serveur et après chaque /reload.
scoreboard objectives add iles.var dummy
scoreboard objectives add iles.id dummy
scoreboard objectives add iles.ile dummy
scoreboard objectives add iles.role dummy
scoreboard objectives add iles.b dummy
scoreboard objectives add iles.n dummy
scoreboard objectives add iles.cx dummy
scoreboard objectives add iles.cz dummy
scoreboard objectives add iles.attente dummy
scoreboard objectives add iles trigger
scoreboard objectives add iles.clic minecraft.used:minecraft.carrot_on_a_stick
scoreboard objectives add iles.quitte minecraft.custom:minecraft.leave_game
scoreboard players set #10 iles.var 10
scoreboard players set #20 iles.var 20
scoreboard players set #100 iles.var 100
scoreboard players set #1000 iles.var 1000
scoreboard players set #1200 iles.var 1200
scoreboard players set #pas iles.var 1024
scoreboard players add #h iles.var 0
scoreboard players add #dernier iles.id 0
scoreboard players add #derniere iles.ile 0
execute unless data storage iles:base joueurs run data merge storage iles:base {joueurs:{},iles:{},supprimees:{},chantiers:[]}
execute if data storage iles:base chantiers[0] run schedule function iles:creer/chantier 2s replace
function iles:decor/charger
