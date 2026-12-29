# Portalrush

Le socle commun de Portalrush : ce qui sert à toutes les îles. Chaque île a son propre dépôt, avec toutes ses données.

| Île | Dépôt |
|---|---|
| **Pierrâme**, l'île où les pierres respirent | [Portalrush-pierrame](https://github.com/Alex-meta-strategist/Portalrush-pierrame) |
| **Vallée des Golems**, où les pierres gravées se souviennent | [Portalrush-golems](https://github.com/Alex-meta-strategist/Portalrush-golems) |
| **Rosépine**, où il ne faut regarder personne trop longtemps | [Portalrush-rosepine](https://github.com/Alex-meta-strategist/Portalrush-rosepine) |
| **Gloutonnoir**, le trou qui avale mais ne mâche pas | [Portalrush-gloutonnoir](https://github.com/Alex-meta-strategist/Portalrush-gloutonnoir) |
| **Malenuit**, où l'on vous attend pour dîner | [Portalrush-malenuit](https://github.com/Alex-meta-strategist/Portalrush-malenuit) |
| **Clignombre**, où il ne faut pas cligner des yeux | [Portalrush-clignombre](https://github.com/Alex-meta-strategist/Portalrush-clignombre) |
| **Termitaille**, une journée normale à la mine | [Portalrush-termitaille](https://github.com/Alex-meta-strategist/Portalrush-termitaille) |
| **Couveciel**, l'île préhistorique où l'on ne touche pas aux œufs | [Portalrush-couveciel](https://github.com/Alex-meta-strategist/Portalrush-couveciel) |

## Ce qu'il y a ici

| Dossier | Fonction |
|---|---|
| `datapacks/portalrush-moteur` | Fait vivre les monstres : horloge, animations, déplacements, blessures. Il ne connaît aucun monstre en particulier |
| `datapacks/portalrush-gardes` | Un monstre qui garde un endroit : dormir, se réveiller, rentrer chez lui |
| `datapacks/portalrush-menu` | Le menu. Chaque île y ajoute ses lignes |
| `datapacks/portalrush-affinites` | Les quatre affinités (Nether, End, Sift, Sculk) : qui bat qui, calcul des dégâts. Réglages dans `affinites.json` |
| `resourcepacks/portalrush-affinites-textures` | Les icônes et l'affichage des affinités |
| `outils/generer_ile.py` | Fabrique les habitants et le remplissage des coffres d'une île, à partir de sa fiche `ile.json` |
| `outils/verifier.py` | Cherche les noms cassés avant de lancer le jeu |
| `outils/atelier/` | Les scripts qui dessinent et fabriquent monstres, armes et terrain d'une île |
| `outils/joueur-robot/` | Un joueur-robot qui essaie les donjons (chemins à adapter) |
| `serveur/` | Le programme des donjons (portails, copies par groupe), les textures du serveur, l'équilibrage, les coffres gardés. Commence par [LISEZMOI.md](serveur/LISEZMOI.md) |
| `ile-principale/` | Ce qui a été construit sur l'île principale, un dossier par lieu. Voir [LISEZMOI.md](ile-principale/LISEZMOI.md) |

L'économie (Skycoins et hôtel des ventes) est sur la branche [`hotel-des-ventes`](https://github.com/Alex-meta-strategist/Portalrush/tree/hotel-des-ventes).

Pour travailler à plusieurs ou créer une île, lis [CONTRIBUER.md](CONTRIBUER.md).

## Installer

Copie les quatre dossiers de `datapacks/` dans le dossier `datapacks` de ton monde, avec ceux de l'île choisie, et `portalrush-affinites-textures` dans tes packs de ressources. Le socle seul ne fait rien apparaître.

Testé avec Minecraft Horizon, version 26.4.1.

## Comment les datapacks se parlent

Le socle pose des questions, l'île répond. Une île s'inscrit dans ces étiquettes de fonctions (`data/<espace>/tags/function/<nom>.json`) :

| Étiquette | Question posée à l'île |
|---|---|
| `#moteur:pose` | Joue la pose suivante de ce monstre (numéro dans `moteur:tmp pose`) |
| `#moteur:reflechir` | Que fait ce monstre ? Posée 5 fois par seconde |
| `#moteur:attente` | Joue son animation de repos |
| `#moteur:bruit`, `#moteur:crier` | Quel son au repos, quel son quand il est touché ? |
| `#moteur:mourir` | Joue sa mort |
| `#moteur:tick`, `#moteur:entretien` | As-tu quelque chose à faire, à chaque tick ou toutes les 5 secondes ? |
| `#moteur:blesse`, `#moteur:mort` | Un monstre vient d'être touché, ou de mourir |
| `#gardes:approche` | Une proie est-elle assez proche de ce garde ? Mettre `#proche moteur.var` à 1 |
| `#gardes:chemin` | Où est le poste de ce garde ? Appeler `gardes:retour/vers_ici` à cet endroit |
| `#gardes:pas` | De combien avance-t-il en un tick ? |
| `#gardes:reveil`, `#gardes:vaincu`, `#gardes:libere`, `#gardes:fin_combat` | Un garde se réveille, meurt, est trop loin des joueurs, ou abandonne le combat |
| `#portalrush:menu` | Quelles lignes ajouter au menu ? |
