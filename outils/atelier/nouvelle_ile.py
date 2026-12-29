"""Prépare le dossier d'une nouvelle île Portalrush, prêt à remplir.

    python nouvelle_ile.py ../Portalrush-brumelune --nom "Brumelune" --devise "L'île qui dort debout"

L'identifiant de l'île est tiré du nom du dossier (brumelune). Un dépôt GitHub vide, tout juste cloné, convient. N'écrase jamais une île existante.
"""
import argparse
import json
import re
from pathlib import Path

from fabriquer_monstres import ecrire, ecrire_json

LIEN = "https://github.com/Alex-meta-strategist/"


def creer(dossier, nom, devise):
    dossier = Path(dossier)
    m = re.fullmatch(r"Portalrush-([a-z][a-z0-9_]*)", dossier.name)
    if not m:
        raise SystemExit("Le dossier doit s'appeler Portalrush-<ile>, avec <ile> en minuscules, sans accent ni espace")
    if dossier.exists() and {f.name for f in dossier.iterdir()} - {".git", "README.md", "LICENSE", ".gitignore"}:
        raise SystemExit(f"{dossier} contient déjà quelque chose : je n'écrase rien")
    I = m[1]
    fn = lambda pack, f, t: ecrire(dossier / f"datapacks/{I}-{pack}/data/{I}/function/{f}.mcfunction", t.replace("%ILE%", I))
    tag = lambda pack, espace, n, v: ecrire_json(dossier / f"datapacks/{I}-{pack}/data/{espace}/tags/function/{n}.json", {"values": v}, True)
    for pack, texte in (("terrain", "bâtiments, départ et remise à neuf"), ("butin", "contenu et remplissage des coffres"), ("histoire", "les livres")):
        ecrire_json(dossier / f"datapacks/{I}-{pack}/pack.mcmeta", {"pack": {"description": f"{nom} : {texte}", "min_format": 107, "max_format": 9999}}, True)
    s = lambda t: json.dumps(t, ensure_ascii=False)
    bouton = lambda texte, couleur, f: f'{{text:"[{texte}]",color:"{couleur}",click_event:{{action:"run_command",command:"/function {I}:{f}"}}}}'

    # la fiche de l'île : positions à remplir une fois le terrain fait
    ecrire_json(dossier / "ile.json", {"id": I, "nom": nom, "devise": devise, "niveau": 1, "depart": {"x": 0, "y": None, "z": 0, "yaw": 0},
                                       "chef": {"monstre": "a_choisir", "nom": "À choisir", "reveil": "Phrase affichée à son réveil", "victoire": "Phrase affichée à sa mort", "zone": {"x": 0, "y": 100, "z": 0, "rayon": 20}},
                                       "tentes": [], "postes": [], "coffres": []}, True)
    ecrire_json(dossier / "monstres.json", {"monstres": {}, "charger": [], "tick": []}, True)
    ecrire_json(dossier / "armes.json", {}, True)

    fn("terrain", "reinitialiser", "# Remet l'île à neuf : habitants et coffres.   /function %ILE%:reinitialiser\nfunction #%ILE%:reinitialiser")
    fn("terrain", "terrain/charger", """
# Au chargement : règles de l'île et, la première fois, montage des bâtiments.
scoreboard objectives add %ILE%.var dummy
gamerule minecraft:respawn_radius 0
gamerule minecraft:fire_spread_radius_around_player 0
schedule function %ILE%:terrain/verifier 3s replace""")
    fn("terrain", "terrain/verifier", "execute unless score #installe %ILE%.var matches 1 run function %ILE%:terrain/installer")
    fn("terrain", "terrain/termine", f"""
# Ce tronçon doit rester chargé : le moteur s'en sert pour ses calculs.
forceload add -1 -1 0 0
execute unless score #installe %ILE%.var matches 1 run execute as @a run function %ILE%:depart
scoreboard players set #installe %ILE%.var 1
scoreboard players set #montage %ILE%.var 0
tellraw @a {{text:{s(nom + " est prête.")},color:"green"}}""")
    fn("terrain", "terrain/menu", f"""
tellraw @s ["",{{text:{s(nom + "  ")},color:"gold"}},{bouton("Aller au départ", "green", "depart")}," ",{bouton("Tout remettre à neuf", "light_purple", "reinitialiser")}]
function #%ILE%:menu""")
    tag("terrain", "minecraft", "load", [f"{I}:terrain/charger"])
    tag("terrain", "portalrush", "menu", [f"{I}:terrain/menu"])
    tag("terrain", I, "menu", [])
    tag("terrain", I, "reinitialiser", [])
    ecrire_depart(dossier)

    fn("butin", "butin/menu", f'tellraw @s ["",{{text:"  Coffres  ",color:"gray"}},{bouton("Remplir à nouveau", "light_purple", "butin/reinitialiser")}]')
    tag("butin", I, "menu", [f"{I}:butin/menu"])
    tag("butin", I, "reinitialiser", [f"{I}:butin/reinitialiser"])
    fn("histoire", "histoire/recevoir", "# Donne les livres.   /function %ILE%:histoire/recevoir")
    fn("histoire", "histoire/menu", f'tellraw @s ["",{{text:"  Histoire  ",color:"gray"}},{bouton("Recevoir les livres", "yellow", "histoire/recevoir")}]')
    tag("histoire", I, "menu", [f"{I}:histoire/menu"])

    for d in ("blockbench/monstres", "blockbench/armes", "fiches", "histoire", "images"):
        (dossier / d).mkdir(parents=True, exist_ok=True)
    ecrire(dossier / ".gitattributes", "* text=auto eol=lf\n" + "\n".join(f"*.{e} binary" for e in ("png", "jpg", "nbt", "mca", "dat")))
    ecrire(dossier / "README.md", f"""# {nom}

{devise}

Une île de [Portalrush]({LIEN}Portalrush). En construction.

## Installer

1. Copie le contenu de `monde/` dans un nouveau dossier de `saves/`.
2. Dans son dossier `datapacks/`, copie les datapacks de `datapacks/`, puis les trois du socle ([Portalrush]({LIEN}Portalrush)).
3. Copie `resourcepacks/{I}-textures` dans ton dossier `resourcepacks`, puis active-le dans Options > Packs de ressources.
4. Ouvre le monde.

## Changer quelque chose

| Pour changer | Va dans |
|---|---|
| La place d'un monstre ou d'un coffre, le départ, le chef | `ile.json` |
| La vie, les dégâts, les attaques d'un monstre | `monstres.json` |
| Les chiffres d'une arme | `armes.json` |
| Le pouvoir d'une arme ou d'un monstre | les dossiers `pouvoir/` des datapacks |
| Ce que contient un coffre | `datapacks/{I}-butin/data/{I}/loot_table/coffres/` |
| Un livre | `datapacks/{I}-histoire/data/{I}/loot_table/livres/` |

Les autres fichiers des datapacks `{I}-monstres`, `{I}-armes` et `{I}-habitants` sont fabriqués à partir de ces fiches : les modifier à la main ne sert à rien.""")
    print(f"{dossier} est prêt.")


