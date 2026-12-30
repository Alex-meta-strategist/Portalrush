# Au démarrage du serveur et après chaque /reload.
scoreboard objectives add ext.var dummy
scoreboard objectives add ext.qui dummy
scoreboard objectives add ext.dir dummy
scoreboard objectives add ext.t dummy
scoreboard objectives add ext.e dummy
scoreboard objectives add ext.m dummy
scoreboard objectives add ext.vu dummy
scoreboard objectives add ext.fin dummy
scoreboard objectives add ext trigger
scoreboard objectives add ext.clic minecraft.used:minecraft.carrot_on_a_stick
scoreboard objectives add skycoins dummy "Skycoins"
scoreboard players set #4 ext.var 4
scoreboard players set #5 ext.var 5
scoreboard players set #20 ext.var 20
scoreboard players set #90 ext.var 90
scoreboard players set #prix ext.var 10000
scoreboard players set #pts ext.var 3
scoreboard players set #parniveau ext.var 3
scoreboard players add #h ext.var 0
scoreboard players add #dernier ext.m 0
data merge storage extracteur:barres {"b1":{"a":"■","b":"■■■■■■■■■"},"b2":{"a":"■■","b":"■■■■■■■■"},"b3":{"a":"■■■","b":"■■■■■■■"},"b4":{"a":"■■■■","b":"■■■■■■"},"b5":{"a":"■■■■■","b":"■■■■■"},"b6":{"a":"■■■■■■","b":"■■■■"},"b7":{"a":"■■■■■■■","b":"■■■"},"b8":{"a":"■■■■■■■■","b":"■■"},"b9":{"a":"■■■■■■■■■","b":"■"}}
function extracteur:decor/charger
