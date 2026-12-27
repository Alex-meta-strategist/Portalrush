# Sans joueur à proximité, inutile d'animer.
execute if score @s moteur.dort matches 0 run return 0
execute unless entity @a[gamemode=!spectator,distance=..44] run return run scoreboard players add @s moteur.suite 20
function moteur:animation/avancer
