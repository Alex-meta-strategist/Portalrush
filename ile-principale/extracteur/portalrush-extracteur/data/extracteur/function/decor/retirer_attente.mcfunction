execute in minecraft:overworld run forceload add -578 -147 -568 -137
execute in minecraft:overworld run forceload add -13 171 -9 175
execute in minecraft:overworld unless loaded -578 300 -147 run return run schedule function extracteur:decor/retirer_attente 2s replace
execute in minecraft:overworld unless loaded -578 300 -137 run return run schedule function extracteur:decor/retirer_attente 2s replace
execute in minecraft:overworld unless loaded -568 300 -147 run return run schedule function extracteur:decor/retirer_attente 2s replace
execute in minecraft:overworld unless loaded -568 300 -137 run return run schedule function extracteur:decor/retirer_attente 2s replace
execute in minecraft:overworld unless loaded -13 300 171 run return run schedule function extracteur:decor/retirer_attente 2s replace
execute in minecraft:overworld unless loaded -13 300 175 run return run schedule function extracteur:decor/retirer_attente 2s replace
execute in minecraft:overworld unless loaded -9 300 171 run return run schedule function extracteur:decor/retirer_attente 2s replace
execute in minecraft:overworld unless loaded -9 300 175 run return run schedule function extracteur:decor/retirer_attente 2s replace
schedule function extracteur:decor/retirer_suite 2s replace
