#!/usr/bin/env python3
"""Le Carnaval des Derniers Rires.  python fabriquer.py  ->  sortie/portalrush-carnaval.zip   (Python seul)

reglages.json : seuil de Sift, retour après une chute. donnees/terrain.json garde les blocs d'avant, pour « retirer ».
"""
import hashlib, json, math, random, sys, zipfile
from pathlib import Path
ICI = Path(__file__).resolve().parent; R = json.loads((ICI / "reglages.json").read_text(encoding="utf-8")); SEUIL = R["seuil_sift"]
S = json.loads((ICI / "donnees/sol.json").read_text()); SOL = {tuple(map(int, k.split())): v for k, v in S["sol"].items()}; G = lambda x, z: SOL.get((x, z)) or max([SOL[a, b] for a in range(x - 3, x + 4) for b in range(z - 3, z + 4) if (a, b) in SOL] or [250])
h = random.Random(11); B, E = {}, []
def bloc(x, y, z, b): B[int(x), int(y), int(z)] = b
def zone(x0, y0, z0, x1, y1, z1, b):
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            for z in range(z0, z1 + 1): bloc(x, y, z, b)
n3 = lambda v: f"{v:.3f}".rstrip("0").rstrip(".") if abs(v) > .0004 else "0"
def comp(t, c="white", **k): return {"text": t, "color": c, **k}
def snbt(v):
    if isinstance(v, dict): return "{" + ",".join(f"{k}:{snbt(w)}" for k, w in v.items()) + "}"
    if isinstance(v, list): return "[" + ",".join(snbt(w) for w in v) + "]"
    if isinstance(v, bool): return "true" if v else "false"
    return json.dumps(v, ensure_ascii=False)
def quat(ax, deg):
    a = math.radians(deg) / 2; return tuple(k * math.sin(a) for k in ax) + (math.cos(a),)
def qmul(a, b):
    x, y, z, w = a; X, Y, Z, W = b
    return (w * X + x * W + y * Z - z * Y, w * Y - x * Z + y * W + z * X, w * Z + x * Y - y * X + z * W, w * W - x * X - y * Y - z * Z)
def tourne(q, v):
    x, y, z, w = q; r = qmul(qmul(q, (*v, 0)), (-x, -y, -z, w)); return r[:3]
X_, Y_, Z_ = (1, 0, 0), (0, 1, 0), (0, 0, 1)
L = lambda v: "[" + ",".join(n3(k) + "f" for k in v) + "]"
def piece(o, b, centre, t, q=(0, 0, 0, 1), tags="", plus="", lum=True):
    """Un bloc affiché : o l'ancre, centre par rapport à elle, t ses tailles, q sa rotation."""
    c = tourne(q, tuple(-k / 2 for k in t)); tr = tuple(centre[i] + c[i] for i in range(3))
    E.append(f'summon minecraft:block_display {n3(o[0])} {n3(o[1])} {n3(o[2])} {{Tags:["carnaval","carnaval.decor"{tags}],view_range:1.2f,{"brightness:{sky:15,block:13}," if lum else ""}block_state:"minecraft:{b}",{plus}'
             f'transformation:{{translation:{L(tr)},left_rotation:{L(q)},scale:{L(t)},right_rotation:[0f,0f,0f,1f]}}}}')
def objet(x, y, z, item, ech, q=(0, 0, 0, 1), tags="", comps=""):
    E.append(f'summon minecraft:item_display {n3(x)} {n3(y)} {n3(z)} {{Tags:["carnaval","carnaval.decor"{tags}],view_range:.8f,brightness:{{sky:15,block:14}},item_display:"fixed",item:{{id:"minecraft:{item}",count:1{comps}}},'
             f'transformation:{{translation:[0f,0f,0f],left_rotation:{L(q)},scale:{L((ech,) * 3)},right_rotation:[0f,0f,0f,1f]}}}}')
def texte(x, y, z, yaw, ech, *l, portee=1.0, pitch=0, centre=False, tags="", fond=False):
    t = "" .join(("",)); lig = ["", *[m if isinstance(m, dict) else comp(m) for m in l]]
    E.append(f'summon minecraft:text_display {n3(x)} {n3(y)} {n3(z)} {{Tags:["carnaval","carnaval.decor"{tags}],Rotation:[{n3(yaw)}f,{n3(pitch)}f],{"billboard:center," if False else ""}{"billboard:" + chr(34) + "center" + chr(34) + "," if centre else ""}view_range:{portee}f,background:{"-1441722095" if fond else 0},shadow:1b,line_width:400,brightness:{{sky:15,block:15}},'
             f'text:{snbt(lig)},transformation:{{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:{L((ech,) * 3)},right_rotation:[0f,0f,0f,1f]}}}}')
OR, ROSE, GRIS, SANG = "#ffd76a", "#ff8fa8", "#d8dde6", "#ff6b6b"

# ================================================================ le diamant vert s'en va
for x, y, z in S["diamant"]: bloc(x, y, z, "air")
for x in range(-222, -209):
    for z in range(93, 106):
        d = [y for a, y, b in S["diamant"] if (a, b) == (x, z)]
        if d and min(d) <= G(x, z) + 1 and G(x, z) < 251 and G(x, z) > 240:
            for y in range(G(x, z) + 1, 252): bloc(x, y, z, "grass_block" if y == 251 else "dirt")
            SOL[x, z] = 251

