#!/usr/bin/env python3
"""La Maison des affinités et les quatre mannequins.  python fabriquer.py  ->  sortie/portalrush-academie.zip

Il ne faut que Python. donnees/terrain.json garde les blocs d'avant, pour « retirer ».
"""
import hashlib, json, math, zipfile
from pathlib import Path
ICI = Path(__file__).resolve().parent
D = json.loads((ICI / "donnees/terrain.json").read_text(encoding="utf-8")); avant = {tuple(map(int, k.split())): v for k, v in D["blocs"].items()}
POINTS = 25                                      # les points d'élément de chaque mannequin
EL = {                                           # chacun bat le suivant, et le dernier bat le premier
    "nether": dict(nom="Nether", c="#ff7a33", i="\ue100", arm="pierrame:braise", iles="Pierrâme, Malenuit", toit="waxed_cut_copper", sol="waxed_cut_copper", mur="red_nether_bricks", clair="shroomlight", verre="orange_stained_glass"),
    "end": dict(nom="End", c="#c58bff", i="\ue101", arm="golems:graveurs", iles="Vallée des Golems", toit="purpur", sol="purpur_block", mur="end_stone_bricks", clair="pearlescent_froglight", verre="purple_stained_glass"),
    "sift": dict(nom="Sift", c="#ff8fa8", i="\ue102", arm="rosepine:eglantine", iles="Rosépine", toit="cherry", sol="cherry_planks", mur="stripped_cherry_log", clair="pearlescent_froglight", verre="pink_stained_glass"),
    "sculk": dict(nom="Sculk", c="#2fd6dc", i="\ue103", arm="gloutonnoir:engloutie", iles="Gloutonnoir", toit="prismarine_brick", sol="prismarine_bricks", mur="dark_prismarine", clair="sea_lantern", verre="cyan_stained_glass")}
ORDRE = list(EL); bat = lambda e: ORDRE[(ORDRE.index(e) + 1) % 4]; craint = lambda e: ORDRE[ORDRE.index(e) - 1]
BLANC = "mushroom_stem[down=true,east=true,north=true,south=true,up=true,west=true]"
B, E = {}, []                                    # les blocs, les affichages
def bloc(x, y, z, b): B[x, y, z] = b
n3 = lambda v: f"{v:.3f}".rstrip("0").rstrip(".")
for x, y, z in D["arbres"]: bloc(x, y, z, "air")

# ---------------------------------------------------------------- la maison
CX, CZ, S = 48, 122, 301
quart = lambda x, z: ("nether" if z < CZ else "sculk") if x < CX else ("end" if z < CZ else "sift")
def escalier(n, f, forme="straight", haut="bottom"): return f"{n}_stairs[facing={f},half={haut},shape={forme}]"
for x in range(CX - 5, CX + 6):
    for z in range(CZ - 5, CZ + 6):
        for y in range(302, 314): bloc(x, y, z, "air")
        for y in range(298, 301):
            if avant[x, y, z].split("[")[0] in ("air", "short_grass", "fern", "oxeye_daisy", "dandelion", "poppy"): bloc(x, y, z, "stone_bricks")
        q = quart(x, z); axe = x == CX or z == CZ; mur = max(abs(x - CX), abs(z - CZ)) == 5
        bloc(x, S, z, "stone_bricks" if mur else "smooth_quartz" if axe else EL[q]["sol"])
        if not mur: continue
        a, b = (x - CX, z - CZ) if abs(x - CX) == 5 else (z - CZ, x - CX)     # a : le mur, b : la place le long du mur
        coin = abs(b) == 5; poteau = coin or abs(b) == 2
        for y in range(302, 307):
            bloc(x, y, z, "dark_oak_log[axis=y]" if poteau else "stone_bricks" if y == 302 else
                 ("glass_pane[north=true,south=true]" if abs(x - CX) == 5 else "glass_pane[east=true,west=true]") if y == 306 else BLANC)
        bloc(x, 307, z, "dark_oak_log[axis=y]" if coin else "dark_oak_log[axis=z]" if abs(x - CX) == 5 else "dark_oak_log[axis=x]")
for z in range(CZ - 1, CZ + 2):                                              # la porte, large de trois, côté avenue
    for y in range(302, 305): bloc(CX - 5, y, z, "air")
    bloc(CX - 5, 305, z, "stripped_dark_oak_log[axis=z]"); bloc(CX - 5, S, z, "smooth_stone")
