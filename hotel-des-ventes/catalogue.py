#!/usr/bin/env python3
"""Fabrique donnees/objets.json : pour chaque objet du jeu, son nom français, sa catégorie et l'image qui le montre.

    python catalogue.py <dossier assets de minecraft> <item_components.json> <dossier tags/item>

A relancer seulement quand Minecraft ajoute des objets.
"""
import json, re, sys
from pathlib import Path
from PIL import Image

A = Path(sys.argv[1]); COMP = json.load(open(sys.argv[2])); TAGS = Path(sys.argv[3])
FR = json.load(open(A / "lang/fr_fr.json"))
CATS = ["Tout", "Armes", "Armures", "Outils", "Consommables", "Ressources", "Blocs"]


def tag(n, vus=()):
    f = TAGS / f"{n}.json"
    if not f.exists() or n in vus: return set()
    r = set()
    for v in json.load(open(f))["values"]:
        v = v if isinstance(v, str) else v["id"]
        r |= tag(v[1:].split(":")[-1], (*vus, n)) if v[0] == "#" else {v.split(":")[-1]}
    return r


def modele(n):
    n = n.split(":")[-1]; f = A / "models" / f"{n}.json"
    return json.load(open(f)) if f.exists() else {}


def textures(n, vu=0):
    """Toutes les textures d'un modèle, parents compris."""
    m = modele(n); t = {}
    if m.get("parent") and vu < 12: t = textures(m["parent"], vu + 1)
    return {**t, **m.get("textures", {})}


def suivre(t, v):
    for _ in range(10):
        if isinstance(v, dict): v = v.get("sprite", "")
        if v.startswith("#"): v = t.get(v[1:], "")
        else: return v.split(":")[-1]
    return ""


ORDRE = ["layer0", "front", "cross", "plant", "crop", "side", "north", "south", "all", "texture", "wall", "pane", "fan", "rail", "torch", "lantern", "candle", "top", "end", "particle"]


def premier_modele(x):
    if isinstance(x, dict):
        if x.get("type", "").endswith(":model") or x.get("type") == "model": return x["model"]
        if "base" in x and isinstance(x["base"], str): return x["base"]
        for k in ("fallback", "on_false", "model", "entries", "cases", "models"):
            if k in x:
                r = premier_modele(x[k])
                if r: return r
        for v in x.values():
            r = premier_modele(v)
            if r: return r
    if isinstance(x, list):
        for v in x:
            r = premier_modele(v)
            if r: return r
    return None


def image(i):
    m = premier_modele(json.load(open(A / "items" / f"{i}.json"))["model"])
    t = textures(m) if m else {}
    candidats = [suivre(t, t[k]) for k in ORDRE if k in t] + [suivre(t, v) for v in t.values()] + [f"item/{i}", f"block/{i}"]
    for c in candidats:
        f = A / "textures" / f"{c}.png"
        if c and f.exists():
            l, h = Image.open(f).size
            if l == 16 and h % 16 == 0: return c, h // 16
    return None, 0


def categorie(i):
    c = COMP[i]; d = lambda k: f"minecraft:{k}" in c
    if i in ARMES: return 1
    if i in ARMURES: return 2
    if i in OUTILS: return 3
    if d("food") or i in CONSO or "potion" in i: return 4
    nom = c["minecraft:item_name"].get("translate", "")
    if i in RES: return 5
    return 6 if nom.startswith("block.") else 5


ARMES = tag("swords") | tag("spears") | tag("arrows") | {"bow", "crossbow", "trident", "mace", "snowball", "wind_charge", "fire_charge", "firework_rocket"} | {i for i in COMP if i.endswith(("_sword", "_spear", "_axe"))}
ARMURES = {i for i in COMP if "minecraft:equippable" in COMP[i] and not i.endswith(("carpet", "_head", "_skull", "pumpkin", "banner", "saddle", "harness"))} | {"shield", "elytra", "saddle"} | {i for i in COMP if i.endswith(("_armor", "_harness", "_helmet", "_chestplate", "_leggings", "_boots"))}
OUTILS = tag("pickaxes") | tag("shovels") | tag("hoes") | {i for i in COMP if i.endswith(("_pickaxe", "_shovel", "_hoe", "bucket", "_boat", "_raft", "minecart", "bundle", "_map"))} | {"shears", "fishing_rod", "flint_and_steel", "brush", "spyglass", "compass", "recovery_compass", "clock", "lead", "name_tag", "map", "carrot_on_a_stick", "warped_fungus_on_a_stick", "goat_horn", "writable_book", "written_book"}
OUTILS -= {"milk_bucket"}
CONSO = {"milk_bucket", "enchanted_book", "experience_bottle", "ender_pearl", "ender_eye", "totem_of_undying", "tipped_arrow", "glass_bottle", "ominous_bottle", "cake", "dragon_breath"}
RES = {i for i in COMP if i.endswith(("_ingot", "_nugget", "_dye", "_seeds", "_ore", "_smithing_template", "_pottery_sherd", "_banner_pattern"))} | {"ancient_debris", "redstone", "wheat", "nether_wart", "cocoa_beans", "string", "slime_ball"}

R, sans = {}, []
for i in sorted(COMP):
    if i == "air": continue
    cle = COMP[i]["minecraft:item_name"]
    img, n = image(i)
    if not img: sans.append(i)
    R[i] = {"n": FR.get(cle.get("translate", ""), i), "c": categorie(i), "img": img, "etages": n}
POT = {}
for k, v in FR.items():
    m = re.fullmatch(r"item\.minecraft\.(potion|splash_potion|lingering_potion|tipped_arrow)\.effect\.(\w+)", k)
    if m: POT[f"minecraft:{m[1]}minecraft:{m[2]}"] = v
json.dump({"categories": CATS, "objets": R, "potions": POT}, open("donnees/objets.json", "w"), ensure_ascii=False, indent=0)
from collections import Counter
print(len(R), "objets,", len(POT), "potions ; par catégorie :", {CATS[k]: v for k, v in sorted(Counter(x["c"] for x in R.values()).items())})
print("sans image :", sans)
print("images différentes :", len({x["img"] for x in R.values()}))
for c in range(1, 7): print(CATS[c], [x["n"] for x in list(R.values()) if x["c"] == c][::max(1, sum(x["c"] == c for x in R.values()) // 14)][:16])
