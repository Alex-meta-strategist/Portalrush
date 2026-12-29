# À chaque démarrage : si le décor de Malenuit a été reposé, il a pu percer ces quelques murs.
execute in minecraft:overworld run forceload add -126 86 -99 107
execute in minecraft:overworld unless loaded -120 253 88 run return run schedule function sortie_slime:reparer 10t replace
execute in minecraft:overworld unless loaded -120 253 104 run return run schedule function sortie_slime:reparer 10t replace
execute in minecraft:overworld unless loaded -104 253 88 run return run schedule function sortie_slime:reparer 10t replace
execute in minecraft:overworld unless loaded -104 253 104 run return run schedule function sortie_slime:reparer 10t replace
execute in minecraft:overworld if block -109 255 95 minecraft:air run setblock -109 255 95 minecraft:light_blue_concrete
execute in minecraft:overworld if block -109 255 95 minecraft:light run setblock -109 255 95 minecraft:light_blue_concrete
execute in minecraft:overworld if block -110 254 96 minecraft:air run setblock -110 254 96 minecraft:dark_prismarine
execute in minecraft:overworld if block -110 254 96 minecraft:light run setblock -110 254 96 minecraft:dark_prismarine
schedule function sortie_slime:ranger 15s replace