for z in (CZ - 4, CZ - 3, CZ + 3, CZ + 4):                                   # deux fenêtres de façade
    for y in (303, 304): bloc(CX - 5, y, z, "glass_pane[north=true,south=true]")
# le toit : quatre quarts, une couleur par élément, comme le sol
for r in range(6, 0, -1):
    y = 307 + 6 - r
    for i in range(-r, r + 1):
        for x, z, f, k in ((CX - r, CZ + i, "east", i), (CX + r, CZ + i, "west", i), (CX + i, CZ - r, "south", i), (CX + i, CZ + r, "north", i)):
            n = "smooth_quartz" if k == 0 else EL[quart(x, z)]["toit"]
            if abs(i) == r:
                g, f2 = x < CX, z < CZ
                bloc(x, y, z, escalier(n, "south" if f2 else "north", ("outer_left" if g else "outer_right") if f2 else ("outer_right" if g else "outer_left")))
            else: bloc(x, y, z, escalier(n, f))
bloc(CX, 313, CZ, "chiseled_quartz_block"); bloc(CX, 314, CZ, "sea_lantern"); bloc(CX, 315, CZ, "sea_lantern"); bloc(CX, 316, CZ, "end_rod[facing=up]")
for (x, z), e in {(CX - 1, CZ): "nether", (CX, CZ - 1): "end", (CX + 1, CZ): "sift", (CX, CZ + 1): "sculk"}.items(): bloc(x, 313, z, "smooth_quartz_slab[type=bottom]"); bloc(x, 314, z, EL[e]["verre"])
for z in range(CZ - 4, CZ + 5): bloc(CX - 6, 308, z, "dark_oak_planks" if abs(z - CZ) == 4 else "white_concrete")      # l'enseigne
for z in (CZ - 4, CZ + 4): bloc(CX - 6, 309, z, "lantern[hanging=false]")
bloc(CX, 311, CZ, "iron_chain[axis=y]"); bloc(CX, 312, CZ, "iron_chain[axis=y]"); bloc(CX, 310, CZ, "iron_chain[axis=y]"); bloc(CX, 309, CZ, "iron_chain[axis=y]"); bloc(CX, 308, CZ, "lantern[hanging=true]")
for x, z in ((CX - 4, CZ - 4), (CX + 4, CZ - 4), (CX + 4, CZ + 4), (CX - 4, CZ + 4)):                                 # un socle par élément, dans son coin
    e = EL[quart(x, z)]; bloc(x, 302, z, "chiseled_quartz_block"); bloc(x, 303, z, e["clair"]); bloc(x, 304, z, e["verre"])
for x in (CX - 2, CX + 2):
    for z in (CZ - 2, CZ + 2): bloc(x, 306, z, "light[level=15]"); bloc(x, 303, z, "light[level=12]")
for x in range(38, 43):                                                      # l'allée jusqu'à l'avenue
    for z in range(CZ - 1, CZ + 2): bloc(x, S, z, ("smooth_stone", "stone_bricks", "polished_andesite", "andesite")[(x * 3 + z * 5) % 4]); bloc(x, 302, z, "air")
for z in (CZ - 2, CZ + 2): bloc(42, 302, z, "stone_brick_wall"); bloc(42, 303, z, "lantern[hanging=false]")

def comp(t, c="white", **k): return {"text": t, "color": c, **k}
def icone(e): return {"text": EL[e]["i"], "font": "affinites:icones", "color": "white"}
def nom(e, **k): return [icone(e), comp(" " + EL[e]["nom"], EL[e]["c"], **k)]
def snbt(v):
    if isinstance(v, dict): return "{" + ",".join(f"{k}:{snbt(w)}" for k, w in v.items()) + "}"
    if isinstance(v, list): return "[" + ",".join(snbt(w) for w in v) + "]"
    if isinstance(v, bool): return "true" if v else "false"
    return json.dumps(v, ensure_ascii=False)
def ligne(*l):                                                               # un texte fait de morceaux
    r = [""]
    for m in l: r += m if isinstance(m, list) else [m if isinstance(m, dict) else comp(m)]
    return r
