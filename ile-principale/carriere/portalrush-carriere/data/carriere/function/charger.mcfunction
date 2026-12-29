# Au chargement du monde : si cette version de la carrière n'est pas encore posée, on la pose.
execute if data storage carriere:etat {version:"711b177f14"} run return 0
execute if data storage carriere:etat {version:"retiree"} run return 0
schedule function carriere:installer 90s replace
