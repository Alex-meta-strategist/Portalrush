"""Fabrique le datapack portalrush-ville : la ville en tuiles, le terrain d'avant, les fonctions pour poser et retirer."""
import gzip, hashlib, json, struct, sys, zipfile
from pathlib import Path
import numpy as np
from outils3d import *
import ville

X_, Z_ = (-116, 32), (0, 32)                  # tuiles de 32 : aucune ne coupe le bassin ni les champs


def structure(blocs, version=5141):
    """Un fichier de structure (« place template ») : ({(x, y, z): bloc}) -> (octets, coin)."""
    coin = [min(p[a] for p in blocs) for a in range(3)]; taille = [max(p[a] for p in blocs) - coin[a] + 1 for a in range(3)]
    s = lambda t: struct.pack(">H", len(t.encode())) + t.encode()
    ent = lambda n, v: b"\x03" + s(n) + struct.pack(">i", v)
    liste = lambda n, t, e: b"\x09" + s(n) + bytes([t]) + struct.pack(">i", len(e)) + b"".join(e)
    pal, lignes = {}, []
    for p, b in sorted(blocs.items(), key=lambda x: (x[0][1], x[0])):
        lignes.append(ent("state", pal.setdefault(b, len(pal))) + liste("pos", 3, [struct.pack(">i", p[a] - coin[a]) for a in range(3)]) + b"\0")
    def matiere(b):
        n, _, q = b.partition("[")
        pr = b"".join(b"\x08" + s(k) + s(v) for k, v in (x.split("=") for x in q[:-1].split(",") if x))
        return b"\x08" + s("Name") + s("minecraft:" + n) + (b"\x0a" + s("Properties") + pr + b"\0" if pr else b"") + b"\0"
    corps = b"\x0a\0\0" + ent("DataVersion", version) + liste("size", 3, [struct.pack(">i", t) for t in taille]) + liste("palette", 10, [matiere(b) for b in pal]) + liste("blocks", 10, lignes) + liste("entities", 0, []) + b"\0"
    return gzip.compress(corps, mtime=0), coin


def textes():
    L = ["kill @e[type=minecraft:text_display,tag=ville.texte]"]
    for t, c, (x, y, z), yaw, k in ville.TEXTES:
        L.append(f'summon minecraft:text_display {x} {y} {z} {{Tags:["ville.texte"],text:{{text:"{t}",bold:true,color:"{c}"}},background:-1441722095,shadow:true,line_width:1000,view_range:3.0f,brightness:{{sky:15,block:15}},Rotation:[{yaw}f,0f],transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[{k}f,{k}f,{k}f]}}}}')
    return L


def repeindre(F):
    """Repeint une ville déjà posée sans la reposer : seuls les blocs qui ont encore l'ancienne couleur changent (couleurs.json)."""
    L = json.loads((Path(__file__).parent / "couleurs.json").read_text()); marque = hashlib.sha1(json.dumps(L).encode()).hexdigest()[:10]
    x0, z0, x1, z1 = min(l[0] for l in L), min(l[2] for l in L), max(l[3] for l in L), max(l[5] for l in L)
    coins = [(x, z) for x in [*range(x0, x1, 16), x1] for z in [*range(z0, z1, 16), z1]]
    F["charger"].insert(1, f'execute unless data storage ville:etat {{couleurs:"{marque}"}} run schedule function ville:couleurs 20s replace')
    F["couleurs"] = ["# Repeint les ballons et le trait de la montgolfière.", f"execute in minecraft:overworld run forceload add {x0} {z0} {x1} {z1}"] + [
        f"execute in minecraft:overworld unless loaded {x} 300 {z} run return run schedule function ville:couleurs 10t replace" for x, z in coins] + [
        f"execute in minecraft:overworld run fill {a} {b} {c} {d} {e} {f} minecraft:{neuf} replace minecraft:{vieux}" for a, b, c, d, e, f, vieux, neuf in L] + ["schedule function ville:couleurs/fin 3s replace"]
    nom = next(l for l in textes() if "MONTGOLFI" in l); x, y, z = nom.split()[2:5]
    F["couleurs/fin"] = [f"execute in minecraft:overworld positioned {x} {y} {z} run tag @e[type=minecraft:text_display,tag=ville.texte,distance=..2] add ville.vieux",
        f"execute in minecraft:overworld if entity @e[type=minecraft:text_display,tag=ville.vieux] run {nom}", "kill @e[type=minecraft:text_display,tag=ville.vieux]",
        f'data modify storage ville:etat couleurs set value "{marque}"', f"execute in minecraft:overworld run forceload remove {x0} {z0} {x1} {z1}", 'tellraw @a {text:"Les ballons ont leurs nouvelles couleurs.",color:"green"}']


