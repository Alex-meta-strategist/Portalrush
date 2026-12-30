# La ville de départ

Deux datapacks, dans `world/datapacks` :

- `portalrush-hauteur.zip` relève le plafond du monde de 319 à 383. **À garder tant que la ville est là** : sans lui, les toits sont perdus.
- `portalrush-ville.zip` pose la ville au démarrage du serveur, une seule fois par version.

En jeu, pour un opérateur :

| Commande | Effet |
|---|---|
| `/function ville:retirer` | enlève la ville, remet le terrain et l'ancien point de départ |
| `/function ville:installer` | repose la ville comme neuve |

Pour changer la ville : modifier `ville.py` (bâtiments, place, routes) ou `murailles.py`, puis `python fabriquer.py` (il faut numpy) et copier le zip dans `world/datapacks`. La nouvelle version remplace l'ancienne au prochain démarrage.
`terrain_avant.npz` est la map telle qu'elle était avant la ville, `touche.json` la liste des blocs que la ville a changés : à ne pas effacer.

## Changer seulement des couleurs

Depuis le 28 décembre 2026, la montgolfière est rouge et blanche (trait rouge au sol) et le dirigeable turquoise et or (trait jaune).
`couleurs.json` liste les blocs à repeindre, avec l'ancienne et la nouvelle couleur. Le zip installé a été fait par `python fabriquer.py portalrush-ville.zip 28c1b4196f` : le numéro à la fin dit « cette ville est déjà posée, ne la repose pas », donc seuls ces blocs changent et le point de départ reste où il est.
`/function ville:couleurs` relance la peinture. Sans numéro, `fabriquer.py` donne une nouvelle version : toute la ville est reposée et le point de départ revient sur la place.
