# Mort dans un donjon, version 4 (2026-12-29)
Demande du créateur : expulsion à la deuxième mort. 1re mort : retour au début du donjon ; 2e mort dans la même copie : devant le portail, équipement gardé, compagnons non touchés.

- `regles.py` remplace `programme/regles.py` (sha256 1b8551bef1c1). À poser seulement si celui en place est 8a95bf0aa6fa (= `regles-avant.py`), sinon reporter les changements. `donjons.py` ne change pas.
- Réglage : constante `MORTS = 2`.
- Installer : serveur arrêté, sauvegarder l'ancien fichier, copier, démarrer (le datapack se refait seul).
- Vérifié en jeu sur une copie : seul dans les 8 donjons ; à deux dans Termitaille ; sortir puis revenir dans la même copie garde le compte ; mourir sur la map reste sur la map.
- Pas essayé : déconnexion sur l'écran de mort, trois joueurs, mort par un vrai monstre (coups simulés par commande).
- La copie d'essai a une carte ancienne : la sortie de Termitaille y est dans la roche. Sur le vrai monde la place est libre (blocs lus le 2026-12-29).
