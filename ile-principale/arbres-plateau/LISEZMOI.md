# Saules pleureurs et arbres morts du plateau
- Datapack à part : `portalrush-arbres-plateau.zip` dans `world/datapacks`, serveur arrêté, monde sauvegardé. Ne touche ni donjons.py ni les textures.
- Se pose tout seul environ 75 s après le démarrage, dès qu'un joueur est connecté. Message vert à la fin.
- `/function arbres_plateau:retirer` remet le terrain d'avant ; `/function arbres_plateau:installer` replante.
- 31 saules (cinq allures, quatre feuillages) et 12 arbres morts (six allures, deux bois), 13800 blocs, version:"e901c42e96". Première version (15 et 7) : v1/
- Refaire : `python sources/arbres.py sortie.zip`. Terrain relevé le 29/12 à 17 h UTC (donnees/carte.npz). zones.npy = traits du créateur reprojetés (cale.py). interdit.json = cases des décors de Clignombre et de Malenuit, jamais touchées.
- Contrôle : sources/verif.py (chemins du conteneur d'essai à adapter).
