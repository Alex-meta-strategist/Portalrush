# Au chargement du monde : si cette version de la ville n'est pas encore posée, on la pose.
execute unless data storage ville:etat {couleurs:"a7edf2c548"} run schedule function ville:couleurs 20s replace
execute if data storage ville:etat {version:"28c1b4196f"} run return 0
execute if data storage ville:etat {version:"retiree"} run return 0
schedule function ville:installer 5s replace