def ecrire_depart(dossier):
    """Refait la fonction de départ à partir d'ile.json. À relancer quand le départ, le nom ou la devise changent."""
    dossier = Path(dossier)
    f = json.loads((dossier / "ile.json").read_text("utf8"))
    I, D, s = f["id"], f["depart"], lambda t: json.dumps(t, ensure_ascii=False)
    base, y = dossier / f"datapacks/{I}-terrain/data/{I}/function", D["y"] if D["y"] is not None else 100
    ecrire(base / "depart.mcfunction", f"""
# Va au point de départ.   /function {I}:depart
tp @s {D["x"] + .5} {y} {D["z"] + .5} {D["yaw"]} 0
title @s times 10 60 20
title @s subtitle {{text:{s(f["devise"])},color:"gray"}}
title @s title {{text:{s(f["nom"])},color:"gold"}}""")
    p = base / "terrain/installer.mcfunction"
    suite = [l for l in p.read_text("utf8").split("\n") if l.startswith("function ")] if p.exists() else [f"function {I}:terrain/termine"]
    ecrire(p, "\n".join([f"# Monte les bâtiments. À relancer pour réparer l'île : /function {I}:terrain/installer", "# Pendant le montage, aucun habitant n'apparaît.", f"scoreboard players set #montage {I}.var 1",
                         f"setworldspawn {D['x']} {y} {D['z']} {D['yaw']} 0", f"tellraw @a {{text:{s(f['nom'] + ' : préparation...')},color:\"gold\"}}", *suite]))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("dossier")
    p.add_argument("--nom")
    p.add_argument("--devise", default="")
    p.add_argument("--depart", action="store_true", help="refait seulement la fonction de départ d'une île existante")
    a = p.parse_args()
    if a.depart:
        ecrire_depart(a.dossier)
    elif not a.nom:
        p.error("il faut --nom")
    else:
        creer(a.dossier, a.nom, a.devise)
