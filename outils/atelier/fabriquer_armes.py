"""Fabrique les armes d'une île Portalrush à partir de leurs modèles Blockbench et de leur fiche.

    python fabriquer_armes.py ../Portalrush-pierrame

Lit      <île>/ile.json (id, niveau), <île>/armes.json, <île>/blockbench/armes/<arme>.bbmodel  (format « Java Block/Item »)
Écrit    <île>/datapacks/<id>-armes           statistiques, menu, déclenchement des pouvoirs
         <île>/resourcepacks/<id>-textures    modèles et textures
Ne touche jamais aux fichiers écrits à la main : pouvoir/, charger, tick et tout autre dossier.
"""
import json
import math
import sys
from pathlib import Path

import modele as bb
from fabriquer_monstres import ecrire, ecrire_json, lire_affinites


def nombre(v):
    v = round(float(v), 4)
    return int(v) if v.is_integer() else v


def modele_objet(d, chemin):
    """bbmodel « Java Block/Item » -> modèle d'objet du jeu."""
    if "display" not in d or "firstperson_righthand" not in d["display"]:
        raise SystemExit(f"{chemin} : l'onglet Affichage de Blockbench est vide, l'arme serait mal tenue en main")
    w, h, E = d["resolution"]["width"], d["resolution"]["height"], []
    for c in d["elements"]:
        e = {"name": c["name"], "from": [nombre(v) for v in c["from"]], "to": [nombre(v) for v in c["to"]]}
        if min(*e["from"], *e["to"]) < -16 or max(*e["from"], *e["to"]) > 32:
            raise SystemExit(f"{chemin} : le cube « {c['name']} » sort des limites du jeu (-16 à 32)")
        r = c.get("rotation") or [0, 0, 0]
        axes = [i for i in range(3) if abs(r[i]) > .01]
        if len(axes) > 1:
            raise SystemExit(f"{chemin} : le cube « {c['name']} » tourne sur plusieurs axes, un seul est permis")
        if axes:
            e["rotation"] = {"angle": nombre(r[axes[0]]), "axis": "xyz"[axes[0]], "origin": [nombre(v) for v in c["origin"]]}
        if c.get("light_emission"):
            e["light_emission"] = c["light_emission"]
        e["faces"] = {f: {"uv": [nombre(u * 16 / s) for u, s in zip(v["uv"], (w, h, w, h))], "texture": "#0", **({"rotation": v["rotation"]} if v.get("rotation") else {})}
                      for f, v in c["faces"].items() if v.get("texture") is not None}
        E.append(e)
    return w, h, E


