#!/usr/bin/env python3
"""Fabrique les fonctions d'une île Portalrush à partir de sa fiche.

    python outils/generer_ile.py ../Portalrush-pierrame

Le script lit  ile.json  dans le dépôt de l'île et écrit :
  - datapacks/<id>-habitants : qui vit où, quand un monstre apparaît, meurt ou revient ;
  - datapacks/<id>-butin/.../butin/remplir.mcfunction : le remplissage des coffres.

Pour déplacer un monstre ou un coffre : change ile.json, puis relance le script.
N'écris rien à la main dans les fichiers fabriqués, ils sont remplacés à chaque fois.
"""
import json
import shutil
import sys
from pathlib import Path

VERSION = 2        # à augmenter pour recréer les monstres déjà présents dans un monde
PRES, LOIN = 40, 72  # un monstre apparaît quand un joueur est à moins de 72 blocs, les plus proches d'abord
FORMAT_DATAPACK = {"min_format": 107, "max_format": 9999}
RACINE = "type=minecraft:item_display,tag=moteur.racine"


def ecrire(chemin, lignes):
    chemin.parent.mkdir(parents=True, exist_ok=True)
    texte = lignes if isinstance(lignes, str) else "\n".join(lignes)
    chemin.write_text(texte.strip("\n") + "\n", encoding="utf8", newline="\n")


def ecrire_json(chemin, objet):
    ecrire(chemin, json.dumps(objet, ensure_ascii=False, indent=2))


def etiquette(pack, espace, nom, fonctions):
    """Inscrit des fonctions dans une étiquette (#espace:nom) : c'est ainsi que les datapacks se parlent."""
    ecrire_json(pack / f"data/{espace}/tags/function/{nom}.json", {"values": fonctions})