# ================================================================ les allées de sable, au ras du sol
CONF = ["smooth_sandstone"] * 6 + ["cut_sandstone"] * 3 + ["sandstone"] * 2 + ["yellow_terracotta", "red_terracotta", "orange_terracotta"]
allee = set()
def chemin(pts, l):
    for (x0, z0), (x1, z1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(z1 - z0)) * 2) + 1
        for i in range(n + 1):
            cx, cz = x0 + (x1 - x0) * i / n, z0 + (z1 - z0) * i / n
            for x in range(int(cx - l) - 1, int(cx + l) + 2):
                for z in range(int(cz - l) - 1, int(cz + l) + 2):
                    if math.hypot(x + .5 - cx, z + .5 - cz) <= l: allee.add((x, z))
chemin([(-198, 84.5), (-213, 84.5), (-219, 87), (-221.5, 91)], 2.3)                       # de l'entrée jusqu'au bouffon
chemin([(-215, 85), (-224, 81), (-230.5, 76)], 2.3)                                        # vers le chapiteau
chemin([(-206, 84), (-206, 77)], 1.8); chemin([(-212, 85), (-211, 95)], 1.6)               # manège, théâtre
chemin([(-210.5, 94), (-206, 97.5), (-200, 98.5)], 1.4)                                # derrière les stands, jusqu'à la roulotte
for x in range(-219, -207):
    for z in range(80, 90):
        if math.hypot(x + 6.5 + 206.5, z + .5 - 85) < 5.4: allee.add((x, z))
for x, z in sorted(allee):
    if G(x, z) < 245: continue
    bloc(x, G(x, z), z, h.choice(CONF))

# ================================================================ le grand chapiteau
CX, CZ, Y0 = -231, 60, 252                                                                 # le sol du chapiteau
def toit(r): return 260 + 13.5 * max(0, 1 - r / 15.6) ** 1.45
for x in range(CX - 17, CX + 18):
    for z in range(CZ - 17, CZ + 18):
        r = math.hypot(x - CX, z - CZ); a = (math.atan2(x - CX, z - CZ) + math.pi / 16) % (2 * math.pi); sect = int(a / (2 * math.pi) * 16); raye = sect % 2
        if r > 15.6: continue
        for y in range(Y0 + 1, 262): bloc(x, y, z, "air")
        if r <= 14.6:
            for y in range(min(G(x, z), Y0), Y0): bloc(x, y, z, "dirt")
            bloc(x, Y0, z, "sand" if False else "smooth_sandstone" if r < 6 else "red_terracotta" if r < 7.1 else "packed_mud" if (x + z) % 3 else "coarse_dirt")
            if r > 5.2 and r < 7.1 and not (abs(x - CX) <= 1 and z > CZ): bloc(x, Y0 + 1, z, ("red_wool" if int((a * 12 / math.pi)) % 2 else "yellow_wool") if r >= 6 else B[x, Y0 + 1, z])
        elif G(x, z) > Y0: bloc(x, Y0, z, "grass_block")
        if 13.5 <= r < 14.6:                                                               # la toile des murs
            porte = z > CZ and abs(x - CX) <= 2
            for y in range(Y0 + 1, 260):
                if porte and y < Y0 + 6: continue
                bloc(x, y, z, "red_wool" if raye else "black_wool")
            if porte and abs(x - CX) == 2:
                for y in range(Y0 + 1, Y0 + 6): bloc(x, y, z, "yellow_wool")
        y1 = int(toit(r)); y0 = int(toit(min(15.6, r + 1))) if r > 1 else y1 - 1
        for y in range(min(y0 + (1 if y0 < y1 else 0), y1), y1 + 1): bloc(x, y, z, "red_wool" if raye else "black_wool")
        if r > 14.6:                                                                       # le lambrequin d'or
            bloc(x, 259, z, "yellow_wool" if (int(a * 40 / math.pi)) % 2 else "orange_wool")
for y in range(273, 279): bloc(CX, y, CZ, "stripped_spruce_log[axis=y]")
for dx in range(1, 5): bloc(CX + dx, 278, CZ, "red_wool"); bloc(CX + dx, 277, CZ, "yellow_wool" if dx < 4 else "air")
bloc(CX, 279, CZ, "gold_block")
for sx, sz in ((1, 1), (1, -1), (-1, 1), (-1, -1)):                                        # quatre mâts cerclés d'or
    x, z = CX + 6 * sx, CZ + 6 * sz
    for y in range(Y0 + 1, int(toit(math.hypot(6, 6)))): bloc(x, y, z, "gold_block" if y in (Y0 + 1, Y0 + 5, Y0 + 9) else "stripped_spruce_log[axis=y]")
    for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)): bloc(x + dx, Y0 + 5, z + dz, "lantern[hanging=false]" if False else "light[level=15]")
for x in range(CX - 13, CX + 14):                                                          # les gradins, autour du fond
    for z in range(CZ - 13, CZ + 14):
        r = math.hypot(x - CX, z - CZ)
        if 9.2 <= r < 13.5 and z < CZ + 6 and abs(x - CX) > 1:
            k = int((r - 9.2) / 1.45)
            for y in range(Y0 + 1, Y0 + 2 + k): bloc(x, y, z, "spruce_planks" if y < Y0 + 1 + k else ("red_wool" if (int(math.atan2(x - CX, z - CZ) * 9)) % 2 else "spruce_planks"))
