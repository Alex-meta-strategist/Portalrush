# Travailler à plusieurs

## Qui touche à quoi

- **Une équipe, une île, un dépôt.** On travaille dans le dépôt de son île sans gêner les autres.
- **Le socle bouge peu.** Une modification ici touche toutes les îles : elle passe par une *pull request* relue par quelqu'un d'autre.
- **On ne modifie pas l'île d'une autre équipe.** On lui propose une *pull request*.

## La règle des noms

Tout ce qui appartient à une île porte le nom de l'île. C'est ce qui permet d'installer dix îles dans le même monde sans conflit.

| Quoi | Forme | Exemple |
|---|---|---|
| Dépôt | `Portalrush-<ile>` | `Portalrush-pierrame` |
| Datapack | `<ile>-<fonction>` | `pierrame-butin` |
| Fonction, coffre, modèle | `<ile>:<fonction>/...` | `pierrame:monstres/crocfauve/creer` |
| Score, étiquette | `<ile>.<nom>` | `pierrame.etat` |

Les noms sont en minuscules, sans accent ni espace. `moteur`, `gardes` et `portalrush` sont réservés au socle.

## Le contenu d'une île

```
Portalrush-<ile>/
  ile.json              la fiche : départ, chef, postes des monstres, coffres
  monde/                le terrain, sans joueur ni datapack
  histoire/             le récit et la fiche du peuple
  fiches/               une page par monstre
  blockbench/           les modèles d'origine
  datapacks/
    <ile>-monstres      comportement, attaques, butin
    <ile>-armes         statistiques et pouvoirs
    <ile>-terrain       décor, départ, remise à neuf
    <ile>-habitants     qui vit où (fabriqué par generer_ile.py)
    <ile>-butin         contenu des coffres
    <ile>-histoire      livres et textes en jeu
  resourcepacks/
    <ile>-textures      ce que le jeu affiche
```

Un monstre d'une autre île peut servir : dans `ile.json`, écris son nom complet, par exemple `"pierrame:monstres/crocfauve"`. Il faut alors installer aussi les monstres de cette île.

## Avant d'envoyer son travail

1. Si `ile.json` a changé : `python outils/generer_ile.py ../Portalrush-<ile>`
2. Toujours : `python outils/verifier.py . ../Portalrush-<ile>`
3. Essayer dans une **copie** du monde, jamais dans le monde où l'on joue.
4. Travailler sur une branche, puis ouvrir une *pull request* qui dit ce qui change en jeu.

Quand une île est jouable, on lui donne un numéro de version (`v1.0`). On note dans son README la version du socle avec laquelle elle a été testée.