def texte(x, y, z, yaw, ech, contenu, tags="", align="center", portee=.6):
    E.append(f'summon minecraft:text_display {x:.3f} {y:.3f} {z:.3f} {{Tags:["academie","academie.decor"{tags}],Rotation:[{yaw}f,0f],view_range:{portee}f,background:0,shadow:1b,line_width:2000,alignment:"{align}",brightness:{{sky:15,block:15}},'
             f'text:{snbt(contenu)},transformation:{{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[{ech}f,{ech}f,{ech}f],right_rotation:[0f,0f,0f,1f]}}}}')
def plaque(x, y, z, sx, sy, sz, b):
    E.append(f'summon minecraft:block_display {x:.3f} {y:.3f} {z:.3f} {{Tags:["academie","academie.decor"],view_range:.8f,brightness:{{sky:15,block:15}},block_state:"minecraft:{b}",'
             f'transformation:{{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[{n3(sx)}f,{n3(sy)}f,{n3(sz)}f],right_rotation:[0f,0f,0f,1f]}}}}')
# les trois tableaux, dans l'ordre de lecture de gauche à droite en entrant : nord, est, sud
class Tableau:
    def __init__(s, cote, larg, bas, haut):
        s.c, m, h = cote, larg / 2, haut - bas
        for g, ep, b in ((.12, .05, "stripped_oak_log"), (0, .08, "gray_concrete")):
            if cote == "nord": plaque(CX + .5 - m - g, bas - g, CZ - 4, 2 * (m + g), h + 2 * g, ep, b)
            if cote == "sud": plaque(CX + .5 - m - g, bas - g, CZ + 5 - ep, 2 * (m + g), h + 2 * g, ep, b)
            if cote == "est": plaque(CX + 5 - ep, bas - g, CZ + .5 - m - g, ep, h + 2 * g, 2 * (m + g), b)
            if cote == "ouest": plaque(CX - 4, bas - g, CZ + .5 - m - g, ep, h + 2 * g, 2 * (m + g), b)
    def __call__(s, u, y, ech, *l, **k):                                     # u : à gauche ou à droite du milieu, pour celui qui lit
        x, z, yaw = {"nord": (CX + .5 + u, CZ - 3.9, 0), "sud": (CX + .5 - u, CZ + 4.9, 180), "est": (CX + 4.9, CZ + .5 + u, 90), "ouest": (CX - 3.9, CZ + .5 - u, -90)}[s.c]
        texte(x, y, z, yaw, ech, l[0] if len(l) == 1 and isinstance(l[0], list) and l[0][:1] == [""] else ligne(*l), **k)