for i in range(12):                                                                        # lanternes et lumière
    a = i * math.pi / 6 + math.pi / 12; x, z = round(CX + 12.4 * math.sin(a)), round(CZ + 12.4 * math.cos(a)); bloc(x, 259, z, "lantern[hanging=true]")
    x, z = round(CX + 9 * math.sin(a)), round(CZ + 9 * math.cos(a)); bloc(x, 257, z, "light[level=15]")
for y in range(267, 271): bloc(CX, y, CZ, "iron_chain[axis=y]")
bloc(CX, 266, CZ, "gold_block")
for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)): bloc(CX + dx, 266, CZ + dz, "gold_block"); bloc(CX + 2 * dx, 266, CZ + 2 * dz, "gold_block"); bloc(CX + 2 * dx, 265, CZ + 2 * dz, "lantern[hanging=true]")
bloc(CX, 265, CZ, "sea_lantern"); bloc(CX, 262, CZ, "light[level=15]"); bloc(CX, 256, CZ, "light[level=14]")
# la piste : la cible au contour de dagues, et la malle à scier
P = (CX + .5, Y0 + 1, CZ - 4.4)
piece(P, "stripped_oak_wood", (0, 1.7, 0), (3, 3.4, .25)); piece(P, "red_concrete", (0, 1.7, .14), (2.5, 2.9, .04)); piece(P, "white_concrete", (0, 1.7, .17), (1.9, 2.4, .04))
piece(P, "black_concrete", (0, 1.25, .2), (.62, 1.5, .03)); piece(P, "black_concrete", (0, 2.3, .2), (.5, .5, .03)); piece(P, "black_concrete", (0, 1.75, .2), (1.35, .22, .03))
for dx, dy, r in ((-.5, 2.6, 60), (.5, 2.65, -60), (0, 2.95, 0), (-.95, 2.05, 80), (.95, 2.05, -80), (-.6, 1.2, 100), (.6, 1.1, -100), (-.55, .6, 120)): objet(P[0] + dx, P[1] + dy, P[2] + .35, "iron_sword", .55, qmul(quat(Z_, 180 + r + 45), quat(Y_, 0)))
Q = (CX + 3.6, Y0 + 1, CZ - 1.5); q = quat(Y_, 25)
for dx in (-.85, .75): piece(Q, "dark_oak_planks", tourne(q, (dx, .75, 0)), (1.35, .8, .95), q); piece(Q, "gold_block", tourne(q, (dx, .75, 0)), (.18, .84, .99), q); piece(Q, "spruce_planks", tourne(q, (dx, .18, 0)), (.9, .36, .6), q)
piece(Q, "red_concrete", tourne(q, (-.05, .37, 0)), (.24, .02, .8), q); piece(Q, "iron_block", tourne(q, (-.06, 1.15, 0)), (.03, .5, 1.5), q)

# ================================================================ le manège
MX, MZ, MY = -205.5, 69.5, 251
for x in range(-213, -197):
    for z in range(62, 78):
        r = math.hypot(x + .5 - MX, z + .5 - MZ); a = math.atan2(x + .5 - MX, z + .5 - MZ) % (2 * math.pi); s = int(a / (2 * math.pi) * 16) % 2
        if r > 6.9: continue
        for y in range(MY + 1, MY + 13): bloc(x, y, z, "air")
        if r <= 6.4:
            for y in range(min(G(x, z), MY), MY + 1): bloc(x, y, z, "dirt")
            bloc(x, MY + 1, z, "smooth_quartz" if r < 5.6 and int(r) % 2 else "red_terracotta" if r < 5.6 else "smooth_sandstone")
        if r < 1.5:
            for y in range(MY + 2, MY + 8): bloc(x, y, z, "gold_block" if y in (MY + 2, MY + 7) else "red_wool" if (x + z) % 2 else "white_wool")
        yt = MY + 8 + int(4.2 * max(0, 1 - r / 6.9)); bloc(x, yt, z, "red_wool" if s else "white_wool")
        if r < 5.5: bloc(x, yt - 1, z, "red_wool" if s else "white_wool")
        if r > 6: bloc(x, MY + 7, z, "yellow_wool" if int(a * 20 / math.pi) % 2 else "red_wool")
bloc(-206, MY + 13, 69, "gold_block"); bloc(-206, MY + 14, 69, "lantern[hanging=false]")
for i in range(8):
    a = i * math.pi / 4 + math.pi / 8; x, z = math.floor(MX + 5.8 * math.sin(a)), math.floor(MZ + 5.8 * math.cos(a))
    for y in range(MY + 2, MY + 7): bloc(x, y, z, "stripped_birch_log[axis=y]" if y % 2 else "stripped_mangrove_log[axis=y]")
for i in range(4):
    a = i * math.pi / 2; bloc(math.floor(MX + 3.6 * math.sin(a)), MY + 6, math.floor(MZ + 3.6 * math.cos(a)), "light[level=15]")