def avec_bonus(base, chance, maxi, elements):
    """Butin : l'arme, avec « chance » % de porter en plus 1 à « maxi » points d'un élément tiré au hasard.
    Plus le bonus est fort, plus il est rare : 1 point a « maxi » tickets, le maximum n'en a qu'un."""
    tickets = len(elements) * maxi * (maxi + 1) // 2
    d = math.gcd(tickets * (100 - chance), chance)
    entrees = [{"type": "minecraft:loot_table", "value": base, "weight": tickets * (100 - chance) // d}] if chance < 100 else []
    for i, (e, F) in enumerate(elements.items()):
        for v in range(1, maxi + 1) if chance else []:
            entrees.append({"type": "minecraft:loot_table", "value": base, "weight": (maxi + 1 - v) * chance // d, "modifier": [
                {"type": "minecraft:set_custom_data", "tag": {"affinites_bonus": {e: v}}},
                {"type": "minecraft:set_lore", "mode": "append", "lore": [["", {"text": chr(0xE100 + i), "font": "affinites:icones", "color": "white", "italic": False},
                                                                            {"text": f" +{v} {F['nom']}", "color": F["couleur"], "italic": False}, {"text": "  bonus", "color": "#8f8f9a", "italic": False}]]}]})
    return {"type": "minecraft:chest", "pools": [{"rolls": 1, "entries": entrees}]}


def fabriquer(dossier):
    dossier = Path(dossier)
    SOCLE = lire_affinites(dossier, tout=True)
    ELEMENTS = SOCLE["elements"]
    ile = json.loads((dossier / "ile.json").read_text("utf8"))
    NIVEAU = str(ile.get("niveau", 1))
    if NIVEAU not in SOCLE["niveaux"]:
        raise SystemExit(f"Le niveau {NIVEAU} de ile.json n'est pas dans affinites.json. Niveaux connus : {', '.join(SOCLE['niveaux'])}")
    POINTS, SECOND, RARETES = SOCLE["niveaux"][NIVEAU]["emblematique"], SOCLE["niveaux"][NIVEAU]["secondaire"], SOCLE["raretes"]
    I, ARMES = ile["id"], json.loads((dossier / "armes.json").read_text("utf8"))
    DP, TX = dossier / f"datapacks/{I}-armes", dossier / f"resourcepacks/{I}-textures/assets/{I}"
    FN, OB = DP / f"data/{I}/function/armes", f"{I}.armes."
    for genre in ("loot_table", "item_modifier"):
        for vieux in (DP / f"data/{I}/{genre}/armes").rglob("*.json"):
            vieux.unlink()
    anciennes = []
    for k, A in ARMES.items():
        chemin = dossier / f"blockbench/armes/{k}.bbmodel"
        d = json.loads(chemin.read_text("utf8"))
        w, h, E = modele_objet(d, chemin)
        image = f"{I}:item/armes/{k}"
        ecrire_json(TX / f"models/item/armes/{k}.json", {"credit": ile["nom"], "texture_size": [w, h], "gui_light": "front", "textures": {"0": image, "particle": image}, "elements": E, "display": d["display"]})
        ecrire_json(TX / f"items/armes/{k}.json", {"model": {"type": "minecraft:model", "model": image}})
        (TX / "textures/item/armes").mkdir(parents=True, exist_ok=True)
        bb.charger(chemin).tex.save(TX / f"textures/item/armes/{k}.png")
        # le joueur frappe à 1 de dégâts et 4 coups par seconde à mains nues : on stocke l'écart
        mods = [{"type": "minecraft:attack_damage", "amount": nombre(A["degats"] - 1), "operation": "add_value", "id": "minecraft:base_attack_damage", "slot": "mainhand"},
                {"type": "minecraft:attack_speed", "amount": round(A["coups_par_seconde"] - 4, 4), "operation": "add_value", "id": "minecraft:base_attack_speed", "slot": "mainhand"}]
        if A.get("allonge"):
            mods.append({"type": "minecraft:entity_interaction_range", "amount": A["allonge"], "operation": "add_value", "id": f"{I}:armes/portee", "slot": "mainhand"})
        # l'affinité emblématique : toujours là, d'autant plus forte que l'arme est rare
        rarete, e = A.get("rarete", "rare"), A.get("affinite")
        if rarete not in POINTS or (e and e not in ELEMENTS):
            raise SystemExit(f"{k} : rareté « {rarete} » ou élément « {e} » inconnu. Raretés : {', '.join(POINTS)}. Éléments : {', '.join(ELEMENTS)}")
        affinites = {e: POINTS[rarete]} if e else {}
        lignes = [{"text": f"{RARETES[rarete]['nom']}, niveau {NIVEAU}", "color": RARETES[rarete]["couleur"], "italic": False}]
        if e:
            lignes.append(["", {"text": chr(0xE100 + list(ELEMENTS).index(e)), "font": "affinites:icones", "color": "white", "italic": False}, {"text": f" +{POINTS[rarete]} {ELEMENTS[e]['nom']}", "color": ELEMENTS[e]["couleur"], "italic": False}])
        C = {"minecraft:item_model": f"{I}:armes/{k}", "minecraft:item_name": {"text": A["nom"], "color": A.get("couleur", "white")},
             "minecraft:lore": [{"text": A["description"], "color": "gray", "italic": False}] + lignes,
             "minecraft:custom_data": {"arme": f"{I}:{k}", "affinites": affinites}, "minecraft:rarity": rarete,
             "minecraft:max_stack_size": 1, "minecraft:enchantment_glint_override": False, "minecraft:attribute_modifiers": mods}
        C.update({"minecraft:max_damage": A["usure"]} if A.get("usure") else {"minecraft:unbreakable": {}})
        if A.get("enchantements"):
            C["minecraft:enchantments"] = {f"minecraft:{e}": n for e, n in A["enchantements"].items()}
        # l'arme telle quelle, puis l'arme avec ou sans son bonus tiré au hasard
        ecrire_json(DP / f"data/{I}/loot_table/armes/sans_bonus/{k}.json", {"type": "minecraft:chest", "pools": [{"rolls": 1, "entries": [{"type": "minecraft:item", "name": "minecraft:" + A["objet"], "modifier": {"type": "minecraft:set_components", "components": C}}]}]}, True)
        ecrire_json(DP / f"data/{I}/loot_table/armes/{k}.json", avec_bonus(f"{I}:armes/sans_bonus/{k}", SECOND["chance"], SECOND["max"], ELEMENTS))
        corrige = {c: C[c] for c in ("minecraft:lore", "minecraft:custom_data", "minecraft:rarity")}
        ecrire_json(DP / f"data/{I}/item_modifier/armes/{k}.json", {"type": "minecraft:set_components", "components": corrige}, True)
        anciennes.append(f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{arme:"{I}:{k}"}}] run return run function affinites:bonus/ancienne {{arme:"{I}:armes/{k}",niveau:{NIVEAU}}}')
        if A.get("pouvoir") and not (FN / f"pouvoir/{k}.mcfunction").exists():
            print(f"À écrire : le pouvoir de {A['nom']}, dans datapacks/{I}-armes/data/{I}/function/armes/pouvoir/{k}.mcfunction")

    fn = lambda nom, t: ecrire(FN / f"{nom}.mcfunction", "\n".join(t))
    fn("recevoir", [f"# Donne toutes les armes.   /function {I}:armes/recevoir"] + [f"loot give @s loot {I}:armes/{k}" for k in ARMES])
    if anciennes:
        fn("ancienne", ["# Une arme ramassée avant l'arrivée des affinités : elle reçoit ses points, et sa chance de bonus (appelé par #affinites:ancienne_arme)."] + anciennes)
        ecrire_json(DP / "data/affinites/tags/function/ancienne_arme.json", {"values": [f"{I}:armes/ancienne"]}, True)
    fn("menu", [f'tellraw @s ["",{{text:"  Armes  ",color:"gray"}},{{text:"[Recevoir les armes]",color:"gold",click_event:{{action:"run_command",command:"/function {I}:armes/recevoir"}}}}]'])
    fn("coup_porte", ["# Un joueur a frappé : si l'arme a un pouvoir, il se déclenche (au plus une fois toutes les 9 ticks).", f"advancement revoke @s only {I}:armes/coup_porte", f"execute if score @s {OB}pouvoir > #t {OB}var run return 0",
                      f"scoreboard players operation @s {OB}pouvoir = #t {OB}var", f"scoreboard players add @s {OB}pouvoir 9"]
       + [f'execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{arme:"{I}:{k}"}}] run return run function {I}:armes/pouvoir/{k}' for k, A in ARMES.items() if A.get("pouvoir")])
    ecrire_json(DP / f"data/{I}/advancement/armes/coup_porte.json", {"criteria": {"coup": {"trigger": "minecraft:player_hurt_entity"}}, "rewards": {"function": f"{I}:armes/coup_porte"}}, True)
    # points de départ, à compléter à la main quand une arme a un pouvoir plus riche
    if not (FN / "charger.mcfunction").exists():
        fn("charger", ["# Au chargement du monde ou après /reload.", f"scoreboard objectives add {OB}var dummy", "# instant du prochain pouvoir possible", f"scoreboard objectives add {OB}pouvoir dummy", f"scoreboard players add #t {OB}var 0"])
    if not (FN / "tick.mcfunction").exists():
        fn("tick", [f"scoreboard players add #t {OB}var 1"])
    for espace, nom, f in (("minecraft", "load", "charger"), ("minecraft", "tick", "tick"), (I, "menu", "menu")):
        ecrire_json(DP / f"data/{espace}/tags/function/{nom}.json", {"values": [f"{I}:armes/{f}"]}, True)
    for p, texte, mini in ((DP, f"{ile['nom']} : les armes et leurs pouvoirs", 107), (TX.parent.parent, f"{ile['nom']} : modèles et textures des monstres et des armes", 88)):
        if not (p / "pack.mcmeta").exists():
            ecrire_json(p / "pack.mcmeta", {"pack": {"description": texte, "min_format": mini, "max_format": 9999}}, True)

    print(f"{'arme':22} dégâts par seconde, sans les enchantements")
    for k, A in sorted(ARMES.items(), key=lambda q: q[1]["degats"] * q[1]["coups_par_seconde"]):
        print(f"{A['nom']:22} {A['degats'] * A['coups_par_seconde']:5.1f}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    fabriquer(sys.argv[1])
