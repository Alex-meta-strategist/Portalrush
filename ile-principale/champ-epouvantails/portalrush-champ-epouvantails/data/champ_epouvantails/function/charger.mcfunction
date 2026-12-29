# Au chargement du monde : si cette version du champ n'est pas encore posée, on la pose.
execute if data storage champ_epouvantails:etat {version:"77be19665c"} run return 0
execute if data storage champ_epouvantails:etat {version:"retiree"} run return 0
schedule function champ_epouvantails:installer 90s replace
