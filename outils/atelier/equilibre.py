"""Compare toutes les armes à tous les monstres d'une ou plusieurs îles, en secondes de combat.

    python equilibre.py ../Portalrush-pierrame [../Portalrush-brumelune ...]

Un joueur qui touche à chaque coup, sans potion. Les pouvoirs des armes et des monstres ne sont pas comptés.
Formules de League of Legends (armure, affinités), réglées dans Portalrush/affinites.json.
Deux tableaux : le joueur n'a que l'arme, puis il porte aussi l'armure de l'île qui a donné l'arme.
"""
import json
import sys
from pathlib import Path

PROTECTION = {"sans armure": (0, 0), "armure en cuir": (7, 0), "armure en fer": (15, 0), "armure en diamant": (20, 8), "armure en netherite": (20, 12)}


def facteur(r):
    return 100 / (100 + r) if r >= 0 else 2 - 100 / (100 - r)


def main(dossiers):
    dossiers = [Path(d) for d in dossiers]
    socle = json.loads((dossiers[0].resolve().parent / "Portalrush/affinites.json").read_text("utf8"))
    EL, FO = socle["elements"], socle["formule"]
    iles = []
    for d in dossiers:
        lire = lambda f: json.loads((d / f).read_text("utf8")) if (d / f).exists() else {}
        iles.append((lire("ile.json")["nom"], lire("monstres.json")["monstres"], lire("armes.json"), lire("armures.json"), socle["niveaux"][str(lire("ile.json").get("niveau", 1))]["emblematique"]))
    monstres = [M for _, Ms, _, _, _ in iles for M in Ms.values()]
    brut = lambda A: A["degats"] + ((n + 1) / 2 if (n := A.get("enchantements", {}).get("sharpness", 0)) else 0)

    def coup(A, M, points):
        resiste = lambda e: M.get("affinites", {}).get(e, 0) - M.get("affinites", {}).get(EL[e]["bat"], 0)
        return brut(A) * (facteur(M["armure"]) + sum(n / 100 * FO["puissance"] * facteur(resiste(e)) for e, n in points.items()))

    for titre, avec in (("Secondes pour vaincre chaque monstre, avec l'arme seule", False), ("Même chose, avec l'armure complète de la même île", True)):
        print(f"\n{titre}\n\n{'':24}" + "".join(f"{M['nom'][:11]:>12}" for M in monstres))
        for _, _, As, Rs, P in iles:
            for A in As.values():
                points = {A["affinite"]: P[A.get("rarete", "rare")]} if A.get("affinite") else {}
                if avec:
                    for R in Rs.values():
                        points[R["affinite"]] = points.get(R["affinite"], 0) + sum(P[x] for x in R["raretes"].values())
                print(f"{A['nom']:24}" + "".join(f"{(-(-M['vie'] // coup(A, M, points)) - 1) / A['coups_par_seconde']:12.1f}" for M in monstres))

    print("\nTouches pour tuer un joueur (coup le plus fort), selon son armure ; entre parenthèses, avec 28 points dans l'élément du monstre (une armure de niveau 1)\n")
    print(f"{'':16}{'vie':>5}{'armure':>8}{'coup':>6}  " + "".join(f"{p[:18]:>20}" for p in PROTECTION))
    for M in monstres:
        frappes = [e["frappe"] for a in M.get("attaques", {}).values() for l in a["coups"].values() for e in l if isinstance(e, dict) and "frappe" in e]
        frappes += [e["frappe"] for k in ("morsure", "choc") for e in M.get("saut", {}).get(k, []) if isinstance(e, dict) and "frappe" in e]
        if not frappes:
            continue
        f = max(frappes, key=lambda q: q[2])
        magie = 1 if len(f) > 3 else .5
        ligne = ""
        for a, r in PROTECTION.values():
            t = [int(-(-20 // (f[2] * ((1 - magie) * facteur(a * FO["armure_par_point"] + r * FO["armure_par_robustesse"]) + magie * facteur(p))))) for p in (0, 28)]
            ligne += f"{f'{t[0]} ({t[1]})':>20}"
        print(f"{M['nom']:16}{M['vie']:5}{M['armure']:8}{f[2]:6}  {ligne}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
