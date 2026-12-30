# Le serveur Portalrush

Une île principale, et des îles-donjons derrière des portails. Chaque groupe de 1 à 3 joueurs reçoit sa propre copie du donjon.

| Dossier | Rôle |
|---|---|
| `programme/donjons.py` | Récupère les îles, lance le serveur Horizon, prépare et efface les copies |
| `programme/regles.py` | Les règles des portails et des donjons : entrée, mort, victoire, sortie, clé |
| `programme/decors.py`, `maquettes.py` | Les décors d'entrée et les maquettes au-dessus des portails |
| `programme/iles.py`, `terrains.py`, `leger.py` | La lecture des îles, le terrain sous les portails, les mondes allégés |
| `programme/textures/` | Le pack de textures envoyé aux joueurs, en plus de celui des îles |
| `reglages.exemple.json` | Les portails et leurs places. À copier en `reglages.json` à côté du dossier `programme` |
| `datapacks/` | Les datapacks communs, à mettre dans `world/datapacks` |
| `equilibre/` | Le rééquilibrage des armes, armures, monstres et coffres |
| `bonus-armures/` | Le tirage du bonus d'affinité des armures |
| `coffres-gardes/` | Les coffres verrouillés par le monstre le plus proche |
| `objets-pixel-art/` | Les dessins des objets et leurs petits modèles 3D |

## Lancer

Sous Windows, double-clique sur `Lancer le serveur.cmd` (il faut Python). Ailleurs : `python programme/donjons.py`. Si le serveur Horizon n'est pas trouvé tout seul, mets son chemin dans `horizon` (`reglages.json`). Les îles viennent de leurs dépôts GitHub. Un zip placé dans `donjon/telechargements/<île>.zip` passe avant.

## Ce qui n'est pas publié ici

- Le monde, les sauvegardes, les journaux et les données des joueurs.
- `programme/textures/assets/minecraft/shaders/core/text.vsh`, un fichier du jeu retouché. Sans lui, le titre du groupe s'affiche au milieu au lieu d'être en haut à gauche.
- Les quatre enchantements de dégâts retouchés de `portalrush-equilibre`, et les fichiers du jeu dont `equilibre.py` se sert (`objets-de-base.json`, `enchantements-de-base/`). Ils viennent des données de Minecraft : à extraire de ton propre jeu.
- `portalrush-hauteur`, le réglage `dimension_type/overworld.json` du jeu avec `height` et `logical_height` à 448, `min_y` à -64 et `ambient_light` à 0.1. **La ville en a besoin** : sans lui, tout ce qui dépasse la hauteur 319 est perdu.