def habitants(ile, pack):
    i, nom, postes = ile["id"], ile["nom"], ile["postes"]
    # « crocfauve » est un monstre de cette île ; « autre_ile:monstres/loup » vient d'une autre
    modele = lambda monstre: monstre if ":" in monstre else f"{i}:monstres/{monstre}"
    if pack.exists():
        shutil.rmtree(pack)
    ecrire_json(pack / "pack.mcmeta", {"pack": {"description": f"{nom} : qui vit où", **FORMAT_DATAPACK}})

    def fonction(nom_fonction, lignes):
        if not isinstance(lignes, str):
            lignes = "\n".join(lignes)
        ecrire(pack / f"data/{i}/function/habitants/{nom_fonction}.mcfunction", lignes.replace("ILE", i))

    lieu = lambda p: f'positioned {p["x"]} {p["y"]} {p["z"]}'
    joueur = lambda rayon: f"if entity @a[gamemode=!spectator,distance=..{rayon}]"
    numeros = range(len(postes))

    fonction("charger", """
# Au chargement : prépare les compteurs et lance la boucle.
scoreboard objectives add ILE.var dummy
scoreboard objectives add ILE.etat dummy
scoreboard objectives add ILE.absent dummy
execute unless score #peuplee ILE.var matches 1 run function ILE:habitants/tous_presents
schedule function ILE:habitants/boucle 2s replace""")
    fonction("tous_presents", ["# État de chaque poste : 0 = à faire apparaître, 1 = présent, 2 = vaincu.",
                               "scoreboard players set #peuplee ILE.var 1"]
             + [f"scoreboard players set #p{n} ILE.{o} 0" for n in numeros for o in ("etat", "absent")])
    fonction("boucle", """
# Deux fois par seconde. Trois apparitions au plus par passage, pour ne jamais ralentir le jeu.
schedule function ILE:habitants/boucle 10t replace
execute if score #montage ILE.var matches 1 run return 0
scoreboard players add #tour ILE.var 1
execute if score #tour ILE.var matches 10.. run scoreboard players set #tour ILE.var 0
scoreboard players set #budget ILE.var 3
execute store result score #difficulte ILE.var run difficulty
execute unless score #difficulte ILE.var matches 0 run function ILE:habitants/apparitions
execute if score #tour ILE.var matches 0 run function ILE:habitants/absents/compter
execute if score #tour ILE.var matches 1 run function ILE:habitants/absents/constater
function ILE:habitants/chef/surveiller""")

    apparait = lambda n, p, rayon: (f"execute if score #budget ILE.var matches 1.. if score #p{n} ILE.etat matches 0 {lieu(p)} {joueur(rayon)} "
                                    f'rotated {p["yaw"]} 0 run function ILE:habitants/naitre {{n:{n},monstre:"{modele(p["monstre"])}"}}')
    fonction("apparitions", ["# Une ligne par poste : position, direction du regard, monstre."]
             + [f"# --- joueur à moins de {PRES} blocs"] + [apparait(n, p, PRES) for n, p in enumerate(postes)]
             + [f"# --- joueur à moins de {LOIN} blocs"] + [apparait(n, p, LOIN) for n, p in enumerate(postes)])
    fonction("naitre", f"""
# Installe un monstre endormi à son poste.  Arguments : n (numéro du poste), monstre (son dossier)
$scoreboard players set #p$(n) ILE.etat 1
$scoreboard players set #p$(n) ILE.absent 0
$scoreboard players set #poste moteur.var $(n)
scoreboard players remove #budget ILE.var 1
$function gardes:placer {{monstre:"$(monstre)"}}
tag @e[{RACINE},tag=gardes.nouveau] add ILE.habitant
tag @e[{RACINE},tag=gardes.nouveau] add ILE.v{VERSION}
tag @e[{RACINE},tag=gardes.nouveau,tag={i}.monstres.racine.{ile["chef"]["monstre"]}] add gardes.chef
tag @e[{RACINE},tag=gardes.nouveau] remove gardes.nouveau""")
    fonction("chemin", ["# Un habitant qui rentre demande où est son poste (appelé par #gardes:chemin).",
                        "execute unless entity @s[tag=ILE.habitant] run return 0"]
             + [f'execute if score @s gardes.poste matches {n} {lieu(p)} rotated {p["yaw"]} 0 run return run function gardes:retour/vers_ici' for n, p in enumerate(postes)])
    fonction("vaincu", """
# Un habitant meurt : son poste reste vide. En mode paisible, il reviendra (appelé par #gardes:vaincu).
execute unless entity @s[tag=ILE.habitant] run return 0
execute store result storage ILE:tmp n int 1 run scoreboard players get @s gardes.poste
execute store result score #difficulte ILE.var run difficulty
data modify storage ILE:tmp etat set value 2
execute if score #difficulte ILE.var matches 0 run data modify storage ILE:tmp etat set value 0
function ILE:habitants/noter with storage ILE:tmp
execute if entity @s[tag=gardes.chef] unless score #difficulte ILE.var matches 0 run function ILE:habitants/chef/victoire""")
    fonction("libere", """
# Un habitant trop loin des joueurs est retiré : il réapparaîtra à son poste (appelé par #gardes:libere).
execute unless entity @s[tag=ILE.habitant] run return 0
execute store result storage ILE:tmp n int 1 run scoreboard players get @s gardes.poste
data modify storage ILE:tmp etat set value 0
function ILE:habitants/noter with storage ILE:tmp""")
    fonction("noter", """
# Note l'état d'un poste.  Arguments : n, etat
$scoreboard players set #p$(n) ILE.etat $(etat)
$scoreboard players set #p$(n) ILE.absent 0""")

    # Un monstre effacé par une commande (/kill @e) compte comme vaincu au bout de 20 secondes.
    fonction("absents/compter", ["# Toutes les 5 secondes : chaque poste occupé, près d'un joueur, est soupçonné d'être vide..."]
             + [f"execute if score #p{n} ILE.etat matches 1 {lieu(p)} {joueur(PRES)} run scoreboard players add #p{n} ILE.absent 1" for n, p in enumerate(postes)])
    fonction("absents/constater", ["# ... sauf si son habitant répond présent. Au 4e soupçon, il est déclaré vaincu.",
                                   f"execute as @e[{RACINE},tag=ILE.habitant,tag=!ILE.v{VERSION},scores={{moteur.mort=0}}] at @s run function gardes:quitter",
                                   f"execute as @e[{RACINE},tag=ILE.habitant] run function ILE:habitants/absents/present"]
             + [f"execute if score #p{n} ILE.absent matches 4.. if score #p{n} ILE.etat matches 1 run scoreboard players set #p{n} ILE.etat 2" for n in numeros])
    fonction("absents/present", """
execute store result storage ILE:tmp n int 1 run scoreboard players get @s gardes.poste
function ILE:habitants/absents/innocenter with storage ILE:tmp""")
    fonction("absents/innocenter", "$scoreboard players set #p$(n) ILE.absent 0")

    chef, zone = ile["chef"], ile["chef"]["zone"]
    fonction("chef/surveiller", f"""
# Le chef dort tant que personne n'entre dans sa tente.
execute as @e[{RACINE},tag=ILE.habitant,tag=gardes.chef,scores={{moteur.dort=1,moteur.mort=0}}] {lieu(zone)} if entity @a[tag=moteur.proie,distance=..{zone["rayon"]}] at @s run function gardes:sommeil/reveiller""")
    fonction("chef/reveil", f"""
# Annonce du chef (appelé par #gardes:reveil).
execute unless entity @s[tag=ILE.habitant,tag=gardes.chef] run return 0
title @a[distance=..64] times 8 50 16
title @a[distance=..64] subtitle {{text:"{chef["reveil"]}",color:"yellow"}}
title @a[distance=..64] title {{text:"{chef["nom"]}",color:"gold",bold:true}}
playsound minecraft:entity.ender_dragon.growl hostile @a[distance=..64] ~ ~ ~ 2 0.6
playsound minecraft:entity.lightning_bolt.thunder hostile @a[distance=..64] ~ ~ ~ 1.5 0.7""")
    fonction("chef/victoire", f"""
title @a times 10 80 30
title @a subtitle {{text:"{chef["victoire"]}",color:"yellow"}}
title @a title {{text:"Victoire !",color:"gold",bold:true}}
execute as @a at @s run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 1 1""")

    fonction("reinitialiser", """
# Tous les habitants reviennent à leur poste, même ceux qui ont été vaincus.
function ILE:habitants/effacer
function ILE:habitants/tous_presents
tellraw @a {text:"Tous les habitants sont de retour à leur poste.",color:"green"}""")
    fonction("retirer", ["# Vide l'île de ses habitants, jusqu'à la prochaine réinitialisation.", "function ILE:habitants/effacer"]
             + [f"scoreboard players set #p{n} ILE.etat 2" for n in numeros]
             + ['tellraw @s {text:"Les habitants ont été retirés. « Faire revenir » les remet en place.",color:"yellow"}'])
    fonction("effacer", f"""
execute as @e[{RACINE},tag=ILE.habitant] at @s run function gardes:effacer
execute as @e[{RACINE},tag={i}.monstres.renfort] at @s run function moteur:monstre/effacer""")
    fonction("menu", """
tellraw @s ["",{text:"  Habitants  ",color:"gray"},{text:"[Faire revenir]",color:"light_purple",click_event:{action:"run_command",command:"/function ILE:habitants/reinitialiser"}}," ",{text:"[Retirer]",color:"gray",click_event:{action:"run_command",command:"/function ILE:habitants/retirer"}}]""")

    etiquette(pack, "minecraft", "load", [f"{i}:habitants/charger"])
    for evenement, f in (("chemin", "chemin"), ("vaincu", "vaincu"), ("libere", "libere"), ("reveil", "chef/reveil")):
        etiquette(pack, "gardes", evenement, [f"{i}:habitants/{f}"])
    etiquette(pack, i, "reinitialiser", [f"{i}:habitants/reinitialiser"])
    etiquette(pack, i, "menu", [f"{i}:habitants/menu"])
    return len(postes)


