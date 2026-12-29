# Au chargement du monde : si cette version des arbres n'est pas encore posée, on la pose.
execute if data storage arbres_plateau:etat {version:"e901c42e96"} run return 0
execute if data storage arbres_plateau:etat {version:"retiree"} run return 0
schedule function arbres_plateau:installer 75s replace