MO = (MX, MY + 2, MZ); MT = ',"carnaval.manege"'; MP = "teleport_duration:2,"
for i, (robe, selle) in enumerate((("white_concrete", "red_wool"), ("black_concrete", "yellow_wool"), ("brown_terracotta", "blue_wool"), ("light_gray_concrete", "purple_wool"), ("white_concrete", "black_wool"), ("orange_terracotta", "red_wool"))):
    q = quat(Y_, i * 60); hh = .35 if i % 2 else .75
    def p(b, c, t, extra=(0, 0, 0, 1)): piece(MO, b, tourne(q, (c[0] + 3.9, c[1] + hh, c[2])), t, qmul(q, extra), MT, MP)
    p(robe, (0, 1, 0), (.6, .62, 1.35)); p(robe, (0, 1.5, .72), (.36, .85, .42), quat(X_, 28)); p(robe, (0, 1.88, 1.08), (.34, .36, .66), quat(X_, 12))
    for dx in (-.2, .2):
        p(robe, (dx, .52, .5), (.17, .62, .18), quat(X_, -38)); p(robe, (dx, .52, -.52), (.17, .62, .18), quat(X_, 34))
    p(selle, (0, 1.34, -.05), (.66, .12, .6)); p("gold_block", (0, 1.2, -.05), (.64, .1, .1)); p(selle, (0, 1.45, -.75), (.14, .14, .5), quat(X_, 50))
    p("gold_block", (0, 1.9, 0), (.09, 4.6 - 2 * hh + .6, .09))

