# Maison des affinités et mannequins (datapack portalrush-academie)

- `python images.py <pack>/assets/affinites/textures/font` dessine la roue et la peau, puis `python fabriquer.py` fabrique `sortie/portalrush-academie.zip`.
- `donnees/terrain.json` : les blocs d'avant, relevés sur la copie de la carte du 2026-12-28 (`terrain.py`).
- `/function academie:installer` pose tout, `/function academie:retirer` remet le terrain d'avant (arbres compris).
- Mannequins : 25 points de leur élément, armure 0. Un husk invisible prend les coups, le calcul vient de `affinites:coup/calculer`.
- `essais/coups.py` : l'essai des coups contre la formule. Le dossier `essais` dépend du serveur d'essai de Claude.

## Installer (serveur arrêté)
1. Sauvegarder le monde et vérifier que les blocs de terrain.json sont toujours ceux de la carte.
2. `portalrush-academie.zip` dans `serveur-horizon/world/datapacks/`.
3. Le dossier `academie` dans `serveur-horizon/programme/textures/assets/`.
4. Lancer le serveur. La pose se fait seule au premier démarrage.