def coffres(ile, pack):
    i, liste = ile["id"], ile["coffres"]
    place = lambda c: f'{c["x"]} {c["y"]} {c["z"]}'
    colonne = lambda c: f'{c["x"]} {c["z"]}'
    remplir = f"function {i}:butin/remplir"
    ecrire(pack / f"data/{i}/function/butin/reinitialiser.mcfunction",
           ["# Remplit tous les coffres à nouveau. Ce qu'on y avait laissé est perdu."]
           + [f"forceload add {colonne(c)}" for c in liste] + [f"schedule {remplir} 30t replace"])
    lignes = ["# Attend que chaque coffre soit chargé, puis le remplace par un coffre neuf."]
    lignes += [f"execute unless loaded {place(c)} run return run schedule {remplir} 20t replace" for c in liste]
    for c in liste:
        lignes += [f"data merge block {place(c)} {{Items:[]}}", f"setblock {place(c)} minecraft:air",
                   f'setblock {place(c)} minecraft:chest[facing={c["sens"]}]{{LootTable:"{i}:coffres/{c["contenu"]}"}}']
    lignes += [f"forceload remove {colonne(c)}" for c in liste]
    lignes += ["# Ces deux tronçons doivent rester chargés : le moteur s'en sert pour ses calculs.", "forceload add -1 -1 0 0",
               'tellraw @a {text:"Les coffres sont de nouveau pleins.",color:"green"}']
    ecrire(pack / f"data/{i}/function/butin/remplir.mcfunction", lignes)
    return len(liste)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    dossier = Path(sys.argv[1])
    fiche = json.loads((dossier / "ile.json").read_text(encoding="utf8"))
    print(habitants(fiche, dossier / f'datapacks/{fiche["id"]}-habitants'), "habitants,",
          coffres(fiche, dossier / f'datapacks/{fiche["id"]}-butin'), "coffres")