def fabriquer(m, cible, garder=None):
    change = {p: b for p, b in m.W.items() if b != m.avant(*p)}
    t = Path(__file__).parent / "touche.json"                         # tout ce qu'une version de la ville a déjà changé : la suivante le remet en place
    for p in map(tuple, json.loads(t.read_text()) if t.exists() else []): change.setdefault(p, m.avant(*p))
    t.write_text(json.dumps(sorted(change), separators=(",", ":")))
    tuiles = {}
    for p, b in change.items(): tuiles.setdefault(((p[2] - Z_[0]) // 32, (p[0] - X_[0]) // 32), {})[p] = b
    f, ordre = {}, sorted(tuiles)
    for k in ordre:
        n = f"{k[1]}_{k[0]}"; f[f"data/ville/structure/ville/{n}.nbt"], _ = structure(tuiles[k]); f[f"data/ville/structure/origine/{n}.nbt"], _ = structure({p: m.avant(*p) for p in tuiles[k]})
    version = hashlib.sha1(b"".join(f[n] for n in sorted(f)) + "\n".join(textes()).encode()).hexdigest()[:10]
    version = garder or version                                        # « garder » : la ville déjà posée sous ce numéro ne sera pas reposée
    F = {}
    F["charger"] = ["# Au chargement du monde : si cette version de la ville n'est pas encore posée, on la pose.",
        f'execute if data storage ville:etat {{version:"{version}"}} run return 0', "execute if data storage ville:etat {version:\"retiree\"} run return 0", "schedule function ville:installer 5s replace"]
    for quoi, dossier in (("installer", "ville"), ("retirer", "origine")):
        F[quoi] = [f"# {'Pose la ville' if quoi == 'installer' else 'Enlève la ville et remet le terrain comme avant'}, une tuile après l'autre."] + ([
            'tellraw @a {text:"La ville de départ se construit...",color:"yellow"}'] if quoi == "installer" else ["kill @e[type=minecraft:text_display,tag=ville.texte]"]) + [f"function ville:{quoi}/1"]
        for i, k in enumerate(ordre, 1):
            t = tuiles[k]; x0, x1, z0, z1 = min(p[0] for p in t), max(p[0] for p in t), min(p[2] for p in t), max(p[2] for p in t); c = [min(p[a] for p in t) for a in range(3)]; moi = f"ville:{quoi}/{i}"
            coins = {(x, z) for x in list(range(x0, x1, 16)) + [x1] for z in list(range(z0, z1, 16)) + [z1]}
            F[f"{quoi}/{i}"] = [f"execute in minecraft:overworld run forceload add {x0} {z0} {x1} {z1}"] + [f"execute in minecraft:overworld unless loaded {x} 300 {z} run return run schedule function {moi} 10t replace" for x, z in sorted(coins)] + [
                f"execute in minecraft:overworld run place template ville:{dossier}/{k[1]}_{k[0]} {c[0]} {c[1]} {c[2]}"] + ([f"execute in minecraft:overworld run place template ville:{dossier}/{k[1]}_{k[0]} {c[0]} {c[1]} {c[2]}"] if quoi == "retirer" else []) + [
                f"execute in minecraft:overworld run forceload remove {x0} {z0} {x1} {z1}", f"schedule function ville:{quoi}/{i + 1 if i < len(ordre) else 'fin'} 3t replace"]
    x, z = ville.CENTRE
    a = f"execute in minecraft:overworld unless block {min(p[0] for p in tuiles[ordre[0]])} 340 {min(p[2] for p in tuiles[ordre[0]])} minecraft:air run return run function ville:plafond"
    F["installer/1"].insert(next(i for i, l in enumerate(F["installer/1"]) if "place template" in l), a)
    F["plafond"] = ["# Sans le datapack de hauteur, les tours seraient coupées à 319 : on attend le prochain démarrage.", """tellraw @a {text:"La ville attend un redémarrage du serveur : le plafond du monde n'est pas encore relevé.",color:"gold"}"""]
    F["plafond"].insert(1, next(l for l in F["installer/1"] if "forceload remove" in l))
    F["installer/fin"] = [f"execute in minecraft:overworld run forceload add -40 60 120 260", *[f"execute in minecraft:overworld unless loaded {a} 300 {b} run return run schedule function ville:installer/fin 10t replace" for a in range(-40, 121, 32) for b in range(60, 261, 40)],
        "execute in minecraft:overworld run function ville:textes",
        "# Le point de départ des joueurs passe au milieu de la place.", f"execute in minecraft:overworld run setworldspawn {x} 300 {z} 180 0", "gamerule minecraft:respawn_radius 3",
        "# Quelqu'un qui se trouve dans un mur est ramené sur la place.",
        f"execute in minecraft:overworld as @a[x=-60,y=285,z=60,dx=190,dy=80,dz=210,gamemode=!spectator] at @s unless block ~ ~1 ~ minecraft:air run tp @s {x}.5 300 {z}.5 180 0",
        f'data modify storage ville:etat version set value "{version}"', "execute in minecraft:overworld run forceload remove -40 60 120 260", 'tellraw @a {text:"La ville de départ est prête.",color:"green"}']
    F["textes"] = ["# Les grands noms au-dessus des portes."] + textes()
    F["retirer/fin"] = ["execute in minecraft:overworld run setworldspawn 16 302 127 0 0", "gamerule minecraft:respawn_radius 10", 'data modify storage ville:etat version set value "retiree"', 'tellraw @a {text:"La ville a été retirée, le terrain est comme avant.",color:"yellow"}']
    repeindre(F)
    for n, L in F.items(): f[f"data/ville/function/{n}.mcfunction"] = ("\n".join(L) + "\n").encode()
    f["data/minecraft/tags/function/load.json"] = json.dumps({"values": ["ville:charger"]}).encode()
    f["pack.mcmeta"] = json.dumps({"pack": {"description": "PortalRush : la ville de départ", "min_format": 107, "max_format": 9999}}, ensure_ascii=False).encode()
    with zipfile.ZipFile(cible, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for n in sorted(f): zf.writestr(zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)), f[n], zipfile.ZIP_DEFLATED)
    return change, len(ordre), version


if __name__ == "__main__":
    d = np.load(Path(__file__).parent / "terrain_avant.npz"); m, sol = ville.batir(d["V"], [str(n) for n in d["noms"]])
    change, n, v = fabriquer(m, sys.argv[1] if len(sys.argv) > 1 else "portalrush-ville.zip", sys.argv[2] if len(sys.argv) > 2 else None)
    print(len(change), "blocs,", n, "tuiles, version", v)
