# Au démarrage du serveur et après chaque /reload.
scoreboard objectives add academie.var dummy
scoreboard players set #dix academie.var 10
scoreboard players set #100 academie.var 100
scoreboard players set #200 academie.var 200
scoreboard objectives add academie.secoue dummy
scoreboard objectives add academie.fin dummy
scoreboard players set #h academie.var 0
scoreboard players set #loin academie.var 0
execute if data storage academie:etat {version:"retire"} run return 0
execute if data storage academie:etat {version:"ce3ae87a6e"} run return 0
# Mêmes blocs que la dernière pose : on ne refait que les tableaux, sans toucher à la ville.
execute if data storage academie:etat {version:"8e65b2b510"} run return run schedule function academie:textes 5s replace
execute if data storage academie:etat {blocs:"b650a345f4"} run return run schedule function academie:textes 5s replace
function academie:installer
