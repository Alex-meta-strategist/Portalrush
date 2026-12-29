"""L'île de départ : une petite île flottante, un grand arbre, une mare et le générateur. Coordonnées vues du centre, l'herbe est à y = 0."""
import math, random
def construire():
    h = random.Random(21); B = {}
    def b(x, y, z, v): B[int(x), int(y), int(z)] = v
    ph = [h.uniform(0, 6.28) for _ in range(6)]
    def bord(a): return 17.5 + 2.2 * math.sin(2 * a + ph[0]) + 1.5 * math.sin(3 * a + ph[1]) + .9 * math.sin(5 * a + ph[2])
    sol = {}
    for x in range(-23, 24):
        for z in range(-23, 24):
            r = math.hypot(x, z) / bord(math.atan2(z, x))
            if r > 1: continue
            haut = 1 if math.hypot(x + 7, z + 7) < 5.2 + .7 * math.sin(3 * math.atan2(z + 7, x + 7)) else 0        # une bosse sous l'arbre
            if r > .93 and haut == 0 and h.random() < .35: haut = -1
            sol[x, z] = haut
            fond = -2 - int(15 * (1 - r ** 1.5) * (.82 + .18 * math.sin(x * .9 + ph[3]) * math.cos(z * .8 + ph[4]))) - h.randint(0, 2)
            for y in range(fond, haut + 1):
                p = haut - y
                if p == 0: v = "grass_block"
                elif p <= 2 + (h.random() < .4): v = "dirt" if h.random() < .85 else "rooted_dirt"
                elif y < fond + 2 and h.random() < .5: v = h.choice(["tuff", "andesite", "mossy_cobblestone"])
                else: v = h.choices(["stone", "andesite", "tuff", "cobblestone", "coal_ore"], [70, 10, 8, 9, 3])[0]
                b(x, y, z, v)
            if r < .55 and h.random() < .10: b(x, fond - 1, z, "pointed_dripstone[thickness=tip,vertical_direction=down,waterlogged=false]"); b(x, fond, z, "dripstone_block")
            if .8 < r < 1 and h.random() < .22:                                                       # des lianes qui pendent du bord
                for k in range(1, h.randint(2, 5)): b(x, fond - k, z, "cave_vines_plant[berries=%s]" % ("true" if h.random() < .3 else "false"))
                y = min(q[1] for q in B if q[0] == x and q[2] == z); b(x, y, z, "cave_vines[age=25,berries=true]")

    # ---- le grand arbre : racines, tronc torsadé, grosses branches, boules de feuilles
    AX, AZ = -7, -7
    def tronc(p, q, r0, r1):
        n = int(max(abs(q[i] - p[i]) for i in range(3)) * 2) + 1; d = [abs(q[i] - p[i]) for i in range(3)]; axe = "xyz"[d.index(max(d))]
        for i in range(n + 1):
            t = i / n; c = [p[k] + (q[k] - p[k]) * t for k in range(3)]; r = r0 + (r1 - r0) * t
            for x in range(math.floor(c[0] - r), math.ceil(c[0] + r) + 1):
                for y in range(math.floor(c[1] - r), math.ceil(c[1] + r) + 1):
                    for z in range(math.floor(c[2] - r), math.ceil(c[2] + r) + 1):
                        if (x - c[0]) ** 2 + ((y - c[1]) * (1 if axe != "y" else 2)) ** 2 + (z - c[2]) ** 2 <= r * r + .1: b(x, y, z, f"oak_wood[axis={axe}]")
    tronc((AX, 1, AZ), (AX + .6, 6, AZ + .3), 1.55, 1.25); tronc((AX + .6, 6, AZ + .3), (AX - .3, 12, AZ - .4), 1.25, .9)
    for a in (.3, 1.5, 2.7, 3.9, 5.2):
        tronc((AX + 1.3 * math.cos(a), 2.6, AZ + 1.3 * math.sin(a)), (AX + 3.6 * math.cos(a), 1.2, AZ + 3.6 * math.sin(a)), .75, .4)
    boules = [((AX - .3, 15, AZ - .4), 4.3)]
    for a, y0, l, m, r in ((.2, 7, 6.2, 11.5, 3.5), (1.5, 8, 5.6, 12.5, 3.3), (2.7, 6.5, 6.0, 10.5, 3.3), (3.9, 8.5, 5.4, 13, 3.4), (5.1, 7.5, 6.0, 12, 3.4)):
        fin = (AX + l * math.cos(a), m, AZ + l * math.sin(a)); tronc((AX + .4, y0, AZ), fin, .8, .45); boules.append((fin, r))
    F = {}
    for (cx, cy, cz), r in boules:
        for x in range(int(cx - r) - 2, int(cx + r) + 3):
            for y in range(int(cy - r) - 1, int(cy + r) + 2):
                for z in range(int(cz - r) - 2, int(cz + r) + 3):
                    d = math.sqrt((x - cx) ** 2 + ((y - cy) * 1.45) ** 2 + (z - cz) ** 2)
                    if d <= r + h.uniform(-.55, .35) and (x, y, z) not in B:
                        F[x, y, z] = h.choices(["oak_leaves", "flowering_azalea_leaves", "azalea_leaves"], [76, 9, 15])[0]
    for (x, y, z), v in F.items(): b(x, y, z, v + "[distance=1,persistent=true,waterlogged=false]")
    pend = [(x, y, z) for (x, y, z) in F if (x, y - 1, z) not in B]; h.shuffle(pend)
    for i, (x, y, z) in enumerate(p for p in pend if p[1] > 7 and math.hypot(p[0] - AX, p[2] - AZ) > 3):
        if i < 5:
            b(x, y - 1, z, "iron_chain[axis=y,waterlogged=false]"); b(x, y - 2, z, "lantern[hanging=true,waterlogged=false]")

    # ---- la mare
    for x in range(3, 13):
        for z in range(-13, -4):
            d = math.hypot((x - 7.5) / 1.15, z + 9)
            if d < 3.2: b(x, 0, z, "water"); b(x, -1, z, "water" if d < 2 else "clay"); b(x, -2, z, "clay"); b(x, -3, z, "stone"); sol[x, z] = None
            elif d < 4.1 and sol.get((x, z)) is not None: b(x, 0, z, h.choice(["sand", "sand", "grass_block", "gravel"]))
    for x, z in ((6, -9), (9, -10), (8, -7)): b(x, 1, z, "lily_pad")
    for x, z in ((4, -11), (11, -7), (4, -7)):
        if sol.get((x, z)) is not None and B.get((x, 0, z)) in ("sand", "grass_block"):
            pass

    # ---- le générateur : une niche de pierre taillée, trois cases qui se remplissent
    gx, gz = 10, 5; cases = [(gx, y, gz + k) for k in (-1, 0, 1) for y in (1,)] + []
    for x in range(gx - 2, gx + 3):
        for z in range(gz - 3, gz + 4):
            if (x, z) in sol: b(x, 0, z, "stone_bricks" if (x + z) % 3 else "mossy_stone_bricks"); sol[x, z] = None
            for y in range(-3, 0): B.setdefault((x, y, z), "stone")
            B.setdefault((x, 0, z), "stone_bricks")
    for z in range(gz - 2, gz + 3):
        for y in range(1, 5): b(gx + 1, y, z, "deepslate_tiles" if y < 4 else "polished_deepslate")
    for z in (gz - 2, gz + 2):
        for y in range(1, 4): b(gx, y, z, "polished_deepslate" if y != 2 else "chiseled_deepslate")
        b(gx, 4, z, "deepslate_brick_slab[type=bottom,waterlogged=false]"); b(gx + 1, 5, z, "lantern[hanging=false,waterlogged=false]")
        b(gx - 1, 1, z, "deepslate_brick_wall[east=low,north=none,south=none,up=true,waterlogged=false,west=none]"); b(gx - 1, 2, z, "lantern[hanging=false,waterlogged=false]")
    for z in range(gz - 1, gz + 2):
        b(gx, 3, z, "shroomlight"); b(gx, 4, z, "polished_deepslate"); b(gx, 0, z, "polished_deepslate")
        b(gx + 1, 1, z, "deepslate_tiles"); b(gx, 5, z, "deepslate_brick_slab[type=bottom,waterlogged=false]"); b(gx + 1, 5, z, "deepslate_brick_slab[type=bottom,waterlogged=false]")
        b(gx, 1, z, "stone"); b(gx, 2, z, "air")
    cases = [(gx, 1, gz - 1), (gx, 1, gz), (gx, 1, gz + 1)]

    # ---- l'allée, l'arrivée, le coffre, les fleurs, la lumière
    for i in range(60):
        t = i / 59; x, z = -1 + 8.5 * t, 13 - 8 * t ** 1.3
        for dx in (0, 1):
            for dz in (0, 1):
                p = (round(x) + dx, round(z) + dz)
                if sol.get(p) == 0: b(p[0], 0, p[1], h.choice(["dirt_path", "dirt_path", "gravel", "coarse_dirt"])); sol[p] = None
    coffre = (-3, 1, 1)
    b(*coffre, "chest[facing=south,type=single,waterlogged=false]"); sol[-3, 1] = None
    for x, z in ((-4, 12), (3, 15), (-13, 3), (1, -14), (13, -2)):
        if sol.get((x, z)) == 0: b(x, 1, z, "spruce_fence"); b(x, 2, z, "lantern[hanging=false,waterlogged=false]"); sol[x, z] = None
    for (x, z), y in sorted(sol.items(), key=str):
        if y is None or (x, y + 1, z) in B or B.get((x, y, z)) != "grass_block" or math.hypot(x, z - 11) < 2.5: continue
        r = h.random()
        if r < .20: b(x, y + 1, z, "short_grass")
        elif r < .27: b(x, y + 1, z, h.choice(["poppy", "dandelion", "cornflower", "oxeye_daisy", "azure_bluet", "allium", "pink_tulip"]))
        elif r < .285: b(x, y + 1, z, "azalea")
    arrivee = (0, 1, 11)
    return B, cases, coffre, arrivee
