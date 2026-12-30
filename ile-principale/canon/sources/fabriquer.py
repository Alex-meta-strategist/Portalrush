#!/usr/bin/env python3
"""Le canon à joueurs de l'île principale.  python fabriquer.py  ->  sortie/portalrush-canon.zip

Tout se règle dans reglages.json. Il ne faut que Python. donnees/terrain.json garde les blocs d'avant, pour « retirer ».
"""
import hashlib, json, math, zipfile
from pathlib import Path

ICI = Path(__file__).resolve().parent
R = json.loads((ICI / "reglages.json").read_text(encoding="utf-8"))
O, PNJ, FIN = R["canon"], R["pnj"], R["arrivee"]
ATT, VOL, PRIX, NOM = R["attente_ticks"], R["vol_ticks"], R["prix"], R["nom"]
ASSISE = 0.6                       # un joueur assis a les pieds 0,6 bloc sous son siège
BOUCHE = 3.9                       # où le joueur attend, le long du tube
TUBE = '*[minecraft:custom_data~{arme:"gloutonnoir:tube_lubrifiant"}]'

# ---------------------------------------------------------------- la visée et le vol
e = math.radians(R["inclinaison"])
dx, dz = FIN[0] - O[0], FIN[2] - O[2]
D = math.hypot(dx, dz)
W = (dx / D, 0.0, dz / D)                                                    # vers l'arrivée, à plat
A = (W[0] * math.cos(e), math.sin(e), W[2] * math.cos(e))                    # l'axe du tube
P0 = tuple(O[i] + BOUCHE * A[i] for i in range(3))
PF = (FIN[0], FIN[1] + ASSISE, FIN[2])
vh = math.hypot(PF[0] - P0[0], PF[2] - P0[2]) / VOL
vy = vh * math.tan(e)
g = 2 * (vy * VOL + P0[1] - PF[1]) / VOL ** 2


def point(k):
    """Où est le siège k ticks après le coup de canon."""
    return P0[0] + W[0] * vh * k, P0[1] + vy * k - g * k * k / 2, P0[2] + W[2] * vh * k


n3 = lambda v: f"{v:.3f}".rstrip("0").rstrip(".")
xyz = lambda p: " ".join(n3(v) for v in p)

# ---------------------------------------------------------------- le canon : des blocs affichés, inclinés pour de vrai
def quat(m):
    """Matrice (colonnes X, Y, Z) -> quaternion x, y, z, w."""
    (a, d, g_), (b, e_, h), (c, f, i) = m
    t = a + e_ + i
    if t > 0:
        s = math.sqrt(t + 1) * 2; return (h - f) / s, (c - g_) / s, (d - b) / s, s / 4
    if a > e_ and a > i:
        s = math.sqrt(1 + a - e_ - i) * 2; return s / 4, (b + d) / s, (c + g_) / s, (h - f) / s
    if e_ > i:
        s = math.sqrt(1 + e_ - a - i) * 2; return (b + d) / s, s / 4, (f + h) / s, (c - g_) / s
    s = math.sqrt(1 + i - a - e_) * 2; return (c + g_) / s, (f + h) / s, s / 4, (d - b) / s


comb = lambda *t: tuple(sum(k * v[i] for k, v in t) for i in range(3))
COTE = (-W[2], 0.0, W[0])                                                    # à droite quand on regarde l'arrivée
HAUT = (COTE[1] * A[2] - COTE[2] * A[1], COTE[2] * A[0] - COTE[0] * A[2], COTE[0] * A[1] - COTE[1] * A[0])
HAUT = HAUT if HAUT[1] > 0 else tuple(-v for v in HAUT)
Y = (0.0, 1.0, 0.0)
pieces = []                        # (groupe, bloc, centre par rapport à O, axes, tailles)


def droite(x, y):                  # le troisième axe, pour un repère direct
    return x[1] * y[2] - x[2] * y[1], x[2] * y[0] - x[0] * y[2], x[0] * y[1] - x[1] * y[0]


def piece(groupe, bloc, centre, x, y, t): pieces.append((groupe, bloc, centre, (x, y, droite(x, y)), t))


