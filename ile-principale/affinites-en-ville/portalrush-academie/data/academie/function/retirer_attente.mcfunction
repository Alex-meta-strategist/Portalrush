execute in minecraft:overworld run forceload add 17 97 57 131
execute in minecraft:overworld if loaded 17 303 97 if loaded 17 303 131 if loaded 57 303 97 if loaded 57 303 131 run return run schedule function academie:retirer_suite 2s replace
schedule function academie:retirer_attente 2s replace
