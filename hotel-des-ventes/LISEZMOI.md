# L'hôtel des ventes de Portalrush

Ristourne, le marchand, attend sur l'estrade du bâtiment rose. Un clic droit ouvre l'hôtel des ventes. Pas de mod : un datapack (`portalrush-hdv.zip`) et des textures.

## Pour un joueur

- **Acheter** : une catégorie, un objet, puis un lot de 1, 10 ou 64. C'est toujours l'offre la moins chère qui part.
- **Vendre** : clique sur un objet de ton inventaire, écris le prix du lot, choisis 1, 10 ou 64. L'objet quitte ton inventaire aussitôt.
- **Mes ventes** : ce que tu vends (20 lots au plus), ce que tu as déjà gagné, et de quoi annuler.
- L'argent d'une vente arrive tout seul, moins 2 % de commission. Si tu étais absent, il t'attend à ton retour.
- Les monstres des îles donnent des Skycoins à tous les joueurs à moins de 48 blocs.

## Pour un opérateur

| Commande | Effet |
|---|---|
| `/function hdv:marchand/ville` | remet Ristourne à sa place dans la ville |
| `/function hdv:marchand/ici` | déplace Ristourne là où tu es, tourné comme toi |
| `/function hdv:marchand/retirer` | l'enlève (les ventes restent) |
| `/function hdv:admin/donner {joueur:"Pseudo",montant:500}` | donne des Skycoins (un montant négatif en retire) |
| `/data get storage hdv:journal ventes` | les 100 dernières ventes, pour départager une dispute |

Pour donner des Skycoins depuis un autre datapack : `scoreboard players add <joueur> skycoins <montant>`.

## Installer sur le serveur

1. Arrête le serveur.
2. Copie `portalrush-hdv.zip` dans `world/datapacks`.
3. Ouvre `portalrush-hdv-textures.zip` et copie son dossier `assets/hdv` dans `programme/textures/assets`. Le serveur l'ajoute tout seul à son pack.
4. Relance le serveur. Ristourne s'installe quelques secondes après le premier démarrage.

## Changer quelque chose

Prix, commission, gains des monstres, place et nom du marchand : `reglages.json`, puis `python fabriquer.py` (il faut `pip install pillow numpy fonttools cairocffi`). Les fichiers à copier arrivent dans `sortie/`.

| Fichier | Ce qu'il décide |
|---|---|
| `dessin.py` | couleurs et formes de la fenêtre |
| `pages.py` | ce que montre chaque page, et les textes |
| `fabriquer.py` | les règles : acheter, vendre, annuler, payer |
| `marchand.py` | l'apparence de Ristourne |
| `catalogue.py` | le nom, l'icône et la catégorie de chaque objet, à refaire quand Minecraft en ajoute |
| `icones_armes.py` | les icônes des armes, à refaire quand une île a de nouvelles armes |
| `essais/verifier_en_jeu.py` | 61 vérifications à lancer dans une copie du monde, jamais sur le vrai : elles vident le marché |

Une nouvelle île doit ajouter ses monstres dans `gains` pour qu'ils donnent des Skycoins.

Polices : Cabin Condensed et Berkshire Swash, licence libre SIL OFL (`donnees/LICENCE-*.txt`). Les icônes des objets du jeu ne sont pas dans le pack : elles viennent du jeu de chaque joueur.

Testé avec Minecraft Horizon 26.4.1.