def anneau(bloc, s0, s1, r, ep, cotes=8):
    """Un anneau de planches autour de l'axe du tube, de s0 à s1."""
    for k in range(cotes):
        a = 2 * math.pi * (k + .5) / cotes
        n = comb((math.cos(a), COTE), (math.sin(a), HAUT))
        piece("tube", bloc, comb(((s0 + s1) / 2, A), (r - ep / 2, n)), n, A, (ep, s1 - s0, 2 * r * math.tan(math.pi / cotes) + .004))


anneau("minecraft:waxed_exposed_copper", -1.7, 4.0, 1.0, .22)
anneau("minecraft:gold_block", -1.75, -1.35, 1.09, .12)
anneau("minecraft:gold_block", .2, .55, 1.09, .12)
anneau("minecraft:waxed_copper_block", 3.65, 4.25, 1.22, .4)
piece("tube", "minecraft:waxed_exposed_copper", comb((-1.75, A)), COTE, A, (1.5, .3, 1.5))
piece("tube", "minecraft:gold_block", comb((-2.05, A)), COTE, A, (.5, .4, .5))
for a, l, s in ((-.5, .9, 3.75), (.35, 1.5, 3.4), (.95, .7, 3.85), (2.6, 1.1, 3.6)):        # le lubrifiant qui coule de la bouche
    n = comb((math.cos(a), COTE), (math.sin(a), HAUT)); t = droite(n, A)
    piece("tube", "minecraft:lime_concrete", comb((s + .5 - l / 2, A), (1.27, n)), n, A, (.12, l, .34))
for c in (-1, 1):                  # l'affût et les roues, qui ne bougent pas
    piece("affut", "minecraft:dark_oak_planks", comb((c * 1.32, COTE), (-.75, Y), (-.3, W)), W, Y, (2.6, .7, .3))
    piece("affut", "minecraft:dark_oak_planks", comb((c * 1.32, COTE), (-.1, Y), (-.05, W)), W, Y, (1.1, .8, .3))
    piece("affut", "minecraft:iron_block", comb((c * 1.35, COTE)), W, Y, (.42, .42, .5))
    m = comb((c * 1.72, COTE), (-1.2, Y), (.35, W))
    for k in range(8):
        a = 2 * math.pi * (k + .5) / 8; n = comb((math.cos(a), W), (math.sin(a), Y)); t = comb((-math.sin(a), W), (math.cos(a), Y))
        piece("affut", "minecraft:spruce_planks", comb((1, m), (1.06, n)), n, t, (.24, 1.0, .26))
        if k < 4: piece("affut", "minecraft:stripped_spruce_wood", m, n, t, (2.0, .16, .14))
    piece("affut", "minecraft:gold_block", m, W, Y, (.4, .4, .36))
piece("affut", "minecraft:dark_oak_log", comb((-1.2, Y), (.35, W)), W, Y, (.35, .35, 3.4))
for i, (u, v, y) in enumerate(((0, 0, 0), (.62, 0, 0), (.31, .54, 0), (.31, .2, .5))):       # une pile de boulets
    q = (-160.2 - O[0] + u, 301.3 - O[1] + y, 38.0 - O[2] + v)
    piece("affut", "minecraft:black_concrete", q, W, Y, (.5, .5, .5))


def poser_pieces():
    r = []
    for gr, bloc, c, (x, y, z), t in pieces:
        q = quat((x, y, z))
        coin = comb((1, c), (-t[0] / 2, x), (-t[1] / 2, y), (-t[2] / 2, z))
        l = lambda v: "[" + ",".join(f"{n3(k)}f" for k in v) + "]"
        r.append(f'summon minecraft:block_display {xyz(O)} {{Tags:["canon.decor","canon.{gr}"],teleport_duration:3,view_range:2f,block_state:"{bloc}",'
                 f'transformation:{{translation:{l(coin)},left_rotation:{l(q)},scale:{l(t)},right_rotation:[0f,0f,0f,1f]}}}}')
    return r


