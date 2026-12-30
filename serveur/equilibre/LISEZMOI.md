# Équilibre des équipements, monstres et coffres (2026-12-29)

`equilibre.py` part des zips d'îles tels qu'ils sont posés et fabrique :
- `donjon/telechargements/<île>.zip` et `socle.zip` modifiés (armes, armures, vie et dégâts des monstres, coffres) ;
- `world/datapacks/portalrush-equilibre.zip` (objets de base : bois, pierre, fer, diamant, netherite, arcs ; objets déjà possédés ; enchantements de dégâts ; joueur figé par la Méduse).

    python equilibre.py <donjon/telechargements> <world/datapacks> [dossier de sortie]

Tous les réglages sont en haut du script. Un zip déjà traité porte un fichier `equilibre.json` et n'est pas retouché :
pour changer un réglage, repartir des zips d'origine (`sauvegardes/fichiers-avant-equilibre`).

## Quand le relancer
Après avoir refait un zip d'île ou `socle.zip`, et après `bonus_armures.py`.
Version 2 du script : il retire aussi du butin les armes et armures de base (BASE), sauf le bouclier à Rosépine, et peut être relancé sur les zips en place.
Pour une nouvelle île : ajouter la vie de ses monstres (VIE), leurs dégâts (DEGATS, DEGATS_CHEF) et ses armes (POUVOIRS).

## Poser
1. Serveur arrêté.
2. Copier `world` dans `sauvegardes/world-avant-equilibre`, et `donjon/telechargements` + `world/datapacks` dans `sauvegardes/fichiers-avant-equilibre`.
3. Lancer le script sur les fichiers en place.
4. Redémarrer : les îles se refont, ce démarrage est plus long.

## Revenir en arrière
Serveur arrêté : remettre les zips de `fichiers-avant-equilibre` et retirer `portalrush-equilibre.zip`.
Les objets déjà modifiés gardent leurs nouvelles valeurs ; pour les retrouver aussi, remettre `world-avant-equilibre`.
