# Au chargement du monde : si cette version de l'agrandissement n'est pas encore posée, on la pose.
execute if data storage carriere_agrandie:etat {version:"47fbbd82e7"} run return 0
execute if data storage carriere_agrandie:etat {version:"retiree"} run return 0
schedule function carriere_agrandie:installer 120s replace