# ---------------------------------------------------------------- la plate-forme : de vrais blocs
def plateforme():
    b, cx, cz = {}, math.floor(O[0]), math.floor(O[2])
    import random; h = random.Random(7)
    for x in range(cx - 6, cx + 7):
        for z in range(cz - 6, cz + 7):
            r = math.hypot(x - cx, z - cz)
            if r > 5.4: continue
            devant = (x + .5 - O[0]) * W[0] + (z + .5 - O[2]) * W[2]
            b[x, 300, z] = ("minecraft:" + (h.choice(["mossy_cobblestone", "cobblestone", "mossy_cobblestone"]) if r > 4.5 else
                            h.choice(["blackstone", "cobbled_deepslate", "stone_bricks"]) if devant > 2.2 else
                            h.choice(["stone_bricks", "stone_bricks", "polished_andesite", "mossy_stone_bricks", "cracked_stone_bricks"])))
    for x in range(cx - 1, cx + 2):                                          # on ne traverse pas l'affût
        for z in range(cz - 1, cz + 2):
            for y in (301, 302): b[x, y, z] = "minecraft:barrier"
    for x, z in ((cx - 4, cz - 3), (cx + 4, cz - 3), (cx + 4, cz + 3)):
        b[x, 301, z] = b[x, 302, z] = "minecraft:dark_oak_fence"; b[x, 303, z] = "minecraft:lantern[hanging=false]"
    for p, v in {(cx + 3, 301, cz - 2): "barrel[facing=up]", (cx + 3, 302, cz - 2): "barrel[facing=west]", (cx + 4, 301, cz - 1): "barrel[facing=south]",
                 (cx + 1, 301, cz - 4): "slime_block", (cx + 2, 301, cz - 4): "barrel[facing=up]", (cx + 2, 302, cz - 4): "slime_block"}.items(): b[p] = "minecraft:" + v
    return b


blocs = plateforme()
avant = {tuple(map(int, k.split())): v for k, v in json.loads((ICI / "donnees" / "terrain.json").read_text(encoding="utf-8")).items()}
manque = [p for p in blocs if p not in avant]
if manque: raise SystemExit(f"donnees/terrain.json ne connaît pas {len(manque)} blocs, par exemple {manque[0]}")

# ---------------------------------------------------------------- les fonctions
txt = lambda *l: json.dumps(["", *l], ensure_ascii=False)
def dit(*l): return "tellraw @s " + txt({"text": NOM + " : ", "color": "#FFB45A", "bold": True}, *l)
son = lambda s, v=1, p=1, qui="@s": f"playsound minecraft:{s} master {qui} ~ ~ ~ {v} {p}"
cadre = f"{math.floor(O[0]) - 6} {math.floor(O[2]) - 6} {math.floor(O[0]) + 6} {math.floor(O[2]) + 6}"
COINS = [(x, z) for x in (math.floor(O[0]) - 6, math.floor(O[0]) + 6) for z in (math.floor(O[2]) - 6, math.floor(O[2]) + 6)]


def attendre(ici, suite):
    """donjons.py libère la zone autour des portails au démarrage : on la redemande jusqu'à ce que ses quatre coins soient là,
    puis on laisse deux secondes aux affichages déjà posés pour se charger, sinon ils seraient en double."""
    charge = " ".join(f"if loaded {x} 303 {z}" for x, z in COINS)          # « loaded » ne veut que des nombres entiers
    F[ici] = [f"execute in minecraft:overworld run forceload add {cadre}",
              f"execute in minecraft:overworld {charge} run return run schedule function canon:{suite} 2s replace",
              f"schedule function canon:{ici} 2s replace"]
    return ["scoreboard players set #pret canon.var 0", f"execute in minecraft:overworld {charge} run scoreboard players set #pret canon.var 1",
            f"execute if score #pret canon.var matches 0 run return run function canon:{ici}"]


F = {}
F = {}
F["charger"] = ["# Au démarrage du serveur et après chaque /reload.",
    "scoreboard objectives add skycoins dummy \"Skycoins\"",
    *(f"scoreboard objectives add canon.{o} {c}" for o, c in (("var", "dummy"), ("t", "dummy"), ("vu", "dummy"), ("fin", "dummy"), ("mort", "deathCount"))),
    f"scoreboard players set #prix canon.var {PRIX}",
    "execute if data storage canon:etat {version:\"retire\"} run return 0",
    "execute if data storage canon:etat {version:\"@V@\"} run return 0", "function canon:installer"]
