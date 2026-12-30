# Champ de blé et de citrouilles aux épouvantails (plateau du carnaval)
- Datapack à part : `portalrush-champ-epouvantails.zip` dans `world/datapacks`, serveur arrêté, monde sauvegardé. Ne touche ni donjons.py ni les textures.
- Se pose seul environ 90 s après le démarrage, dès qu'un joueur est connecté. Message vert à la fin. Version 77be19665c, 2 996 blocs.
- `/function champ_epouvantails:retirer` remet le terrain ; `/function champ_epouvantails:installer` replante tout le champ (utile s'il a été piétiné ou récolté).
- Zone : x -265 à -210, z -6 à 40, sol y 252 et 253 (trait rouge du créateur reprojeté par sources/fit.py).
- Refaire : `python sources/champ.py sortie.zip`. Terrain relevé le 29/12 à 17 h 58 UTC, arbres du plateau compris.
- Contrôle : sources/verif.py, tour.sh, jeu.py (chemins du conteneur d'essai à adapter).
