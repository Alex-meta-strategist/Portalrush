# Au démarrage du serveur et après chaque /reload.
scoreboard objectives add carnaval.var dummy
scoreboard objectives add carnaval.marotte dummy
scoreboard objectives add carnaval.sift dummy
scoreboard objectives add carnaval.bonus dummy
scoreboard objectives add carnaval.n dummy
scoreboard objectives add carnaval.dit dummy
scoreboard objectives add carnaval.clic dummy
scoreboard objectives add carnaval.etape dummy
scoreboard objectives add carnaval.nacelle dummy
scoreboard objectives add carnaval.bas dummy
scoreboard objectives add carnaval.y dummy
scoreboard objectives add carnaval.reussites dummy
scoreboard objectives add carnaval.alerte dummy
scoreboard objectives add carnaval.chute dummy
scoreboard objectives add carnaval.sourit dummy
scoreboard objectives add carnaval.visage dummy
scoreboard objectives add carnaval.mort deathCount
scoreboard objectives add affinites.sift dummy
scoreboard players set #seuil carnaval.var 50
scoreboard players add #h carnaval.var 0
execute if data storage carnaval:etat {version:"retire"} run return 0
execute if data storage carnaval:etat {version:"f4032f02dd"} run return 0
function carnaval:installer
