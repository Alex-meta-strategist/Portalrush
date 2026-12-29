# Le Carnaval des Derniers Rires (île principale)

## Jouer
1. Entre par l'arche au grand masque (x -199, z 84) et suis l'allée de sable jusqu'à Grelotin (x -219, z 92).
2. Clic droit sur lui, quatre fois : il met en garde, puis donne la Marotte. Elle est liée au joueur : jetée, perdue à la mort ou copiée, elle revient, toujours une seule fois.
3. À partir de 50 de Sift, elle donne Saut amélioré II. En dessous, rien.
4. Le Saut du Fou part du tremplin rouge et blanc : 27 étapes, trois nacelles, une cloche à l'arrivée pour revenir. Une chute ramène au tremplin, sans dégâts. Il faut passer par les trois nacelles pour gagner.
5. Les forains (Fil, Dame Soupir, Mère Murmure, Monsieur Révérence) parlent et n'attaquent pas.

## Installer (serveur arrêté, monde sauvegardé)
1. Vérifier que le portalrush-hdv.zip en place est toujours celui de 102 712 octets. Sinon, refaire la retouche (une ligne en double dans vente/lire et page/vente_objet, avec carnaval_marotte à la place de affinites_fiche).
2. installer/portalrush-carnaval.zip et portalrush-hdv.zip dans world/datapacks.
3. Contenu de installer/textures-carnaval.zip dans programme/textures.
4. Même retouche dans hdv/fabriquer.py (lignes 319 à 332).
5. Démarrer. Le décor se pose tout seul en moins d'une minute.

Revenir en arrière : /function carnaval:retirer (le diamant vert revient aussi).
Avant d'installer une version où le décor a changé : /function carnaval:retirer, puis /function carnaval:installer.

## Vérifié en jeu, sur une copie de l'île
15 401 blocs relus et 302 affichages présents ; retour en arrière exact ; dialogues ; Marotte jetée, copiée, perdue à la mort, retirée à qui n'y a pas droit, invendable ; 49 de Sift = rien, 50 = bonus ; 27 étapes réussies par un robot avec le bonus, 8 marches manquées sans ; chute sans dégâts ; victoire ; cloche ; redémarrage.

Version du 29/12 (10 h 45) : la roulotte des coulisses est à droite des stands ; le terrain d'origine revient à son ancienne place (663 blocs relus).

## Pas essayé
À plusieurs, avec le shader, avec une vraie armure (le Sift a été donné par une épée d'essai), avec donjons.py en marche, avec des perles ou des élytres.

## La Marotte sourit pendant une chute (2026-12-29, pas encore posé)
- Chute de plus de 3 blocs (4 avec le bonus de saut) : yeux ronds, puis grand sourire, dans la main et dans la barre. Retour au calme environ une seconde et demie après. Dans le Saut du Fou : 7 blocs, ou quand Grelotin rattrape le joueur.
- Poser, serveur arrêté : portalrush-carnaval.zip dans world/datapacks, textures/assets/carnaval dans programme/textures/assets/carnaval. La carte n'est pas touchée (même version f4032f02dd). Ancienne version : installer/avant-sourire/.
- Piège : dans un item_modifier, la clé est "type" et non "function" ; une erreur là empêche tout le serveur de démarrer.
