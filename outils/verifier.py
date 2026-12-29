#!/usr/bin/env python3
"""Cherche les noms cassés dans des datapacks et des packs de textures.

    python outils/verifier.py . ../Portalrush-pierrame

Donne tous les dossiers qui vont ensemble : le socle et l'île. Le script vérifie que chaque
fonction, coffre, modèle, texture, structure ou score utilisé existe quelque part, et que
deux datapacks n'écrivent pas le même fichier. Il s'arrête avec une erreur s'il trouve un problème.
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HORS = {".git", "serveur", "ile-principale"}          # ce qui ne vit que sur le serveur, avec toutes les îles à la fois
NOM = r"[a-z0-9_.-]+:[a-z0-9_./-]+"


def lire(dossiers):
    """Recense tout ce qui existe."""
    existe, etiquettes, textes, problemes = defaultdict(set), defaultdict(list), {}, []
    for paquet in sorted(p.parent for d in dossiers for p in Path(d).rglob("pack.mcmeta") if not HORS & set(p.relative_to(d).parts)):
        for f in sorted(q for q in paquet.rglob("*") if q.is_file()):
            parties = f.relative_to(paquet).parts
            if parties[0] not in ("data", "assets") or len(parties) < 4:
                continue
            espace, genre, reste = parties[1], parties[2], "/".join(parties[3:])
            nom = f'{espace}:{reste.rsplit(".", 1)[0]}'
            if genre == "tags":
                sorte, _, court = reste.rsplit(".", 1)[0].partition("/")
                etiquettes[f"{sorte} {espace}:{court}"] += json.loads(f.read_text("utf8"))["values"]
            elif nom in existe[genre] and genre != "lang":
                problemes.append(f"en double : {genre} {nom}")
            existe[genre].add(nom)
            if f.suffix in (".mcfunction", ".json"):
                textes[f] = f.read_text("utf8")
                if f.suffix == ".json":
                    json.loads(textes[f])
    return existe, etiquettes, textes, problemes


def verifier(dossiers):
    existe, etiquettes, textes, problemes = lire(dossiers)
    scores = set(re.findall(r"objectives add (\S+)", "\n".join(textes.values())))
    manque = Counter()

    def attendre(genre, nom, f):
        if not nom.startswith("minecraft:") and nom not in existe[genre]:
            manque[f"{genre} introuvable : {nom}  (dans {f.name})"] += 1

    for f, texte in textes.items():
        if f.suffix == ".mcfunction":
            for ligne in texte.splitlines():
                if ligne.startswith("#"):
                    continue
                for nom in re.findall(rf"function ({NOM})(?=[\s\"}}]|$)", ligne):
                    attendre("function", nom, f)
                for nom in re.findall(rf"function #({NOM})", ligne):
                    if f"function {nom}" not in etiquettes:
                        manque[f"étiquette introuvable : #{nom}  (dans {f.name})"] += 1
                for nom in re.findall(rf"type=!?#({NOM})", ligne):
                    if not nom.startswith("minecraft:") and f"entity_type {nom}" not in etiquettes:
                        manque[f"étiquette introuvable : #{nom}  (dans {f.name})"] += 1
                for genre, motif in (("predicate", "predicate"), ("structure", "place template"), ("loot_table", r"loot give \S+ loot")):
                    for nom in re.findall(rf"{motif} ({NOM})", ligne):
                        attendre(genre, nom, f)
                for nom in re.findall(rf'(?:LootTable):"({NOM})"', ligne):
                    attendre("loot_table", nom, f)
                utilises = re.findall(r"(?:score|players (?:set|add|remove|get|operation)) (?:@\w(?:\[[^\]]*\])?|#\S+) ([a-z_]+\.[\w.]+)", ligne)
                for bloc in re.findall(r"scores=\{([^}]*)\}", ligne):
                    utilises += [s.split("=")[0] for s in bloc.split(",")]
                # une transition lit les scores d'une ancienne version : ils n'existent plus ailleurs
                for s in [] if "transition" in f.parts else utilises:
                    if s not in scores:
                        manque[f"score jamais créé : {s}  (dans {f.name})"] += 1
        elif "loot_table" in f.parts:
            for nom in re.findall(rf'"value": ?"({NOM})"', texte):
                attendre("loot_table", nom, f)
        elif "items" in f.parts:
            m = json.loads(texte)["model"].get("model")          # un objet peut avoir un modèle composé
            if m: attendre("models", m, f)
        elif "models" in f.parts:
            for nom in json.loads(texte).get("textures", {}).values():
                attendre("textures", nom, f)
        for nom in re.findall(rf'item_model"?: ?"({NOM})"', texte):
            attendre("items", nom, f)
    for etiquette, valeurs in etiquettes.items():
        if etiquette.startswith("function "):
            for nom in valeurs:
                if nom not in existe["function"]:
                    manque[f"fonction introuvable : {nom}  (dans #{etiquette[9:]})"] += 1
    return existe, problemes + sorted(manque)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    existe, problemes = verifier(sys.argv[1:])
    print(", ".join(f"{len(existe[g])} {n}" for g, n in (("function", "fonctions"), ("loot_table", "butins"), ("items", "modèles d'objets"))))
    print("\n".join(problemes) or "Tout est en ordre.")
    sys.exit(bool(problemes))