OR, GRIS, VERT, ROUGE = "#ffd76a", "#d8dde6", "#8ff07a", "#ff9a8a"
t = Tableau("nord", 7, 302.55, 306.0)
t(0, 305.4, 1.7, comp("1. Tes points", OR, bold=True))
t(0, 304.98, .95, "Tes armes et ton armure donnent des points.")
for k, e in enumerate(ORDRE):
    u = -1.7 if k % 2 == 0 else 1.7; y = 304.25 - .72 * (k // 2)
    t(u, y, 1.25, nom(e, bold=True)); t(u, y - .24, .8, comp(EL[e]["iles"], GRIS))
t(0, 302.82, .85, "Ton total est affiché ", comp("en bas de ton inventaire", OR), ".")
t = Tableau("est", 7, 302.55, 306.0)
t(0, 305.4, 1.7, comp("2. Qui bat qui ?", OR, bold=True))
t(0, 302.72, .56, {"text": "\ue200", "font": "academie:images", "color": "white"})
for e, u, y in (("nether", -2.35, 304.6), ("end", 2.3, 304.6), ("sculk", -2.3, 302.95), ("sift", 2.25, 302.95)): t(u, y, 1.6, comp(EL[e]["nom"], EL[e]["c"], bold=True))
for u, l in ((-2.38, ("La flèche", "montre celui", "qu'il bat")), (2.38, ("Frappe celui", "que tu bats :", "bonus plus fort"))):
    for k, m in enumerate(l): t(u, 304.1 - .25 * k, .92, comp(m, GRIS))
t = Tableau("sud", 7, 302.55, 306.0)
t(0, 305.4, 1.7, comp("3. Ton coup", OR, bold=True))
t(0, 305.0, .95, "Arme à 5 de dégâts + ", comp("1 dégât ", EL["nether"]["c"]), *[nom("nether")], " :")
for k, (cible, n, c, s) in enumerate((([nom("end")], "5 + 1,2 = 6,2", VERT, "il craint"), ([nom("sift"), "  ", nom("sculk")], "5 + 1 = 6", "white", "normal"), ([nom("nether")], "5 + 0,8 = 5,8", ROUGE, "il résiste"))):
    y = 304.5 - .42 * k; t(-2.1, y, 1, *cible); t(.35, y, 1.05, comp(n, c, bold=True)); t(2.45, y, .85, comp(s, c))
t(0, 303.12, .9, "Ton équipement ", *[nom("nether")], " te protège aussi :")
t(0, 302.84, .9, "tu tiens ", comp("plus longtemps", VERT), " contre les attaques ", *[nom("nether")], ".")
for z in (CZ - 3.0, CZ + 4.0):                                               # en sortant, de chaque côté de la porte
    pass
texte(CX - 4.95 - .0, 305.12, CZ + .5, 90, 1.5, ligne(comp("Entre, c'est expliqué ici", "#fff2cc")), portee=.5)
texte(CX - 3.95, 305.12, CZ + .5, -90, 1.3, ligne(comp("Essaie sur les mannequins, en face !", "#fff2cc")), portee=.5)
texte(CX - 6.03, 308.12, CZ + .5, 90, 3.1, ligne(icone("nether"), icone("end"), comp(" AFFINITÉS ", "#3a2a1c", bold=True), icone("sift"), icone("sculk")), portee=2)
E[-1] = E[-1].replace("shadow:1b", "shadow:0b")

# ---------------------------------------------------------------- les mannequins
MX = 23; PLACES = dict(zip(ORDRE, (102, 108, 114, 120))); sol = lambda x, z: ("smooth_stone", "stone_bricks", "polished_andesite", "andesite")[(x * 3 + z * 5) % 4]
for e, z0 in PLACES.items():
    m = EL[e]
    for x in range(MX - 2, MX + 3):
        for z in range(z0 - 2, z0 + 3):
            bord = x in (MX + 2,) or abs(z - z0) == 2
            bloc(x, S, z, "smooth_quartz" if bord else m["sol"])
            for y in range(302, 308): bloc(x, y, z, "air")
    for z in range(z0 - 2, z0 + 3):
        for y in range(302, 307):
            bloc(MX - 2, y, z, ("purpur_pillar[axis=y]" if e == "end" else "stripped_cherry_log[axis=y]" if e == "sift" else m["mur"]) if abs(z - z0) == 2 else m["sol"] if y < 304 else "gray_concrete")
        bloc(MX - 2, 307, z, m["clair"] if abs(z - z0) == 2 else m["toit"] + "_slab[type=bottom]")
    bloc(MX, 306, z0, "light[level=15]"); bloc(MX + 2, 304, z0, "light[level=13]")
for z in range(100, 123):
    for x in (27, 28): bloc(x, S, z, sol(x, z)); bloc(x, 302, z, "air")
for x in range(26, 33):
    for z in range(110, 113): bloc(x, S, z, sol(x, z)); bloc(x, 302, z, "air")
for z0 in PLACES.values():
    for z in range(z0 - 1, z0 + 2): bloc(26, S, z, sol(26, z)); bloc(26, 302, z, "air")
for z in (109, 113):                                                        # le portique d'entrée
    [bloc(30, y, z, "dark_oak_fence") for y in range(303, 306)]; bloc(30, 307, z, "lantern[hanging=false]")
for z in range(109, 114): bloc(30, 306, z, "dark_oak_log[axis=z]")
bloc(30, 302, 109, "stone_brick_wall"); bloc(30, 302, 113, "stone_brick_wall")
texte(31.03, 306.3, 111.5, -90, 1.9, ligne(comp("MANNEQUINS", "#fff2cc", bold=True)), portee=1.2)
for x, z, b in ((27, 99, "hay_block[axis=y]"), (28, 99, "hay_block[axis=x]"), (27, 123, "hay_block[axis=y]"), (28, 123, "barrel[facing=up]")): bloc(x, 302, z, b)
bloc(27, 303, 99, "hay_block[axis=z]")
for e, z0 in PLACES.items():
    x = MX - 1 + .04; z = z0 + .5
    texte(x, 306.3, z, -90, 2.1, ligne(*nom(e, bold=True)))
    texte(x, 305.95, z, -90, 1.05, ligne("Craint ", *nom(craint(e)))); texte(x, 305.65, z, -90, 1.05, ligne("Résiste ", *nom(e)))
    texte(x, 304.5, z, -90, 1, [""], f',"academie.compteur","academie.{e}"')
IDLE = [["", comp("Tape-moi !", OR, bold=True)]]

def cible(e):                                    # le mannequin que l'on voit, et une cible invisible qui prend les coups
    x, z = MX + .5, PLACES[e] + .5; m = EL[e]
    eq = ",".join(f'{s}:{{id:"minecraft:iron_{i}",count:1,components:{{"minecraft:equippable":{{slot:"{s}",asset_id:"{m["arm"]}"}}}}}}' for s, i in (("chest", "chestplate"), ("legs", "leggings"), ("feet", "boots")))
    return [f"kill @e[type=minecraft:husk,tag=academie.{e}]", f"kill @e[type=minecraft:mannequin,tag=academie.{e}]",
        f'summon minecraft:mannequin {x} 302 {z} {{Tags:["academie","academie.corps","academie.{e}"],Invulnerable:1b,immovable:1b,Silent:1b,hide_description:1b,Rotation:[-90f,0f],profile:{{texture:"academie:entity/mannequin",model:"wide"}},pose:"standing",equipment:{{{eq}}}}}',
        f'summon minecraft:husk {x} 302 {z} {{Tags:["academie","academie.cible","academie.{e}"],NoAI:1b,Silent:1b,NoGravity:1b,PersistenceRequired:1b,CanPickUpLoot:0b,IsBaby:0b,DeathLootTable:"minecraft:empty",Rotation:[-90f,0f],Health:1024f,'
        f'attributes:[{{id:"minecraft:max_health",base:1024d}},{{id:"minecraft:armor",base:0d}},{{id:"minecraft:scale",base:1.1d}},{{id:"minecraft:knockback_resistance",base:1d}},{{id:"minecraft:movement_speed",base:0d}}],'
        f'active_effects:[{{id:"minecraft:invisibility",duration:-1,show_particles:0b,show_icon:0b}},{{id:"minecraft:fire_resistance",duration:-1,show_particles:0b,show_icon:0b}}]}}']

# ---------------------------------------------------------------- les fonctions
CADRE = "17 97 57 131"; COINS = [(x, z) for x in (17, 57) for z in (97, 131)]; PRES = "x=26,y=303,z=111,distance=..40"
V = "academie.var"; A = "affinites.var"; sc = "scoreboard players"
F = {}
def attendre(ici, suite):
    """donjons.py libère des zones au démarrage : on redemande la nôtre jusqu'à ce que ses quatre coins soient là, puis on laisse deux secondes aux affichages déjà posés."""
    ch = " ".join(f"if loaded {x} 303 {z}" for x, z in COINS)
    F[ici] = [f"execute in minecraft:overworld run forceload add {CADRE}", f"execute in minecraft:overworld {ch} run return run schedule function academie:{suite} 2s replace", f"schedule function academie:{ici} 2s replace"]
    return [f"{sc} set #pret {V} 0", f"execute in minecraft:overworld {ch} run {sc} set #pret {V} 1", f"execute if score #pret {V} matches 0 run return run function academie:{ici}"]
def pose(d):                                     # d'abord le bas ; ce qui tient à autre chose en dernier
    tard = lambda b: any(k in b for k in ("lantern[", "chain", "end_rod", "short_grass", "fern", "daisy", "dandelion", "poppy", "carpet"))
    vide = [f"setblock {x} {y} {z} minecraft:air" for (x, y, z), b in sorted(d.items(), key=lambda k: -k[0][1]) if b == "air"]      # de haut en bas, sinon les fleurs tombent en objets
    return vide + [f"setblock {x} {y} {z} minecraft:{b}" for (x, y, z), b in sorted(d.items(), key=lambda k: (tard(k[1]), k[0][1], k[0])) if b != "air"]
GRAINES = "kill @e[type=minecraft:item,x=17,y=296,z=97,dx=40,dy=24,dz=34,nbt={Age:0s}]"     # les fleurs déplacées tombent en objets
F["charger"] = ["# Au démarrage du serveur et après chaque /reload.", *(f"scoreboard objectives add academie.{o} dummy" for o in ("var", "secoue", "fin")), f"{sc} set #h {V} 0", f"{sc} set #loin {V} 0",
    'execute if data storage academie:etat {version:"retire"} run return 0', 'execute if data storage academie:etat {version:"@V@"} run return 0',
    "# Mêmes blocs que la dernière pose : on ne refait que les tableaux, sans toucher à la ville.", *(f"execute if data storage academie:etat {{{c}}} run return run schedule function academie:textes 5s replace" for c in ('version:"8e65b2b510"', 'blocs:"@B@"')), "function academie:installer"]
F["installer"] = ["# Pose la maison et les mannequins.   /function academie:installer", "schedule function academie:poser 5s replace"]
F["poser_suite"] = [*attendre("poser", "poser_suite"), "kill @e[tag=academie]", *pose(B), *E, *(f"function academie:cible/{e}" for e in EL), "function academie:compteur/repos_tous", GRAINES,
    'data merge storage academie:etat {version:"@V@",blocs:"@B@"}', f"execute in minecraft:overworld run forceload remove {CADRE}"]
F["textes_suite"] = [*attendre("textes", "textes_suite"), "kill @e[tag=academie.decor]", *E, "function academie:compteur/repos_tous",
    'data merge storage academie:etat {version:"@V@",blocs:"@B@"}', f"execute in minecraft:overworld run forceload remove {CADRE}"]
F["retirer"] = ["# Enlève tout et remet le terrain d'avant.   /function academie:retirer", "schedule clear academie:poser", "schedule clear academie:poser_suite", "function academie:retirer_attente"]
F["retirer_suite"] = [*attendre("retirer_attente", "retirer_suite"), 'data merge storage academie:etat {version:"retire",blocs:""}', "kill @e[tag=academie]",
    *[f"setblock {x} {y} {z} minecraft:air" for (x, y, z), b in B.items() if any(k in b for k in ("lantern[", "chain", "end_rod"))], *pose({p: avant[p] for p in B}), GRAINES, f"execute in minecraft:overworld run forceload remove {CADRE}"]
for e in EL: F[f"cible/{e}"] = cible(e)
F["tick"] = [f"{sc} add #h {V} 1", f"execute in minecraft:overworld unless entity @a[{PRES}] run return run {sc} set #loin {V} 0",
    'execute unless data storage academie:etat {version:"@V@"} run return 0',
    "execute in minecraft:overworld as @e[type=minecraft:husk,tag=academie.cible] at @s run function academie:coup/regarder",
    "execute as @e[type=minecraft:mannequin,tag=academie.corps] if score @s academie.secoue matches 1.. run function academie:coup/secouer",
    f"execute as @e[type=minecraft:text_display,tag=academie.chiffre] if score @s academie.fin < #h {V} run kill @s",
    f"execute as @e[type=minecraft:text_display,tag=academie.compteur] if score @s academie.fin = #h {V} run function academie:compteur/repos",
    "# Toutes les cinq secondes : les mannequins sont-ils bien là, une seule fois chacun ?", f"{sc} add #loin {V} 1", f"execute if score #loin {V} matches 100.. run function academie:verifier"]
F["verifier"] = [f"{sc} set #loin {V} 0"]
for e in EL: F["verifier"] += [f"execute store result score #a {V} if entity @e[type=minecraft:husk,tag=academie.{e}]", f"execute store result score #b {V} if entity @e[type=minecraft:mannequin,tag=academie.{e}]",
    f"execute unless score #a {V} matches 1 run function academie:cible/{e}", f"execute unless score #b {V} matches 1 run function academie:cible/{e}",
    f"tp @e[type=minecraft:husk,tag=academie.{e},limit=1] {MX + .5} 302 {PLACES[e] + .5} -90 0"]
F["verifier"] += ["# Un chiffre ou un détail gardé d'avant un redémarrage, quand le compteur de temps est reparti de zéro.", f"{sc} operation #tard {V} = #h {V}", f"{sc} add #tard {V} 400",
    f"execute as @e[type=minecraft:text_display,tag=academie.chiffre] if score @s academie.fin > #tard {V} run kill @s",
    f"execute as @e[type=minecraft:text_display,tag=academie.compteur] if score @s academie.fin > #tard {V} run function academie:compteur/repos"]
F["coup/regarder"] = ["# Une arme qui enflamme cacherait le mannequin derrière les flammes.", "execute unless data entity @s {Fire:0s} run data modify entity @s Fire set value 0s", f"execute store result score #v {V} run data get entity @s Health 100", f"execute if score #v {V} matches 102400.. run return 0",
    f"{sc} set #base {A} 102400", f"{sc} operation #base {A} -= #v {V}", "data modify entity @s Health set value 1024f",
    *(f"{sc} set #{e} {A} 0" for e in EL), *(f"{sc} set #m_{e} {A} 0" for e in EL), *(f"execute if entity @s[tag=academie.{e}] run {sc} set #m_{e} {A} {POINTS}" for e in EL),
    "execute on attacker if entity @s[type=minecraft:player] run function affinites:porter/compter", "function affinites:coup/calculer",
    "# Une décimale, avec une virgule.", *(l for n, s in (("arme", ["#base"]), ("bonus", ["#bonus"]), ("total", ["#base", "#bonus"])) for l in (
        f"{sc} set #n {V} 5", *(f"{sc} operation #n {V} += {q} {A}" for q in s), f"{sc} operation #n {V} /= #dix {V}", f"{sc} operation #u {V} = #n {V}", f"{sc} operation #u {V} %= #dix {V}", f"{sc} operation #n {V} /= #dix {V}",
        f"execute store result storage academie:tmp c.{n} int 1 run scoreboard players get #n {V}", f"execute store result storage academie:tmp c.{n}_d int 1 run scoreboard players get #u {V}")),
    'data modify storage academie:tmp c merge value {i:"",c:"white",avis:"Aucun point d\'élément sur toi",ac:"#d8dde6"}',
    *(f'execute if score #montre {A} matches {k} run data modify storage academie:tmp c merge value {{i:"{m["i"]}",c:"{m["c"]}",avis:"Dégâts normaux",ac:"white"}}' for k, m in enumerate(EL.values())),
    "# Craint ou résiste : le bonus obtenu, comparé à celui qu'un mannequin sans élément aurait donné (en %).",
    f"{sc} set #r {V} 0", *(f"{sc} operation #r {V} += #{e} {A}" for e in EL), f"{sc} operation #r {V} *= #base {A}", f"{sc} operation #r {V} /= #200 {V}", f"{sc} operation #k {V} = #bonus {A}", f"{sc} operation #k {V} *= #100 {V}", f"{sc} operation #k {V} /= #r {V}",
    f'execute if score #montre {A} matches 0.. if score #k {V} matches 104.. run data modify storage academie:tmp c merge value {{avis:"Il craint ton élément !",ac:"{VERT}"}}',
    f'execute if score #montre {A} matches 0.. if score #k {V} matches ..96 run data modify storage academie:tmp c merge value {{avis:"Il résiste à ton élément",ac:"{ROUGE}"}}',
    f"{sc} operation #fin {V} = #h {V}", f"{sc} add #fin {V} 24", f"{sc} operation #fin2 {V} = #h {V}", f"{sc} add #fin2 {V} 300",
    "execute positioned ~ ~1.1 ~ run function academie:coup/chiffre with storage academie:tmp c",
    "execute as @e[type=minecraft:text_display,tag=academie.compteur,distance=..4] run function academie:compteur/ecrire with storage academie:tmp c",
    f"scoreboard players set @e[type=minecraft:mannequin,tag=academie.corps,distance=..1] academie.secoue 6",
    "playsound minecraft:entity.armor_stand.hit master @a[distance=..16] ~ ~1 ~ 1 1", f"execute if score #k {V} matches 104.. if score #montre {A} matches 0.. run playsound minecraft:entity.experience_orb.pickup master @a[distance=..16] ~ ~1 ~ .4 1.3",
    'particle minecraft:block{block_state:"minecraft:hay_block"} ~.3 ~1.2 ~ .15 .25 .15 0 6']
F["charger"][2:2] = [f"{sc} set #dix {V} 10", f"{sc} set #100 {V} 100", f"{sc} set #200 {V} 200"]
F["coup/chiffre"] = ['$summon minecraft:text_display ~ ~ ~ {Tags:["academie","academie.chiffre","academie.neuf"],billboard:"center",background:0,shadow:1b,view_range:.5f,teleport_duration:0,brightness:{sky:15,block:15},text:["",{text:"$(i)",font:"affinites:icones",color:"white"},{text:" $(total),$(total_d)",color:"$(c)",bold:true}],transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.3f,1.3f,1.3f],right_rotation:[0f,0f,0f,1f]}}',
    "execute as @e[type=minecraft:text_display,tag=academie.neuf] at @s run function academie:coup/chiffre_naitre"]
F["coup/chiffre_naitre"] = ["tag @s remove academie.neuf", f"{sc} operation @s academie.fin = #fin {V}", "execute facing entity @p eyes rotated ~ 0 run tp @s ^ ^ ^.8",
    f"execute store result score #n {V} run random value 0..2", f"execute if score #n {V} matches 0 at @s run tp @s ~ ~ ~.45", f"execute if score #n {V} matches 1 at @s run tp @s ~ ~ ~-.45", "schedule function academie:coup/monter 2t append"]
F["coup/monter"] = ["execute as @e[type=minecraft:text_display,tag=academie.chiffre,tag=!academie.monte] run function academie:coup/monter_un"]
F["coup/monter_un"] = ["tag @s add academie.monte", "data merge entity @s {start_interpolation:0,interpolation_duration:18,transformation:{translation:[0f,0.8f,0f]}}"]
F["coup/secouer"] = [f"{sc} remove @s academie.secoue 1", *(f"execute if score @s academie.secoue matches {k} run rotate @s {-90 + a} {p}" for k, a, p in ((5, 14, -8), (4, 8, -4), (3, -10, 3), (2, -5, 2), (1, 4, 0), (0, 0, 0)))]
F["compteur/ecrire"] = [f"{sc} operation @s academie.fin = #fin2 {V}",
    '$data modify entity @s text set value ["",{text:"$(total),$(total_d)\\n",color:"$(c)",bold:true},{text:"Arme $(arme),$(arme_d)  ",color:"white"},{text:"$(i)",font:"affinites:icones",color:"white"},{text:" +$(bonus),$(bonus_d)\\n",color:"$(c)"},{text:"$(avis)",color:"$(ac)"}]',
    "data merge entity @s {transformation:{scale:[.95f,.95f,.95f]}}"]
F["compteur/repos"] = [f"{sc} set @s academie.fin 0", f"data modify entity @s text set value {snbt(IDLE[0])}", "data merge entity @s {transformation:{scale:[1.1f,1.1f,1.1f]}}"]
F["compteur/repos_tous"] = ["execute as @e[type=minecraft:text_display,tag=academie.compteur] run function academie:compteur/repos"]

manque = [p for p in B if p not in avant]
if manque: raise SystemExit(f"donnees/terrain.json ne connaît pas {len(manque)} blocs, par exemple {manque[0]}")
if __name__ == "__main__":
    v = hashlib.sha1(json.dumps(F, sort_keys=True).encode()).hexdigest()[:10]
    vb = hashlib.sha1(json.dumps(sorted(map(str, B.items()))).encode()).hexdigest()[:10]
    fichiers = {"pack.mcmeta": json.dumps({"pack": {"description": "Portalrush : la Maison des affinités et les mannequins", "min_format": 107, "max_format": 9999}}, ensure_ascii=False),
                "data/minecraft/tags/function/load.json": '{"values":["academie:charger"]}', "data/minecraft/tags/function/tick.json": '{"values":["academie:tick"]}',
                **{f"data/academie/function/{n}.mcfunction": "\n".join(l).replace("@V@", v).replace("@B@", vb) + "\n" for n, l in F.items()}}
    s = ICI / "sortie"; s.mkdir(exist_ok=True)
    with zipfile.ZipFile(s / "portalrush-academie.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for n in sorted(fichiers): z.writestr(zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)), fichiers[n], zipfile.ZIP_DEFLATED)
    print(f"version {v} : {len(F)} fonctions, {len(B)} blocs, {len(E)} affichages")
