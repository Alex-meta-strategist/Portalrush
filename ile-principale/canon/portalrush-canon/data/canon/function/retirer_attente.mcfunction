execute in minecraft:overworld run forceload add -163 28 -151 40
execute in minecraft:overworld if loaded -163 303 28 if loaded -163 303 40 if loaded -151 303 28 if loaded -151 303 40 run return run schedule function canon:retirer_suite 2s replace
schedule function canon:retirer_attente 2s replace