F["installer"] = ["# Pose le canon et " + NOM + ".   /function canon:installer", "schedule function canon:poser 5s replace"]
F["poser_suite"] = [*attendre("poser", "poser_suite"), "kill @e[tag=canon.decor]", *(f"setblock {x} {y} {z} {b}" for (x, y, z), b in sorted(blocs.items(), key=lambda k: (k[0][1], k[0]))),
    *poser_pieces(),
    f'summon minecraft:mannequin {xyz(PNJ)} {{Tags:["canon.decor","canon.corps"],Invulnerable:1b,immovable:1b,Silent:1b,hide_description:1b,Rotation:[-90f,0f],profile:{{texture:"canon:entity/boutefeu",model:"wide"}},pose:"standing"}}',
    f'summon minecraft:interaction {xyz(PNJ)} {{Tags:["canon.decor","canon.clic"],width:1.5f,height:2.2f,response:1b}}',
    f'summon minecraft:text_display {n3(PNJ[0])} {n3(PNJ[1] + 2.35)} {n3(PNJ[2])} {{Tags:["canon.decor"],billboard:"center",view_range:.5f,background:0,shadow:1b,line_width:240,text:[{{text:"{NOM}\\n",color:"#FFB45A",bold:true}},{{text:"Clic droit : coup de canon, {PRIX} Skycoins",color:"#FFE8A0"}}],transformation:{{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[.8f,.8f,.8f],right_rotation:[0f,0f,0f,1f]}}}}',
    "data modify storage canon:etat version set value \"@V@\"", f"execute in minecraft:overworld run forceload remove {cadre}"]
F["retirer"] = ["# Enlève le canon et remet le terrain d'avant.   /function canon:retirer", "schedule clear canon:poser", "schedule clear canon:poser_suite", "function canon:retirer_attente"]
F["retirer_suite"] = [*attendre("retirer_attente", "retirer_suite"), "kill @e[tag=canon.decor]", *(f"setblock {x} {y} {z} minecraft:{avant[x, y, z]}" for x, y, z in sorted(blocs, key=lambda k: (k[1], k))),
    "data modify storage canon:etat version set value \"retire\"", f"execute in minecraft:overworld run forceload remove {cadre}"]
F["tick"] = ["scoreboard players add #h canon.var 1",
    "execute as @e[type=minecraft:interaction,tag=canon.clic] if data entity @s interaction at @s run function canon:pnj/clic",
    "execute as @a[tag=canon.vol] run function canon:vol/tour",
    "# Un siège que plus personne n'occupe disparaît.",
    "kill @e[type=minecraft:item_display,tag=canon.siege,tag=!canon.pris]",
    "tag @e[type=minecraft:item_display,tag=canon.pris] remove canon.pris",
    "execute if score #recul canon.var matches 1.. run function canon:recul",
    "scoreboard players add #q canon.var 1", "execute if score #q canon.var matches 5.. run function canon:pnj/regarder"]
F["recul"] = ["scoreboard players remove #recul canon.var 1", f"execute if score #recul canon.var matches 0 as @e[type=minecraft:block_display,tag=canon.tube] run tp @s {xyz(O)}"]
F["pnj/regarder"] = ["scoreboard players set #q canon.var 0", "execute as @e[type=minecraft:mannequin,tag=canon.corps] at @s if entity @p[distance=..7,gamemode=!spectator,tag=!canon.vol] run rotate @s facing entity @p[tag=!canon.vol,gamemode=!spectator] eyes"]
F["pnj/clic"] = ["data modify storage canon:tmp u set from entity @s interaction.player", "data remove entity @s interaction", "execute as @a[distance=..12] at @s run function canon:pnj/est_ce_lui"]
F["pnj/est_ce_lui"] = ["data modify storage canon:tmp v set from storage canon:tmp u", "execute store success score #d canon.var run data modify storage canon:tmp v set from entity @s UUID",
    "execute if score #d canon.var matches 0 run function canon:pnj/parler"]