# ================================================================ les stands
def stand(x0, z0, l, face, c1, c2, titre, coul):
    """Un comptoir de l blocs, ouvert vers face (+1 : le sud, -1 : le nord), profond de 4."""
    y = max(G(x, z0 + k * -face) for x in range(x0, x0 + l) for k in range(4)); prof = lambda k: z0 - face * k
    for x in range(x0 - 1, x0 + l + 1):
        for k in range(-1, 4):
            z = prof(k)
            for yy in range(y + 1, y + 7): bloc(x, yy, z, "air")
            if k >= 0 and x0 <= x < x0 + l:
                for yy in range(G(x, z), y): bloc(x, yy, z, "dirt")
                bloc(x, y, z, "spruce_planks")
            bloc(x, y + 4 + (1 if k >= 1 else 0), z, c1 + "_wool" if (x - x0) % 2 else c2 + "_wool")
    for x in (x0, x0 + l - 1):
        for k in (0, 3):
            for yy in range(y + 1, y + (4 if k == 0 else 5)): bloc(x, yy, prof(k), "stripped_dark_oak_log[axis=y]" if k == 3 else "spruce_fence")
    for x in range(x0 + 1, x0 + l - 1):
        for yy in range(y + 1, y + 5): bloc(x, yy, prof(3), c1 + "_wool" if yy < y + 2 else "spruce_planks")
        bloc(x, y + 1, prof(0), "barrel[facing=up]" if x % 2 else "spruce_planks")
    bloc(x0, y + 1, prof(1), "spruce_planks"); bloc(x0 + l - 1, y + 1, prof(2), "air")
    bloc(x0 + l // 2, y + 4, prof(1), "lantern[hanging=true]"); bloc(x0 + 1, y + 3, prof(2), "light[level=15]"); bloc(x0 + l - 2, y + 3, prof(2), "light[level=15]")
    zt = prof(-1) + (1.04 if face > 0 else -.04)
    texte(x0 + l / 2, y + 4.28, zt, 0 if face > 0 else 180, 1.55, comp(titre, coul, bold=True), portee=.9)
    return y + 1
y = stand(-219, 80, 6, 1, "red", "black", "LANCER DE DAGUES", "#ffe9b0"); fil = (-215.5, y, 78.5, 0)
zf = 77 + 1.04
for dx, dy in ((-218 + .9, 2.2), (-216 + .5, 2.35), (-214 + .1, 2.2)):
    o = (dx, y - 1 + dy + .3, zf); piece(o, "red_concrete", (0, 0, .04), (1.2, 1.2, .08)); piece(o, "white_concrete", (0, 0, .09), (.8, .8, .06)); piece(o, "red_concrete", (0, 0, .13), (.36, .36, .06))
    objet(dx + .06, o[1] + .05, zf + .3, "iron_sword", .6, quat(Z_, h.randint(0, 80)))
for i in range(3): objet(-217.2 + i * 1.4, y + 1.06, 80.5, "iron_sword", .55, quat(X_, 90))
y = stand(-206, 89, 5, -1, "pink", "white", "POMMES D'AMOUR", "#fff2f5"); soupir = (-203.5, y, 90.6, 180)
for i in range(3): objet(-204.6 + i * 1.1, y + 1.35, 89.5, "apple", .6); piece((-204.6 + i * 1.1, y + 1, 89.5), "stripped_birch_log", (0, .1, 0), (.06, .3, .06))
objet(-202.6, y + 1.12, 89.6, "potion", .5, comps=',components:{"minecraft:potion_contents":{custom_color:5149489}}')
y = stand(-217, 90, 5, -1, "purple", "blue", "BONNE AVENTURE", "#e9e0ff"); murmure = (-214.5, y, 91.6, 180)
piece((-214.5, y + 1, 90.5), "gold_block", (0, .06, 0), (.5, .12, .5)); piece((-214.5, y + 1, 90.5), "light_blue_stained_glass", (0, .42, 0), (.6, .6, .6), quat(Y_, 45)); piece((-214.5, y + 1, 90.5), "sea_lantern", (0, .42, 0), (.25, .25, .25))
for i in range(3): objet(-216.0 + i * .5, y + 1.05, 90.4, "paper", .4, qmul(quat(Y_, 20 * i - 20), quat(X_, 90)))

# ---------------------------------------------------------------- le petit théâtre, et l'affiche des vedettes
tx, tz = -211, 99; ty = max(G(x, z) for x in range(tx - 3, tx + 4) for z in range(tz, tz + 4))
for x in range(tx - 3, tx + 4):
    for z in range(tz, tz + 4):
        for yy in range(G(x, z) + 1, ty + 1): bloc(x, yy, z, "dirt")
        for yy in range(ty + 1, ty + 9): bloc(x, yy, z, "air")
        bloc(x, ty + 1, z, "dark_oak_planks" if z > tz else "red_terracotta")
        if z == tz + 3 or abs(x - tx) == 3:
            for yy in range(ty + 2, ty + 6): bloc(x, yy, z, "red_wool" if z < tz + 3 or abs(x - tx) > 1 else "blue_wool")
        bloc(x, ty + 6, z, "yellow_wool" if (x + z) % 2 else "red_wool")
        if abs(x - tx) < 3 and z < tz + 3: bloc(x, ty + 7, z, "red_wool")
for x in range(tx - 2, tx + 3): bloc(x, ty + 2, tz, "spruce_slab[type=bottom]")
bloc(tx - 2, ty + 5, tz, "red_wool"); bloc(tx + 2, ty + 5, tz, "red_wool"); bloc(tx, ty + 5, tz + 1, "light[level=15]")
texte(tx + .5, ty + 6.25, tz - .04, 180, 1.5, comp("PETIT THÉÂTRE", "white", bold=True))
for k, (cc, dx, rr) in enumerate((("white_concrete", -1.1, 0), ("black_concrete", .9, 0), ("red_concrete", 2.0, 78))):                                # trois pantins : l'un ne se relève pas
    o = (tx + .5 + dx, ty + 2.5, tz + 1.4); q = quat(Z_, rr); b0 = 0 if not rr else -.35
    piece(o, cc, (0, .62 + b0, 0), (.5, .7, .3), q); piece(o, "stripped_birch_log", (0 if not rr else -.55, 1.2 if not rr else .32, 0), (.42, .42, .42), q)
    if not rr: piece(o, "iron_block", (.42 * (1 if k == 0 else -1), .8, 0), (.6, .06, .06), quat(Z_, 25 if k == 0 else -25)); piece(o, "white_wool", (0, 2.3, 0), (.02, 1.8, .02))
for x in (-201, -199):
    bloc(x, G(x, 93) + 1, 93, "dark_oak_fence")
ax, az = -207, 81; ay = G(ax, az)                                                          # l'affiche
for dz in (0,):
    bloc(-209, G(-209, 80) + 1, 80, "dark_oak_fence"); bloc(-209, G(-209, 80) + 2, 80, "dark_oak_fence")
O = (-208.5, G(-209, 80) + 1, 80.5)
piece(O, "dark_oak_planks", (0, 2.3, 0), (2.7, 3.0, .16)); piece(O, "smooth_sandstone", (0, 2.3, .09), (2.4, 2.7, .05))
def ligne(yy, ech, *l): texte(O[0], O[1] + yy, O[2] + .14, 0, ech, *l, portee=.5); E[-1] = E[-1].replace("shadow:1b", "shadow:0b")
ligne(3.2, 1.1, comp("CE SOIR", "#7a1e2a", bold=True))
for i, (nm, barre) in enumerate((("Baldric le Généreux", 1), ("La baronne Isolde", 1), ("Le juge Morvan", 1), ("Toi ?", 0))): ligne(2.8 - i * .36, .85, comp(nm, "#3a2a2a" if barre else "#b02e38", strikethrough=bool(barre), bold=not barre))
ligne(1.2, .6, comp("Entrée libre. Sortie, on verra.", "#5a4a4a", italic=True))

# ---------------------------------------------------------------- la roulotte des coulisses : le cercueil et les contrats
# Dessinée porte au sud, puis tournée d'un demi-tour : elle regarde les stands. (le créateur, 2026-12-29 : à droite des stands, et non derrière le manège.)
wx0, wx1, wz0, wz1 = -204, -196, 101, 104; TX, TZ = wx0 + wx1, wz0 + wz1; droit = bloc, piece, objet, texte, G; Q180 = quat(Y_, 180)
def bloc(x, y, z, b): droit[0](TX - x, y, TZ - z, b.replace("facing=north", "facing=south"))
def piece(o, b, c, t, q=(0, 0, 0, 1)): droit[1]((TX + 1 - o[0], o[1], TZ + 1 - o[2]), b, (-c[0], c[1], -c[2]), t, qmul(Q180, q))
def objet(x, y, z, i, e, q): droit[2](TX + 1 - x, y, TZ + 1 - z, i, e, qmul(Q180, q))
def texte(x, y, z, yaw, *l, **k): droit[3](TX + 1 - x, y, TZ + 1 - z, yaw + 180, *l, **k)
def G(x, z): return droit[4](TX - x, TZ - z)
wy = max(G(x, z) for x in range(wx0, wx1 + 1) for z in range(wz0, wz1 + 2)) + 1
for x in range(wx0 - 1, wx1 + 2):
    for z in range(wz0 - 1, wz1 + 4):
        for yy in range(G(x, z) + 1, wy + 7): bloc(x, yy, z, "air")
for x in range(wx0, wx1 + 1):
    for z in range(wz0, wz1 + 1):
        bloc(x, wy, z, "dark_oak_planks")
        for yy in range(wy + 1, wy + 4):
            mur = x in (wx0, wx1) or z == wz0 or z == wz1; ouvert = z == wz1 and x in range(wx0 + 2, wx1 - 1)
            if mur and not ouvert: bloc(x, yy, z, "gold_block" if (x in (wx0, wx1) and z in (wz0, wz1)) and yy == wy + 3 else "red_terracotta" if yy != wy + 2 else "purple_wool")
        bloc(x, wy + 4, z, "spruce_planks")
        if z in (wz0 + 1, wz1 - 1): bloc(x, wy + 5, z, "purple_wool")
for x in range(wx0 + 3, wx1 - 2): bloc(x, G(x, wz1 + 1) + 1, wz1 + 1, "spruce_stairs[facing=north,half=bottom]")
for x in (wx0 + 1, wx1 - 1): bloc(x, wy + 3, wz1 - 1, "light[level=15]")
bloc(wx0 + 4, wy + 3, wz0 + 1, "lantern[hanging=true]")
for x in (wx0 + 1.2, wx1 - .2):
    for z in (wz1 + 1.12, wz0 - .12):
        for k in range(4): piece((x, wy + .05, z), "spruce_planks", (0, 0, 0), (1.5, .2, .16), quat(Z_, 45 * k))
        piece((x, wy + .05, z), "gold_block", (0, 0, 0), (.35, .35, .24))
K = (wx0 + 4.5, wy + 1, wz0 + 1.7)
piece(K, "dark_oak_planks", (0, .1, 0), (2.5, .16, 1.0)); piece(K, "red_wool", (0, .2, 0), (2.3, .08, .8))
for sz in (-.48, .48): piece(K, "dark_oak_planks", (0, .4, sz), (2.5, .62, .1))
for sx in (-1.22, 1.22): piece(K, "dark_oak_planks", (sx, .4, 0), (.1, .62, 1.0))
piece(K, "dark_oak_planks", (.35, .98, -.42), (2.5, .1, 1.05), quat(X_, 62)); piece(K, "gold_block", (.35, 1.02, -.32), (.9, .03, .1), quat(X_, 62))
objet(K[0], K[1] + .5, K[2], "poppy", .6, quat(X_, 90))
for i in range(3): objet(wx1 - 1.2 - i * .7, wy + 2.6, wz0 + 1.12, "iron_sword", .7, quat(Z_, 135))
texte(wx0 + 4.5, wy + 3.62, wz1 + 1.04, 0, 1.0, comp("COULISSES, DÉFENSE D'ENTRER", "#ffe9b0", bold=True), portee=.6)
bloc, piece, objet, texte, G = droit

# ================================================================ l'arche d'entrée et son masque
gx = -199
for z in (80, 88):
    for x in (gx - 1, gx):
        for dz in (0, 1):
            zz = z + dz - (1 if z == 80 else 0); g = G(x, zz)
            for yy in range(g + 1, 262): bloc(x, yy, zz, "red_wool" if ((yy + dz + x) // 2) % 2 else "yellow_wool" if yy > 259 else "black_wool")
            bloc(x, 262, zz, "gold_block")
    bloc(gx, 263, z if z == 80 else 88, "lantern[hanging=false]")
for z in range(81, 88):
    for yy in (257, 258): bloc(gx, yy, z, "red_wool" if yy == 257 else "black_wool"); bloc(gx - 1, yy, z, "red_wool" if yy == 257 else "black_wool")
MASQ = ["..wwwww..", ".wwwwwww.", "wkkwwwkkw", "wwkwwwkkw", "wwwwwwwbw", "wkwwwwkbw", "wwkkkkkww", ".wwrrrww.", "..wwwww.."]
for j, l in enumerate(MASQ):
    for i, c in enumerate(l):
        if c != ".": bloc(gx, 268 - j + 0, 88 - i, {"w": "white_concrete", "k": "black_concrete", "b": "light_blue_concrete", "r": "red_concrete"}[c])
for z in (80, 88):
    for k in range(3): bloc(gx, 265 + k, z + (-1 - k if z == 80 else 1 + k), "red_wool" if z == 80 else "black_wool")
bloc(gx, 267, 76, "gold_block"); bloc(gx, 267, 92, "gold_block")
texte(gx + 1.05, 257.42, 84.5, -90, 2.1, comp("CARNAVAL DES DERNIERS RIRES", "#ffe9b0", bold=True), portee=2.5)
texte(gx - 1.05, 257.5, 84.5, 90, 1.7, comp("DÉJÀ ? VOUS NOUS MANQUEREZ", "#ffe9b0", bold=True), portee=1.2)
for z in (82, 87): bloc(gx, 256, z, "lantern[hanging=true]")

# ================================================================ les guirlandes
def corde(a, b, creux=1.4, n=None, bulbe=True):
    L_ = math.dist(a, b); n = n or max(3, int(L_ / 2.2)); pts = [tuple(a[i] + (b[i] - a[i]) * k / n - (creux * 4 * (k / n) * (1 - k / n) if i == 1 else 0) for i in range(3)) for k in range(n + 1)]
    for k, (p, q_) in enumerate(zip(pts, pts[1:])):
        d = tuple(q_[i] - p[i] for i in range(3)); l = math.dist(p, q_); ya = math.degrees(math.atan2(d[0], d[2])); pi = -math.degrees(math.asin(d[1] / l)); qq = qmul(quat(Y_, ya), quat(X_, pi)); m = tuple((p[i] + q_[i]) / 2 for i in range(3))
        piece(m, "black_wool", (0, 0, 0), (.05, .05, l + .03), qq)
        if bulbe: piece(m, ("ochre_froglight", "red_concrete", "pearlescent_froglight", "yellow_concrete", "verdant_froglight")[k % 5], (0, -.22, 0), (.3, .34, .3), quat(Y_, ya + 45))
def mat(x, z, ht=5):
    g = G(x, z)
    for yy in range(g + 1, g + ht + 1): bloc(x, yy, z, "spruce_fence")
    bloc(x, g + ht + 1, z, "lantern[hanging=false]"); return (x + .5, g + ht + .6, z + .5)
m1, m2, m3, m4, m5, m6 = mat(-204, 81), mat(-209, 88), mat(-221, 83), mat(-224, 86), mat(-199, 95), mat(-218, 95)
A1, A2 = (gx - 1.2, 260.5, 80.5), (gx - 1.2, 260.5, 88.5)
for a, b in ((A1, m1), (A2, m2), (m1, m2), (m1, m3), (m2, m4), (m3, m4), (m2, m6), (m2, m5), (m3, (CX + 6, 259.3, CZ + 13.6)), (m4, (CX - 1, 259.3, CZ + 14.8))): corde(a, b)
bloc(-199, G(-199, 93) + 1, 93, "air"); bloc(-201, G(-201, 93) + 1, 93, "air")

# ================================================================ Grelotin, sa boîte à musique, et le tremplin
gr = (-218.5, G(-219, 92) + 1, 92.5)
for x in range(-220, -216):
    for z in range(91, 95):
        if math.hypot(x + .5 + 218.3, z + .5 - 92.8) < 2: bloc(x, G(x, z), z, "red_terracotta" if (x + z) % 2 else "yellow_terracotta")
O = (-219.6, gr[1], 95.2); q = quat(Y_, 150)
piece(O, "dark_oak_planks", (0, .55, 0), (1.5, 1.1, 1.1), q); piece(O, "gold_block", (0, 1.08, 0), (1.56, .1, 1.16), q); piece(O, "gold_block", (0, .06, 0), (1.56, .1, 1.16), q); piece(O, "red_concrete", tourne(q, (0, .58, .56)), (.8, .5, .05), q)
piece(O, "gold_block", tourne(q, (.86, .7, 0)), (.26, .1, .1), q); piece(O, "gold_block", tourne(q, (1.0, .56, 0)), (.08, .36, .08), q); piece(O, "note_block", (0, 1.4, 0), (.5, .5, .5), q)
DY = 251                                                                                    # le dessus du tremplin
for x in range(-229, -221):
    for z in range(92, 97):
        if x == -229 and z in (92, 96): continue
        for yy in range(DY + 1, DY + 4): bloc(x, yy, z, "air")
        bloc(x, DY, z, "red_concrete" if z in (92, 96) or x == -229 else "spruce_planks" if x % 2 else "stripped_spruce_wood")
        if x <= -225 and 93 <= z <= 95 and x % 2: bloc(x, DY - 1, z, "stripped_dark_oak_log[axis=z]")
for z in (92, 96):
    for yy in range(DY + 1, DY + 6): bloc(-224, yy, z, "red_wool" if yy % 2 else "white_wool")
    bloc(-224, DY + 7, z, "lantern[hanging=false]")
for z in range(92, 97): bloc(-224, DY + 6, z, "yellow_wool" if z % 2 else "red_wool")
bloc(-225, DY + 4, 94, "light[level=15]")
texte(-222.95, DY + 6.12, 94.5, -90, 1.7, comp("LE SAUT DU FOU", "white", bold=True), portee=1.4)
texte(-222.95, DY + 5.15, 94.5, -90, 1.5, comp(f"{SEUIL} ", "white", bold=True), {"text": "\ue102", "font": "affinites:icones", "color": "white"}, comp(" Sift, sinon plouf", ROSE), portee=1)

# ================================================================ le parcours, au-dessus du vide
DEP, ARR = (-228.5, 94.5), (-304.0, 141.0); lon = math.dist(DEP, ARR); U = ((ARR[0] - DEP[0]) / lon, (ARR[1] - DEP[1]) / lon); W = (-U[1], U[0])
sys.path.insert(0, str(ICI)); from parcours import parcours
PAS, NAC, BP = parcours(bloc, zone, B, DEP, ARR, U, W, DY, piece, texte, corde, G)

# l'arrivée, sur l'autre île
FX, FZ = -314, 148; FY = max(G(x, z) for x in range(FX - 4, FX + 5) for z in range(FZ - 4, FZ + 5))
for x in range(FX - 6, FX + 7):
    for z in range(FZ - 6, FZ + 7):
        r = math.hypot(x - FX, z - FZ)
        if r > 5.6: continue
        for yy in range(FY + 1, FY + 10): bloc(x, yy, z, "air")
        if r <= 4.6:
            for yy in range(G(x, z), FY): bloc(x, yy, z, "dirt")
            bloc(x, FY, z, "smooth_sandstone" if r < 3.5 else "red_terracotta" if (x + z) % 2 else "yellow_terracotta")
        a = math.atan2(x - FX, z - FZ) % (2 * math.pi); s = int(a / (2 * math.pi) * 12) % 2; yt = FY + 5 + int(4 * max(0, 1 - r / 5.6)); bloc(x, yt, z, "red_wool" if s else "black_wool")
        if r > 4.6: bloc(x, FY + 5, z, "yellow_wool" if (x + z) % 2 else "orange_wool")
for sx in (-3, 3):
    for sz in (-3, 3):
        for yy in range(FY + 1, FY + 6): bloc(FX + sx, yy, FZ + sz, "stripped_spruce_log[axis=y]")
bloc(FX, FY + 10, FZ, "gold_block"); bloc(FX, FY + 4, FZ, "light[level=15]"); bloc(FX, FY + 1, FZ, "gold_block"); bloc(FX, FY + 2, FZ, "bell[attachment=floor,facing=north]")
texte(FX + .5, FY + 3.55, FZ + .5, 0, .9, comp("Clic droit : rentrer au carnaval", "#ffe9b0"), centre=True, portee=.4)

E.append(f'summon minecraft:interaction {FX + .5} {FY + 1} {FZ + .5} {{Tags:["carnaval","carnaval.clic","carnaval.cloche"],width:1.3f,height:2.2f,response:1b}}')
# ================================================================ les personnages
def pnj(nom, titre, x, y, z, yaw, coul, bas, model="wide", plus=""):
    E.append(f'summon minecraft:mannequin {n3(x)} {n3(y)} {n3(z)} {{Tags:["carnaval","carnaval.corps","carnaval.{nom}"],Invulnerable:1b,immovable:1b,Silent:1b,hide_description:1b,Rotation:[{yaw}f,0f],profile:{{texture:"carnaval:entity/{nom}",model:"{model}"}},pose:"standing"{plus}}}')
    E.append(f'summon minecraft:interaction {n3(x)} {n3(y)} {n3(z)} {{Tags:["carnaval","carnaval.clic","carnaval.{nom}"],width:1.3f,height:2.2f,response:1b}}')
    texte(x, y + (3.0 if nom == "grelotin" else 2.3), z, 0, .8, comp(titre + "\n", coul, bold=True), comp(bas, "#ffe8a0"), centre=True, portee=.45)
MAR = 'components:{"minecraft:item_model":"carnaval:marotte"}'
pnj("grelotin", "Grelotin", *gr, -135, "#ff7a6b", "Clic droit : lui parler", plus=f',equipment:{{head:{{id:"minecraft:paper",count:1,components:{{"minecraft:item_model":"carnaval:bonnet"}}}},mainhand:{{id:"minecraft:stick",count:1,{MAR}}}}}')
pnj("fil", "Fil", *fil, "#9fe0b0", "Lanceur de dagues")
pnj("soupir", "Dame Soupir", *soupir, "#ffb0d0", "Confiseuse")
pnj("murmure", "Mère Murmure", *murmure, "#c8b8ff", "Voyante")
pnj("reverence", "Monsieur Révérence", CX + .5, Y0 + 1, CZ + .5, 0, "#ffd76a", "Maître de piste")

from regles_carnaval import fonctions
F = fonctions(R=R, B=B, E=E, S=S, PAS=PAS, NAC=NAC, gr=gr, DY=DY, FX=FX, FY=FY, FZ=FZ, comp=comp, snbt=snbt, n3=n3, ici=ICI, U=U, W=W, DEP=DEP, centre=(CX, CZ))
RENDRE = F.pop('_rendre')
if __name__ == "__main__":
    (ICI / "donnees/touche.json").write_text(json.dumps(sorted({*map(tuple, B), *(tuple(map(int, k.split())) for k in json.loads((ICI / "donnees/pose-v1.json").read_text()))})))
    # la version ne suit que ce qui est posé sur la carte : changer une règle ne repose pas tous les blocs
    v = hashlib.sha1(json.dumps(F["poser_suite"], sort_keys=True).encode()).hexdigest()[:10]
    v = {"e14f48b319": "f4032f02dd"}.get(v, v)                                       # la pose du 2026-12-29, déjà sur le vrai serveur
    fichiers = {"pack.mcmeta": json.dumps({"pack": {"description": "Portalrush : le carnaval des assassins", "min_format": 107, "max_format": 9999}}, ensure_ascii=False),
                "data/minecraft/tags/function/load.json": '{"values":["carnaval:charger"]}', "data/minecraft/tags/function/tick.json": '{"values":["carnaval:tick"]}',
                **{f"data/carnaval/item_modifier/visage_{n}.json": json.dumps({"type": "minecraft:set_components", "components": {"minecraft:custom_model_data": {"floats": [float(n)]}} if n else {"!minecraft:custom_model_data": {}}}) for n in range(3)},
                **{f"data/carnaval/function/{n}.mcfunction": "\n".join(l).replace("@V@", v) + "\n" for n, l in F.items()}}
    s = ICI / "sortie"; s.mkdir(exist_ok=True)
    with zipfile.ZipFile(s / "portalrush-carnaval.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for n in sorted(fichiers): z.writestr(zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)), fichiers[n], zipfile.ZIP_DEFLATED)
    print(f"version {v} : {len(F)} fonctions, {len(B)} blocs, {len(E)} affichages, {len(PAS)} étapes de saut")