if __name__ == "__main__":
    B, c, k, a = construire(); print(len(B), c, k, a, min(p[1] for p in B), max(p[1] for p in B), min(p[0] for p in B), max(p[0] for p in B), min(p[2] for p in B), max(p[2] for p in B))
    from PIL import Image, ImageDraw
    C = dict(grass_block="#6fae45", dirt="#86603f", rooted="#86603f", stone="#8b8b8b", andesite="#85878a", tuff="#6c6e66", cobble="#7a7a7a", mossy="#6e7a58", coal="#555", water="#3b6fd6", clay="#9da4b0", sand="#dccf9a", gravel="#8a8480", oak_wood="#6a5233", oak_leaves="#4c8a30", flowering="#c07ac0", azalea="#6a9a3c", deepslate="#4a4a50", polished_deep="#55555c", chiseled="#5c5c64", shroomlight="#f7a050", lantern="#ffcf60", chest="#b27a30", spruce="#6b4a2a", dirt_path="#a58a52", coarse="#775539", lily="#3f8a30", poppy="#e03030", dandelion="#f0d020", cornflower="#5070f0", oxeye="#fff", azure="#fff", allium="#b070e0", pink="#f0a0c0", short_grass="#7cbd4a", cave="#5a8a2a", iron_chain="#444", pointed="#8a7060", dripstone="#8a7060")
    def col(v):
        k = max((q for q in C if v.startswith(q)), key=len, default=None); c = C.get(k, "#f0f"); c = c if len(c) == 7 else "#" + "".join(x * 2 for x in c[1:]); return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
    ims = []
    for rot in (0, 1):
        im = Image.new("RGB", (760, 800), "#a8d0f0"); d = ImageDraw.Draw(im); s = 7
        P = [((x, y, z) if rot == 0 else (-x, y, -z), v) for (x, y, z), v in B.items() if v != "air"]
        for (x, y, z), v in sorted(P, key=lambda p: p[0][0] + p[0][1] + p[0][2]):
            px, py = 380 + (x - z) * s, 330 + (x + z) * s / 2 - y * s * 1.1; c = col(v); f = lambda k: tuple(int(q * k) for q in c)
            d.polygon([(px, py - s), (px + s, py - s / 2), (px, py), (px - s, py - s / 2)], fill=c); d.polygon([(px - s, py - s / 2), (px, py), (px, py + s * 1.1), (px - s, py + s * .6)], fill=f(.8)); d.polygon([(px + s, py - s / 2), (px, py), (px, py + s * 1.1), (px + s, py + s * .6)], fill=f(.62))
        ims.append(im)
    o = Image.new("RGB", (1520, 800)); o.paste(ims[0], (0, 0)); o.paste(ims[1], (760, 0)); o.save("/home/user/iles/ile.png")
