# Au chargement du monde ou après /reload.
scoreboard objectives add moteur.var dummy
# animation jouée
scoreboard objectives add moteur.anim dummy
# prochaine pose de l'animation
scoreboard objectives add moteur.pose dummy
# instant où jouer cette pose
scoreboard objectives add moteur.suite dummy
# 1 = attaque ou autre action en cours
scoreboard objectives add moteur.action dummy
# 1 = en train de mourir
scoreboard objectives add moteur.mort dummy
# instant de la prochaine attaque possible
scoreboard objectives add moteur.recharge dummy
# instant du prochain pouvoir possible
scoreboard objectives add moteur.recharge2 dummy
# instant du prochain grognement
scoreboard objectives add moteur.bruit dummy
# points de vie x 100
scoreboard objectives add moteur.vie dummy
# 1 = teinté en rouge après un coup
scoreboard objectives add moteur.rouge dummy
# instant où la teinte rouge disparaît
scoreboard objectives add moteur.rouge_fin dummy
# évite de passer de la marche au repos pour un arrêt très court
scoreboard objectives add moteur.arret dummy
# durée minimale entre deux changements d'allure
scoreboard objectives add moteur.depart dummy
# ticks passés en l'air pendant un bond
scoreboard objectives add moteur.saut dummy
# instant où un effet visuel disparaît
scoreboard objectives add moteur.fin dummy
# temps passé loin de tout joueur
scoreboard objectives add moteur.loin dummy
# 0 normale, 1 à l'arrêt face à la proie, 2 course
scoreboard objectives add moteur.allure dummy
# décalage (0 à 3) pour ne pas faire réfléchir tous les monstres au même tick
scoreboard objectives add moteur.phase dummy
# 1 = endormi, sans IA
scoreboard objectives add moteur.dort dummy
# 1 = ne combat pas, retourne quelque part
scoreboard objectives add moteur.rentre dummy
# nombres constants
scoreboard players set #4 moteur.var 4
scoreboard players set #6 moteur.var 6
scoreboard players set #20 moteur.var 20
scoreboard players set #autres moteur.var 0
scoreboard players set #frappe moteur.var 0
scoreboard players set #eph moteur.var 0
# les directions sont calculées avec un repère posé en 0 0 0 : ce tronçon doit rester chargé
forceload add -1 -1 0 0
schedule function moteur:entretien/boucle 5s replace
schedule function moteur:entretien/orphelins 20s replace
