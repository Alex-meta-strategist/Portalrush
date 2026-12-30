execute in minecraft:overworld run forceload add -40 60 120 260
execute in minecraft:overworld unless loaded -40 300 60 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded -40 300 100 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded -40 300 140 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded -40 300 180 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded -40 300 220 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded -40 300 260 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded -8 300 60 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded -8 300 100 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded -8 300 140 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded -8 300 180 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded -8 300 220 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded -8 300 260 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 24 300 60 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 24 300 100 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 24 300 140 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 24 300 180 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 24 300 220 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 24 300 260 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 56 300 60 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 56 300 100 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 56 300 140 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 56 300 180 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 56 300 220 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 56 300 260 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 88 300 60 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 88 300 100 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 88 300 140 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 88 300 180 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 88 300 220 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 88 300 260 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 120 300 60 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 120 300 100 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 120 300 140 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 120 300 180 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 120 300 220 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld unless loaded 120 300 260 run return run schedule function ville:installer/fin 10t replace
execute in minecraft:overworld run function ville:textes
# Le point de départ des joueurs passe au milieu de la place.
execute in minecraft:overworld run setworldspawn 15 300 203 180 0
gamerule minecraft:respawn_radius 3
# Quelqu'un qui se trouve dans un mur est ramené sur la place.
execute in minecraft:overworld as @a[x=-60,y=285,z=60,dx=190,dy=80,dz=210,gamemode=!spectator] at @s unless block ~ ~1 ~ minecraft:air run tp @s 15.5 300 203.5 180 0
data modify storage ville:etat version set value "28c1b4196f"
execute in minecraft:overworld run forceload remove -40 60 120 260
tellraw @a {text:"La ville de départ est prête.",color:"green"}
