# Au chargement du monde ou après /reload.
scoreboard objectives add affinites.var dummy
# les points : pour un joueur, ce qu'il porte ; pour un monstre, sa nature
scoreboard objectives add affinites.nether dummy "Nether"
scoreboard objectives add affinites.end dummy "End"
scoreboard objectives add affinites.sift dummy "Sift"
scoreboard objectives add affinites.sculk dummy "Sculk"
scoreboard objectives add affinites.total dummy
# l'armure d'un monstre
scoreboard objectives add affinites.armure dummy
# vie d'un monstre juste après son dernier coup, et instant de ce coup
scoreboard objectives add affinites.vie dummy
scoreboard objectives add affinites.instant dummy
# dégâts donnés par un joueur, x 10, pour les créatures ordinaires
scoreboard objectives add affinites.frappe minecraft.custom:minecraft.damage_dealt
# instant où un chiffre disparaît
scoreboard objectives add affinites.fin dummy
scoreboard players set #2 affinites.var 2
scoreboard players set #5 affinites.var 5
scoreboard players set #10 affinites.var 10
scoreboard players set #50 affinites.var 50
scoreboard players set #100 affinites.var 100
scoreboard players set #1000 affinites.var 1000
scoreboard players set #10000 affinites.var 10000
scoreboard players set #100000 affinites.var 100000
scoreboard players set #-1 affinites.var -1
scoreboard players add #t affinites.var 0
scoreboard players add #chiffres affinites.var 0
