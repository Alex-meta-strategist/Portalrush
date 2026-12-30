# Les chemins de campagne et le pont cassé

`portalrush-chemins.zip` va dans `world/datapacks` du serveur. Il se pose tout seul au démarrage, une fois par version.
`/function chemins:retirer` remet le terrain d'avant (non essayé en jeu), `/function chemins:installer` repose tout.

Changer un tracé ou le pont : `chemins.py`, puis `python fabriquer.py` (numpy). `terrain_actuel.npz` est la map du 28 décembre 2026, ville comprise, avant les chemins : ne pas l'effacer, ni `touche.json`.
`passe.py` vérifie qu'on ne traverse pas au pont, `lire.py` relève la map, `rendu.py` dessine une vue.
