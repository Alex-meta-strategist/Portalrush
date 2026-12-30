"""Donne aux armures des îles un bonus d'affinité tiré au hasard, comme celui des armes.

    python bonus_armures.py <donjon/telechargements> [dossier de sortie]

Part des zips en place (socle.zip et <île>.zip) et n'y change que les affinités : le reste est recopié tel quel.
On peut le relancer : un zip déjà à jour n'est pas réécrit. À relancer après avoir ajouté une île ou refait un zip.

Règle : 80 % de chances d'avoir 1 à 4 points d'un élément au hasard ; 1 point a 4 tickets sur 10, 4 points un seul.
"""
import json, re, sys, zipfile
from pathlib import Path

CHANCE, MAX = 80, 4
ELEMENTS = {"nether": ("Nether", "#ff7a33"), "end": ("End", "#c58bff"), "sift": ("Sift", "#ff8fa8"), "sculk": ("Sculk", "#2fd6dc")}
PLACES = {"head": "armor.head", "chest": "armor.chest", "legs": "armor.legs", "feet": "armor.feet"}
AFF = "datapacks/portalrush-affinites/data/affinites/function/"
JSON = lambda d: json.dumps(d, ensure_ascii=False, separators=(",", ":")).encode()


def table(base, icones):
    """L'armure avec ou sans bonus : même forme que les tables des armes."""
    poids = MAX * (MAX + 1) // 2 * len(ELEMENTS)
    e = [{"type": "minecraft:loot_table", "value": base, "weight": round(poids * (100 - CHANCE) / CHANCE),
          "modifier": [{"type": "minecraft:set_custom_data", "tag": {"affinites_tire": True}}]}]
    for el, (nom, couleur) in ELEMENTS.items():
        for n in range(1, MAX + 1):
            e.append({"type": "minecraft:loot_table", "value": base, "weight": MAX + 1 - n, "modifier": [
                {"type": "minecraft:set_custom_data", "tag": {"affinites_tire": True, "affinites_bonus": {el: n}}},
                {"type": "minecraft:set_lore", "mode": "append", "lore": [["", {"text": icones[el], "font": "affinites:icones", "color": "white", "italic": False},
                    {"text": f" +{n} {nom}", "color": couleur, "italic": False}, {"text": "  bonus", "color": "#8f8f9a", "italic": False}]]}]})
    return JSON({"type": "minecraft:chest", "pools": [{"rolls": 1, "entries": e}]})


def ile(z, racine, icones):
    r = {}
    for n in z.namelist():
        m = re.fullmatch(re.escape(racine) + r"(datapacks/([\w-]+)-armures/data/\2/loot_table/armures/)(\w+_(?:tete|torse|jambieres|pieds))\.json", n)
        if not m: continue
        d = z.read(n)
        if b"affinites_tire" not in d: r[f"{racine}{m[1]}sans_bonus/{m[3]}.json"] = d
        elif f"{racine}{m[1]}sans_bonus/{m[3]}.json" not in z.namelist(): raise SystemExit(f"{n} : l'armure sans bonus manque")
        r[n] = table(f"{m[2]}:armures/sans_bonus/{m[3]}", icones)
    return r


def socle(z, racine, icones):
    r, a = {}, racine + AFF
    # tirage pour une pièce portée qui n'a jamais été tirée : les armures trouvées avant ce changement
    total = MAX * (MAX + 1) // 2
    l = [f"# {CHANCE} % de chances d'ajouter 1 à {MAX} points d'un élément au hasard à une armure portée. 1 point a {MAX} tickets sur {total}, {MAX} points un seul.   Argument : ou",
         '$item modify entity @s $(ou) {type:"minecraft:set_custom_data",tag:{affinites_tire:1b}}',
         "execute store result score #v affinites.var run random value 1..100",
         f"execute if score #v affinites.var matches {CHANCE + 1}.. run return 0",
         f"execute store result score #v affinites.var run random value 1..{total}"]
    b = 0
    for n in range(1, MAX + 1):
        l.append(f"execute if score #v affinites.var matches {b + 1}..{b + MAX + 1 - n} run data modify storage affinites:tmp b.n set value {n}")
        b += MAX + 1 - n
    l += ['$data modify storage affinites:tmp b.ou set value "$(ou)"', "execute store result score #v affinites.var run random value 0..3"]
    l += [f"execute if score #v affinites.var matches {k} run return run function affinites:bonus/armure/{e} with storage affinites:tmp b" for k, e in enumerate(ELEMENTS)]
    r[a + "bonus/armure.mcfunction"] = "\n".join(l) + "\n"
    for e, (nom, couleur) in ELEMENTS.items():
        r[a + f"bonus/armure/{e}.mcfunction"] = (
            "# Arguments : ou (la place de la pièce), n (les points)\n"
            f'$item modify entity @s $(ou) {{type:"minecraft:set_custom_data",tag:{{affinites_bonus:{{{e}:$(n)}}}}}}\n'
            f'$item modify entity @s $(ou) {{type:"minecraft:set_lore",mode:"append",lore:[["",{{text:"{icones[e]}",font:"affinites:icones",color:"white",italic:false}},{{text:" +$(n) {nom}",color:"{couleur}",italic:false}},{{text:"  bonus",color:"#8f8f9a",italic:false}}]]}}\n')
    n = a + "porter/relire.mcfunction"
    t = z.read(n).decode()
    if "bonus/armure" not in t:
        repere = "function affinites:porter/compter\n"
        if t.count(repere) != 1: raise SystemExit("porter/relire a changé : à régler à la main")
        t = t.replace(repere, "# une armure des îles trouvée avant le bonus des armures est tirée ici, une seule fois\n" + "".join(
            f'execute if items entity @s {p} *[minecraft:custom_data~{{affinites:{{}}}},!minecraft:custom_data~{{affinites_tire:1b}}] run function affinites:bonus/armure {{ou:"{p}"}}\n' for p in PLACES.values()) + repere)
    r[n] = t
    return {k: v.encode() if isinstance(v, str) else v for k, v in r.items()}


def principal(entree, sortie):
    zips = sorted(entree.glob("*.zip"))
    with zipfile.ZipFile(entree / "socle.zip") as z:
        rac = z.namelist()[0].split("/")[0] + "/"
        icones = {e: re.search(r'text:"([^"]+)",font', z.read(f"{rac}{AFF}bonus/{e}.mcfunction").decode())[1] for e in ELEMENTS}
    sortie.mkdir(parents=True, exist_ok=True)
    for f in zips:
        with zipfile.ZipFile(f) as z:
            rac = z.namelist()[0].split("/")[0] + "/"
            neufs = (socle if f.stem == "socle" else ile)(z, rac, icones)
            if f.stem != "socle" and not neufs: print(f"{f.name} : aucune armure"); continue
            if all(n in z.namelist() and z.read(n) == b for n, b in neufs.items()): print(f"{f.name} : déjà à jour"); continue
            tmp = sortie / (f.name + ".neuf")
            with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as s:
                for i in z.infolist():
                    if i.filename not in neufs: s.writestr(i, z.read(i))
                for n, b in neufs.items(): s.writestr(zipfile.ZipInfo(n, (2026, 12, 29, 0, 0, 0)), b, zipfile.ZIP_DEFLATED)
        tmp.replace(sortie / f.name)
        print(f"{f.name} : {len(neufs)} fichiers écrits")


if __name__ == "__main__":
    if len(sys.argv) < 2: raise SystemExit(__doc__)
    e = Path(sys.argv[1]); principal(e, Path(sys.argv[2]) if len(sys.argv) > 2 else e)
