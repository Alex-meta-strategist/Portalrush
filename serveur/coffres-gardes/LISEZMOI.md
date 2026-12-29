# Coffres gardés par le monstre le plus proche

## Jouer
1. Un coffre gardé porte une icône : la tête simplifiée de son gardien. Il est verrouillé.
2. Le gardien exact brille un peu (étincelles au-dessus de lui).
3. Quand il meurt, le coffre s'ouvre pour tout le groupe et l'icône disparaît.
4. Sans icône, le coffre est libre. Donjon fini : tous les coffres sont ouverts.

## Règles
- Gardien = le monstre le plus proche (un étage compte plus qu'une distance à plat).
- Le butin du chef et les coffres de son arène sont gardés par le chef.
- Libres : à Clignombre, la salle secrète et les coffres qui n'ont que des statues autour (seule une pioche les blesse, et les pioches sont dans ces coffres) ; à Gloutonnoir, les deux coffres de l'entrée (leur gardien serait plus bas, sans retour possible).

## Installer (serveur arrêté, monde sauvegardé)
1. installer/portalrush-coffres-gardes.zip dans world/datapacks.
2. installer/textures/assets/coffres dans programme/textures/assets.
3. Démarrer. Ne touche ni donjons.py, ni regles.py, ni les zips d'îles.
Retirer : enlever le zip. Un donjon déjà commencé garde ses verrous, un nouveau donjon n'en a pas.

## Nouvelle île, ou coffres et monstres déplacés
Dessiner l'icône dans sources/icones.py (sinon une tête de mort), puis :
python3 fabriquer.py DOSSIER_DU_SERVEUR SORTIE
Il lit donjon/<île>/ile.json : le numéro du monstre dans « postes » est celui du score « #<k>.p<n> <île>.etat » (2 = vaincu).

## Vérifié en jeu (copie, robot, 2026-12-29)
150 coffres, 141 gardés, 9 libres, dans les huit donjons : verrou et icône avant, ouverture après la mort du gardien. Tuer un autre monstre n'ouvre pas. Chef battu : tout s'ouvre. Les gardiens étaient tués par une commande.
Pas essayé : à plusieurs, avec le shader du créateur, un donjon joué en entier avec ces règles.
Le message « verrouillé(e) ! » vient du jeu : seul le début est à nous.
