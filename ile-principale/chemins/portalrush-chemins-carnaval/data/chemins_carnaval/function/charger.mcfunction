# Au chargement du monde : si cette version des chemins n'est pas encore posée, on la pose.
execute if data storage chemins_carnaval:etat {version:"56bdd2795a"} run return 0
execute if data storage chemins_carnaval:etat {version:"retiree"} run return 0
schedule function chemins_carnaval:installer 60s replace
