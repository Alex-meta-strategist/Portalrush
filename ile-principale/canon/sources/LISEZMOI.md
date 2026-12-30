# Le canon à joueurs

Boutefeu, le canonnier, attend sur le plateau au-dessus de Malenuit, près du portail de Gloutonnoir. Deux clics droits : le premier annonce le prix, le second paie et tire. Il faut un tube de lubrifiant de Gloutonnoir sur soi (il n'est pas pris) et 500 Skycoins.

| Commande | Effet |
|---|---|
| `/function canon:installer` | repose le canon et Boutefeu |
| `/function canon:retirer` | les enlève et remet le terrain d'avant |

## Installer

1. Arrête le serveur et sauvegarde le monde.
2. Copie `portalrush-canon.zip` dans `world/datapacks`.
3. Copie `boutefeu.png` dans `programme/textures/assets/canon/textures/entity/`.
4. Relance le serveur. Le canon se pose tout seul quelques secondes après, une fois par version.

Prix, places, inclinaison et durée du vol : `reglages.json`, puis `python fabriquer.py`. Si tu déplaces le canon, `donnees/terrain.json` doit contenir les blocs du nouvel endroit. L'apparence de Boutefeu : `artificier.py` (Pillow).
