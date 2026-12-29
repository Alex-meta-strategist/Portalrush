# Au chargement : pose les lumières une seule fois, après les portails des donjons.
execute if data storage lumieres:etat {version:"26b6dab319-2"} run return 0
execute if data storage lumieres:etat {version:"retiree"} run return 0
execute if data storage lumieres:etat {version:"26b6dab319"} run return run schedule function lumieres:falaise 120s replace
schedule function lumieres:poser/1 120s replace
