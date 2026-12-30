# Bonus d'affinité des armures (1 à 4 points)
Règle : comme les armes. 80 % de chances d'un bonus, élément au hasard ; 1 point 32 %, 2 points 24 %, 3 points 16 %, 4 points 8 %.
Armures d'avant : tirées une seule fois, la première fois qu'elles sont portées.

## Poser (serveur arrêté, monde sauvegardé)
1. Copier donjon/telechargements dans sauvegardes/telechargements-avant-bonus-armures.
2. Lancer `python bonus_armures.py <serveur-horizon>/donjon/telechargements` : il part des zips en place, il ne remet donc pas d'ancienne version.
   Les zips du dossier telechargements/ d'ici ne valent que si ceux du serveur n'ont pas changé depuis le 29/12, 10:33Z.
3. Démarrer. Premier démarrage plus long : les six îles sont refaites.
Retour en arrière : remettre les zips sauvegardés. Les points déjà tirés restent sur les armures.
À relancer après avoir ajouté une île ou refait un zip. Sans cela, l'armure est quand même tirée quand on la porte.
