"""La fosse inondée (bleu) : l'eau monte jusqu'au bord du gradin blanc."""
from collections import deque
from monde2 import *
B = (-419, -317, -106, -43); S = 244
def batir(m):
    libre = lambda x, y, z: not plein(m.lire(x, y, z)); eau = {}; f = deque(); fuite = []
    for x in range(B[0], B[1]):
        for z in range(B[2], B[3]):
            if plein(m.lire(x, 241, z)) and libre(x, 242, z) and libre(x, 243, z) and base(m.lire(x, 241, z)) in ("stone", "andesite", "polished_andesite") and libre(x, 246, z): f.append((x, 242, z)); eau[x, 242, z] = 1
    while f:
        x, y, z = f.popleft()
        for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1), (0, 1, 0), (0, -1, 0)):
            p = (x + a, y + b, z + c)
            if p in eau or p[1] > S: continue
            if not (B[0] <= p[0] < B[1] and B[2] <= p[2] < B[3]) or p[1] < 230: fuite.append(p); continue
            if libre(*p): eau[p] = 1; f.append(p)
    for p in eau:
        b = m.lire(*p); n = base(b)
        if n in VIDE or n in ("short_grass",): m.mettre(*p, "water[level=0]")
        elif "waterlogged" in b or n.endswith(("_stairs", "_slab", "_fence", "lantern", "rail", "chain")): m.mettre(*p, avec(b, waterlogged=True))
    m.eau = eau; surf = {(x, z) for x, y, z in eau if y == S and base(m.lire(x, y, z)) == "water"}; fond = {(x, z): min(y for y in range(236, S + 1) if (x, y, z) in eau) for x, z in surf}
    rnd = random.Random(4); L = sorted(surf)
    for x, z in L:                                                         # herbes, nénuphars, vase, lueurs
        y = fond[x, z]; a = hz(x, z, 1)
        if plein(m.lire(x, y - 1, z)) and base(m.lire(x, y, z)) == "water":
            if hz(x, z, 2) > .72: m.mettre(x, y - 1, z, ("coarse_dirt", "clay", "mud", "moss_block")[int(4 * hz(x, z, 3))])
            if a > .86: m.mettre(x, y, z, "seagrass")
            elif a > .835: m.mettre(x, y, z, "sea_pickle[pickles=4,waterlogged=true]")
        if m.vide(x, S + 1, z) and bruit(x, z, 4, 3) > .62 and hz(x, z, 9) > .5: m.mettre(x, S + 1, z, "lily_pad")
    # un ponton, une barque, une pompe à moitié noyée
    def large(x, z, r): return all((x + a, z + b) in surf for a in range(-r, r + 1) for b in range(-r, r + 1))
    zones = [p for p in L if large(*p, 3)]; m.reperes["eau"] = (len(eau), fuite[:5], zones[len(zones) // 2] if zones else None)
    if not zones: return
    px, pz = max(zones, key=lambda p: (sum(large(p[0] + a, p[1] + b, 2) for a in range(-6, 7, 3) for b in range(-6, 7, 3)), p))
    for q in range(-3, 4):
        for b in (-1, 0, 1): m.mettre(px + q, S + 1, pz + b, "spruce_slab[type=bottom,waterlogged=false]" if abs(q) < 3 or b == 0 else "air") if m.vide(px + q, S + 1, pz + b) or base(m.lire(px + q, S + 1, pz + b)) == "lily_pad" else None
    for a, b in ((-3, -1), (3, 1), (-3, 1), (3, -1)):                       # le radeau : planches et mât
        m.mettre(px + a, S + 1, pz + b, "barrel[facing=up,open=false]" if (a, b) != (3, 1) else "spruce_planks")
    for q in range(1, 6): m.mettre(px, S + q, pz, "stripped_spruce_log[axis=y]")
    for a in range(-2, 3): m.mettre(px + a, S + 5, pz - 1, "stripped_spruce_log[axis=x]"); [m.mettre(px + a, S + q, pz - 1, "white_wool" if a % 2 else "orange_wool") for q in (3, 4)]
    m.mettre(px, S + 6, pz, "lantern[hanging=false,waterlogged=false]")
    for tx, tz in [p for p in L if large(*p, 2) and math.dist(p, (px, pz)) > 14][5::max(1, len(L) // 5)][:2]:
        y = fond[tx, tz]                                                    # vieille pompe : pylône et tuyau de cuivre
        for a in (-1, 1):
            for b in (-1, 1):
                for v in range(y, S + 5): m.mettre(tx + a, v, tz + b, "stripped_spruce_log[axis=y]")
        for a in range(-1, 2):
            for b in range(-1, 2): m.mettre(tx + a, S + 5, tz + b, "spruce_planks")
        for v in range(y, S + 8): m.mettre(tx, v, tz, "waxed_cut_copper" if v % 3 else "waxed_oxidized_cut_copper")
        m.mettre(tx + 1, S + 6, tz, "lantern[hanging=false,waterlogged=false]"); m.reperes["pompe"] = (tx, S, tz)
