# Extracteur et cristaux d'affinité

## Jouer
1. Facette, dans la cale de La Grignoteuse (au pied de l'escalier), vend l'extracteur 10 000 Skycoins : un clic pour le prix, un second pour payer.
2. Sur son île personnelle, clic droit (ou touche jeter) : il s'installe là où il tombe. Il faut 3 cases libres côte à côte.
3. Coffre « Entrée » : armes et armures à affinités. 10 s par objet, il est détruit. Coffre « Sortie » : 1 cristal pour 3 points, arrondi au-dessus, dans chaque affinité de l'objet.
4. Table de sertissage, dans l'Artisanat du village : équipement en main, clic droit. +1 point d'une affinité que l'objet a déjà, 3 fois au plus, pour 3, puis 6, puis 9 cristaux.
5. Casser un des deux coffres démonte la machine et rend l'extracteur.

## Installer (serveur arrêté, monde sauvegardé)
1. installer/portalrush-extracteur.zip dans world/datapacks.
2. installer/textures/assets/extracteur dans programme/textures/assets.
3. Démarrer : Facette et la table se posent seules. Ne touche ni donjons.py, ni les îles, ni les autres datapacks.

## Opérateur
/function extracteur:decor/retirer et extracteur:decor/installer ; extracteur:admin/donner (un extracteur et 20 cristaux de chaque).

## Changer
sources/reglages.json (prix, durée, rendement, niveaux, places), puis python images.py et python fabriquer.py.

## Pas essayé
Shader et écran large du créateur, plusieurs joueurs, vente des cristaux à l'hôtel des ventes, lanceur déconnecté pendant le vol.
