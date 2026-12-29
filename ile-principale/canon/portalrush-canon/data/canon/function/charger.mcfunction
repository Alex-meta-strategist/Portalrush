# Au démarrage du serveur et après chaque /reload.
scoreboard objectives add skycoins dummy "Skycoins"
scoreboard objectives add canon.var dummy
scoreboard objectives add canon.t dummy
scoreboard objectives add canon.vu dummy
scoreboard objectives add canon.fin dummy
scoreboard objectives add canon.mort deathCount
scoreboard players set #prix canon.var 500
execute if data storage canon:etat {version:"retire"} run return 0
execute if data storage canon:etat {version:"4f5dec3cca"} run return 0
function canon:installer
