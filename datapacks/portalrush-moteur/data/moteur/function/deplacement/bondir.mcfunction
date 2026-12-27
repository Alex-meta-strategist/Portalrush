# Lance le corps vers la proie, plus fort si elle est loin.
function moteur:deplacement/viser
scoreboard players set #loin moteur.var 1
execute if entity @a[tag=moteur.proie,distance=..6.6] run scoreboard players set #loin moteur.var 0
execute at @s rotated ~ 0 if score #loin moteur.var matches 0 positioned 0.0 0.0 0.0 run summon minecraft:marker ^ ^0.40 ^0.85 {Tags:["moteur.vecteur"]}
execute at @s rotated ~ 0 if score #loin moteur.var matches 1 positioned 0.0 0.0 0.0 run summon minecraft:marker ^ ^0.46 ^1.40 {Tags:["moteur.vecteur"]}
data modify entity @s Motion set from entity @e[type=minecraft:marker,tag=moteur.vecteur,limit=1] Pos
kill @e[type=minecraft:marker,tag=moteur.vecteur]
playsound minecraft:entity.ravager.roar hostile @a[distance=..48] ~ ~ ~ 0.7 1.4
