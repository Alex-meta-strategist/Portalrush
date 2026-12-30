# Au démarrage : pose la sortie une seule fois par version.
execute if data storage sortie_slime:etat {version:"b19f96479a"} run return run schedule function sortie_slime:reparer 180s replace
execute if data storage sortie_slime:etat {version:"retiree"} run return 0
schedule function sortie_slime:poser 40s replace
