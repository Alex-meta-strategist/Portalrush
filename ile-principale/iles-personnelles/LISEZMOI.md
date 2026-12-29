# Îles personnelles

## Jouer
1. L'« Île de poche » est toujours au 9e emplacement. Clic droit : interface. Brumelin, près de la fontaine, ouvre la même.
2. Bout du ponton : sans île, on propose d'en créer ou d'en rejoindre une ; avec une île, on y part.
3. Rejoindre : demander à un joueur connecté, ou être invité. 8 membres au plus, en plus du propriétaire.
4. Le propriétaire choisit qui construit, exclut, déplace le point d'arrivée, supprime l'île.
5. Générateur : un coffre au bout de l'allée. Un objet par seconde tant que quelqu'un est sur l'île ; plein, il s'arrête et reprend dès qu'il y a de la place. Sur 1 000 : pierre 870, charbon 50, fer 35, cuivre 22, redstone 10, or 6, lapis 5, diamant 1, émeraude 1 (reglages.json). Les îles de l'ancienne version se convertissent seules quand un joueur y vient.

## Règles
Terrain de 256 x 256 blocs. Tomber ramène au point d'arrivée. Un non-membre est renvoyé en ville. Un membre sans droit ne casse ni ne pose rien, mais ouvre les coffres. 2 minutes entre deux créations. Un joueur ne fait partie que d'une île. Les minerais ne donnent pas de Skycoins : ils se vendent à l'hôtel des ventes.

## Opérateur
/function iles:admin/rendre {ile:N} rend une île supprimée. /function iles:decor/retirer remet le cristal et la fontaine ; iles:decor/installer l'enlève.

## Installer (serveur arrêté, monde sauvegardé)
1. installer/portalrush-iles.zip dans world/datapacks.
2. portalrush-hdv.zip : refaire depuis celui en place avec sources/retoucher_hdv.py, et la même retouche dans hdv/fabriquer.py (ligne MAROTTE).
3. textures-iles.zip dans programme/textures/assets.
4. Démarrer : le décor se pose seul.

## Vérifié sur copie, 2 joueurs
Création, demande, invitation, acceptation, refus, exclusion, départ, suppression, restitution, droit de construire, générateur, objet (jeté, déplacé, inventaire plein, mort), chute, limite, intrus, redémarrage, refus en donjon, hôtel des ventes, PNJ, ponton, cristal retiré et remis.

## Pas essayé
donjons.py en marche, vrai donjon joué, 3 joueurs et plus, shader du créateur, écran large.