F["pnj/parler"] = ["execute if entity @s[tag=canon.vol] run return 0",
    "# Un bouton gardé enfoncé clique sans arrêt : on ne compte que le premier clic, sinon il paierait sans le vouloir.",
    "scoreboard players operation #ecart canon.var = #h canon.var", "scoreboard players operation #ecart canon.var -= @s canon.vu", "scoreboard players operation @s canon.vu = #h canon.var",
    "execute if score #ecart canon.var matches 0..9 run return 0",
    "scoreboard players set #tube canon.var 0", f"execute if items entity @s container.* {TUBE} run scoreboard players set #tube canon.var 1", f"execute if items entity @s weapon.offhand {TUBE} run scoreboard players set #tube canon.var 1",
    "execute if score #tube canon.var matches 0 run return run function canon:pnj/sans_tube",
    "execute unless score @s skycoins >= #prix canon.var run return run function canon:pnj/sans_argent",
    f"execute if entity @a[tag=canon.vol,scores={{canon.t=..{ATT + 10}}}] run return run function canon:pnj/occupe",
    "execute if entity @s[tag=canon.pret] if score @s canon.fin >= #h canon.var run return run function canon:payer",
    "tag @s add canon.pret", "scoreboard players operation @s canon.fin = #h canon.var", "scoreboard players add @s canon.fin 300",
    dit({"text": "Tu as ton tube de lubrifiant, parfait : tu glisseras tout seul. Le tir coûte "}, {"text": f"{PRIX} Skycoins", "color": "gold"}, {"text": ". Clique encore une fois sur moi et je t'envoie dans la plaine !"}), son("entity.villager.yes", 1, .8)]
F["pnj/sans_tube"] = ["tag @s remove canon.pret", dit({"text": "Sans lubrifiant, tu resterais coincé dans le canon. Rapporte-moi un "}, {"text": "tube de lubrifiant", "color": "green"}, {"text": " du Gloutonnoir."}), son("entity.villager.no", 1, .8)]
F["pnj/sans_argent"] = ["tag @s remove canon.pret", dit({"text": "La poudre coûte cher : c'est "}, {"text": f"{PRIX} Skycoins", "color": "gold"}, {"text": ". Tu n'en as que "}, {"score": {"name": "@s", "objective": "skycoins"}, "color": "gold"}, {"text": "."}), son("entity.villager.no", 1, .8)]
F["pnj/occupe"] = [dit({"text": "Il y a déjà quelqu'un dans le canon. Attends qu'il parte !"})]
F["payer"] = ["tag @s remove canon.pret", "scoreboard players operation @s skycoins -= #prix canon.var",
    dit({"text": "En place ! "}, {"text": f"-{PRIX} Skycoins", "color": "gold"}, {"text": " (il t'en reste "}, {"score": {"name": "@s", "objective": "skycoins"}}, {"text": ")."}),
    "scoreboard players set @s canon.t 0", "scoreboard players set @s canon.mort 0", "ride @s dismount", "tag @s add canon.vol", "function canon:vol/asseoir"]
yaw = math.degrees(math.atan2(-W[0], W[2]))
F["vol/asseoir"] = ["# Un siège invisible porte le joueur. Il est remis dessus s'il essaie d'en descendre.",
    f'summon minecraft:item_display {xyz(P0)} {{Tags:["canon.siege","canon.neuf"],teleport_duration:2}}',
    f"execute if score @s canon.t matches 0 run tp @s {n3(P0[0])} {n3(P0[1] - ASSISE)} {n3(P0[2])} {n3(yaw)} -10",
    "ride @s mount @e[type=minecraft:item_display,tag=canon.neuf,limit=1]", "tag @e[type=minecraft:item_display,tag=canon.neuf] remove canon.neuf"]
F["vol/tour"] = ["execute if score @s canon.mort matches 1.. run return run function canon:vol/annuler",
    "execute at @s unless dimension minecraft:overworld run return run function canon:vol/annuler",
    "scoreboard players add @s canon.t 1", "scoreboard players operation #t canon.var = @s canon.t",
    f"execute if score #t canon.var matches {ATT + VOL + 1}.. run return run function canon:vol/arriver",
    "scoreboard players set #assis canon.var 0", "execute on vehicle if entity @s[tag=canon.siege] run scoreboard players set #assis canon.var 1",
    "execute if score #assis canon.var matches 0 run function canon:vol/asseoir",
    "execute on vehicle run function canon:vol/place",
    f"execute if score #t canon.var matches ..{ATT} run return run function canon:vol/compte",
    "execute at @s run particle minecraft:item_slime ~ ~.4 ~ .25 .25 .25 0 4 force @a[distance=..128]", "execute at @s run particle minecraft:cloud ~ ~.4 ~ .1 .1 .1 0.01 3 force @a[distance=..128]"]
F["vol/place"] = ["tag @s add canon.pris", f"execute if score #t canon.var matches ..{ATT} run return run tp @s {xyz(P0)}",
    *(f"execute if score #t canon.var matches {ATT + k} run return run tp @s {xyz(point(k))}" for k in range(1, VOL + 1))]
