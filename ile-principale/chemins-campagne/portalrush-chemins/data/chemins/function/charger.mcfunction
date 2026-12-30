# Au chargement du monde : si cette version des chemins n'est pas encore posée, on la pose.
execute if data storage chemins:etat {version:"60418194e5"} run return 0
execute if data storage chemins:etat {version:"retiree"} run return 0
schedule function chemins:installer 15s replace
