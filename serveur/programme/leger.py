"""Allège les commandes pour Horizon.

Après chaque commande « scoreboard », Horizon refait la liste de tous les noms qui ont un score : plus il y a de
joueurs, de monstres et de copies, plus elle coûte cher. « execute store ... score » écrit la même chose sans refaire
cette liste. On remplace donc, partout où le résultat est le même :

* un nombre fixe :            scoreboard players set X obj 5      ->  execute store result score X obj run function donjons:n/5
* « maintenant + n ticks » :  ... X obj = #t, puis add X obj 12   ->  la case 12 de la liste donjons:h f, tenue à jour à chaque tick
"""
import re

CASES = 20          # donjons:h f contient l'heure, l'heure + 1, ... jusqu'à l'heure + 20
VRAI = "if score #t moteur.var matches 0.."
SCORE = re.compile(r"^(\$?)(.*?)scoreboard players (set|add|operation) (\S+) (\S+) (?:= (#t moteur\.var)|\+= (#\d+) \S+|(-?\d+))$")


def lire(l):
    """(trou, début, action, qui, quoi, valeur) ; valeur : "t" pour l'heure, sinon un entier."""
    m = SCORE.match(l)
    if not m or m.group(4) == "*" or "$(" in m.group(8) if m and m.group(8) else not m: return None
    trou, debut, action, qui, quoi, t, plus, n = m.groups()
    if debut and not debut.endswith("run "): return None
    if t and action == "operation": return trou, debut, "=", qui, quoi, "t"
    if plus and action == "operation": return trou, debut, "+", qui, quoi, int(plus[1:])
    if n is not None and action in ("set", "add"): return trou, debut, "=" if action == "set" else "+", qui, quoi, int(n)
    return None


def ecrire(trou, debut, qui, quoi, source, mode="result"):
    corps = f"store {mode} score {qui} {quoi} {source}"
    if not debut: return f"{trou}execute {corps}"
    if debut.startswith("execute ") and not debut.endswith("return run "): return trou + debut[:-4] + corps
    return f"{trou}{debut}execute {corps}"


def case(n): return f"run data get storage donjons:h f[{n}]"


def alleger(fonctions):
    nombres, r = set(), {}
    for nom, ls in fonctions.items():
        if nom.startswith("donjons:horloge") or nom in ("donjons:charger", "donjons:charger_iles", "moteur:horloge"): r[nom] = ls; continue
        # Une pose commence toujours à l'heure exacte : « suite + n » veut dire « maintenant + n ».
        pose = "/poses/" in nom or nom.endswith("gardes/sommeil/respirer")
        sortie, i = [], 0
        while i < len(ls):
            a = lire(ls[i]); i += 1
            if not a: sortie.append(ls[i - 1]); continue
            trou, debut, action, qui, quoi, v = a
            if action == "=" and v == "t":
                b = lire(ls[i]) if i < len(ls) else None
                if b and b[1:5] == (debut, "+", qui, quoi) and 0 <= b[5] <= CASES: v = b[5]; i += 1
                else: v = 0
                sortie.append(ecrire(trou, debut, qui, quoi, case(v)))
            elif action == "=" and v in (0, 1):
                sortie.append(ecrire(trou, debut, qui, quoi, VRAI if v else VRAI.replace("if", "unless", 1), "success"))
            elif action == "=":
                nombres.add(v); sortie.append(ecrire(trou, debut, qui, quoi, f"run function donjons:n/{v}"))
            elif pose and qui == "@s" and quoi == "moteur.suite":
                if v <= CASES: sortie.append(ecrire(trou, debut, qui, quoi, case(v)))
                else: nombres.add(2000000000); sortie.append(ecrire(trou, debut, qui, quoi, "run function donjons:n/2000000000"))
            else: sortie.append(ls[i - 1])
        r[nom] = sortie
    for v in nombres: r[f"donjons:n/{v}"] = [f"return {v}"]
    return r