bouche = " ".join(n3(O[i] + 4.6 * A[i]) for i in range(3)); culasse = " ".join(n3(O[i] - 1.6 * A[i] + (1.1 if i == 1 else 0)) for i in range(3))
F["vol/compte"] = [f"particle minecraft:smoke {culasse} .05 .1 .05 0.02 2 force @a[distance=..64]", f"particle minecraft:flame {culasse} .02 .02 .02 0.01 1 force @a[distance=..64]"]
for i, n in enumerate((3, 2, 1)):
    F["vol/compte"].append(f"execute if score #t canon.var matches {1 + i * ATT // 3} run title @s times 0 14 4")
    F["vol/compte"].append(f"execute if score #t canon.var matches {1 + i * ATT // 3} run title @s title " + json.dumps({"text": str(n), "color": "gold"}))
    F["vol/compte"].append(f"execute if score #t canon.var matches {1 + i * ATT // 3} at @s run " + son("block.note_block.hat", 1, .8 + .2 * i, "@a[distance=..32]"))
F["vol/compte"] += ["execute if score #t canon.var matches 1 at @s run " + son("entity.tnt.primed", 1, 1, "@a[distance=..32]"), f"execute if score #t canon.var matches {ATT} at @s run function canon:vol/feu"]
rec = tuple(O[i] - .45 * A[i] for i in range(3))
F["vol/feu"] = ["title @s clear", son("entity.generic.explode", 2, .8, "@a[distance=..96]"), son("entity.slime.squish", 1.5, .6, "@a[distance=..48]"), son("item.trident.riptide_3", .8, 1),
    f"particle minecraft:explosion {bouche} .3 .3 .3 0 4 force @a[distance=..128]", f"particle minecraft:campfire_cosy_smoke {bouche} .5 .5 .5 0.04 30 force @a[distance=..128]", f"particle minecraft:item_slime {bouche} .6 .6 .6 0.2 50 force @a[distance=..128]",
    f"execute as @e[type=minecraft:block_display,tag=canon.tube] run tp @s {xyz(rec)}", "scoreboard players set #recul canon.var 5"]
F["vol/arriver"] = ["tag @s remove canon.vol", "ride @s dismount", f"tp @s {xyz(FIN)}", "execute at @s run function canon:vol/splash"]
F["vol/splash"] = ["particle minecraft:item_slime ~ ~.2 ~ .8 .2 .8 0.2 60 force @a[distance=..96]", "particle minecraft:poof ~ ~.2 ~ .8 .1 .8 0.05 25 force @a[distance=..96]", son("entity.slime.squish", 1.5, .7, "@a[distance=..48]"), son("block.slime_block.fall", 1.5, .7, "@a[distance=..48]"),
    'title @s actionbar {"text":"Atterrissage en douceur, merci le lubrifiant","color":"green"}']
F["vol/annuler"] = ["# Mort ou parti dans un autre monde : on oublie le vol.", "tag @s remove canon.vol", "scoreboard players set @s canon.mort 0"]

if __name__ == "__main__":
    v = hashlib.sha1(json.dumps(F, sort_keys=True).encode()).hexdigest()[:10]
    fichiers = {"pack.mcmeta": json.dumps({"pack": {"description": "Portalrush : le canon à joueurs", "min_format": 107, "max_format": 9999}}, ensure_ascii=False),
                "data/minecraft/tags/function/load.json": '{"values":["canon:charger"]}', "data/minecraft/tags/function/tick.json": '{"values":["canon:tick"]}',
                **{f"data/canon/function/{n}.mcfunction": "\n".join(l).replace("@V@", v) + "\n" for n, l in F.items()}}
    s = ICI / "sortie"; s.mkdir(exist_ok=True)
    with zipfile.ZipFile(s / "portalrush-canon.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for n in sorted(fichiers): z.writestr(zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)), fichiers[n], zipfile.ZIP_DEFLATED)
    haut = max(point(k)[1] for k in range(VOL + 1))
    print(f"version {v} : {len(F)} fonctions, {len(pieces)} pièces, {len(blocs)} blocs. Départ {xyz(P0)}, sommet y={haut:.1f}, vol {VOL / 20:.2f} s, arrivée {xyz(FIN)}")
