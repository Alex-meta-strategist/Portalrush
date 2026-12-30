"""La maquette d'une île : son vrai terrain, réduit à une quarantaine de petits cubes de large.

Elle est refaite toute seule quand l'île change sur GitHub. Trois étapes : lire le monde, réduire, écrire un modèle
d'objet (des boîtes de couleur unie) que le portail affiche en grand.
"""
import json, re, struct, zlib
from collections import Counter
from pathlib import Path

CASES = 44            # nombre de cubes sur le plus grand côté
AIR = 0

# Peu de couleurs, une par matière : c'est ce qui rend la maquette lisible de loin.
COULEURS = {
    "herbe": "7DB24A", "mousse": "5F8F33", "terre": "8A6242", "pierre": "9A9C9A", "roche": "6E7176", "sombre": "4A4C55", "clair": "CFD0C8",
    "taille": "B4B4AC", "quartz": "F1ECE2", "bois": "7A5836", "planche": "B58E56", "feuille": "4E8238", "rose": "F19BC4", "magenta": "D65AA8",
    "rouge": "C23B3B", "cuivre": "58A98B", "cristal": "A678E2", "lueur": "FFE9A8", "eau": "4F8FE0", "cyan": "2BA3AE", "azur": "62C3EA",
    "slime": "86DB74", "neige": "F6FAFB", "sable": "DCCB95", "vert": "6A9A3C", "noir": "2C2A33", "jaune": "F0C33C", "orange": "E8853A",
    "violet": "8A4FC0", "bleu": "4457B8", "brun": "7A5033"}
# Premier motif trouvé dans le nom du bloc. Les plantes basses et ce qui ne se voit pas sont ignorés.
IGNORES = re.compile(r"^(air|cave_air|void_air|barrier|light|structure_void)$|short_|tall_|fern|^dead_bush|flower_|vine|torch|rail|button|"
                     r"pressure_plate|_sign|sapling|tulip|dandelion|poppy|glass|lantern$|chain|fence|_bars|wildflowers|leaf_litter|chest|banner")
FAMILLES = [(re.compile(m), f) for m, f in [
    ("sea_lantern|froglight|glowstone|shroomlight", "lueur"), ("slime", "slime"), ("water|ice", "eau"), ("snow|bone_block", "neige"),
    ("amethyst", "cristal"), ("copper", "cuivre"), ("cherry_leaves|flowering_azalea|pink_|rose_bush", "rose"), ("magenta_", "magenta"),
    ("leaves", "feuille"), ("light_blue_", "azur"), ("cyan_", "cyan"), ("green_|lime_", "vert"), ("red_|mangrove", "rouge"), ("yellow_", "jaune"),
    ("orange_", "orange"), ("purple_|purpur", "violet"), ("blue_", "bleu"), ("brown_", "brun"), ("white_|quartz|calcite", "quartz"), ("black_", "noir"),
    ("moss_block|mossy", "mousse"), ("grass_block", "herbe"), ("dirt|podzol|mud|farmland|path", "terre"), ("sand", "sable"),
    ("planks|stairs$|slab$", "planche"), ("_wood|_log|_stem", "bois"),
    ("polished_blackstone|deepslate_|chiseled_deepslate|obsidian", "sombre"), ("deepslate|basalt|blackstone|tuff$", "roche"),
    ("tuff_|polished_|_bricks|smooth_stone|chiseled", "taille"), ("diorite|dead_brain", "clair"), ("", "pierre")]]
NOMS = [""] + list(COULEURS)
NUMERO = {n: i for i, n in enumerate(NOMS)}
TERRAIN = {NUMERO[n] for n in ("herbe", "mousse", "terre", "pierre", "roche", "clair")}


def famille(bloc):
    bloc = bloc.split(":")[-1]
    if IGNORES.search(bloc): return AIR
    return NUMERO[next(f for m, f in FAMILLES if m.search(bloc))]


# ------------------------------------------------------------------------------------------ lire le monde
def nbt(b):
    """Lecture d'un NBT entier (sans nom de type, tout en Python)."""
    i, u = 0, struct.unpack_from
    simple = {1: (">b", 1), 2: (">h", 2), 3: (">i", 4), 4: (">q", 8), 5: (">f", 4), 6: (">d", 8)}

    def texte():
        nonlocal i
        n = u(">H", b, i)[0]; i += 2 + n
        return b[i - n:i].decode("utf-8", "replace")

    def valeur(t):
        nonlocal i
        if t in simple:
            f, n = simple[t]; i += n
            return u(f, b, i - n)[0]
        if t == 8: return texte()
        if t == 10:
            d = {}
            while True:
                k = b[i]; i += 1
                if not k: return d
                n = texte(); d[n] = valeur(k)
        if t == 9:
            k, n = b[i], u(">i", b, i + 1)[0]; i += 5
            return [valeur(k) for _ in range(n)]
        n = u(">i", b, i)[0]; i += 4
        c, z = {7: ("b", 1), 11: ("i", 4), 12: ("q", 8)}[t]
        i += n * z
        return u(f">{n}{c}", b, i - n * z)
    i = 1; texte()
    return valeur(10)


def nom_bloc(e):
    return e if isinstance(e, str) else e.get("Name") or e.get("id") or e.get("") or "air"


def deplier(b):
    if b[:2] == b"\x1f\x8b": return zlib.decompress(b, 31)
    return zlib.decompress(b) if b[:1] == b"\x78" else b


def lire_monde(regions):
    """{(x, y, z): matière}, un bloc sur deux dans chaque direction (coordonnées divisées par 2)."""
    lieu = {}
    for fichier in sorted(Path(regions).glob("r.*.mca")):
        r = fichier.read_bytes()
        if len(r) < 8192: continue
        for k in range(1024):
            o = struct.unpack_from(">I", r, 4 * k)[0] >> 8
            if not o: continue
            n = struct.unpack_from(">I", r, o * 4096)[0]
            chunk = nbt(deplier(r[o * 4096 + 5:o * 4096 + 4 + n]))
            cx, cz = chunk["xPos"] * 8, chunk["zPos"] * 8
            for s in chunk.get("sections", []):
                etats = s.get("block_states") or {}
                pal = [famille(nom_bloc(e)) for e in etats.get("palette", [])]
                if not any(pal): continue
                cy, d = s["Y"] * 8, etats.get("data")
                if not d:
                    for y in range(8):
                        for z in range(8):
                            for x in range(8): lieu[cx + x, cy + y, cz + z] = pal[0]
                    continue
                bits = max(4, (len(pal) - 1).bit_length()); par, masque = 64 // bits, (1 << bits) - 1
                for y in range(8):
                    for z in range(8):
                        base = y * 512 + z * 32
                        for x in range(8):      # le bloc du dessus d'abord : l'herbe plutôt que la terre
                            q, m = divmod(base + 256 + 2 * x, par)
                            c = pal[d[q] >> m * bits & masque]
                            if not c:
                                q, m = divmod(base + 2 * x, par)
                                c = pal[d[q] >> m * bits & masque]
                            if c: lieu[cx + x, cy + y, cz + z] = c
    return lieu


def ajouter_batiments(lieu, dossier):
    """Les bâtiments que l'île pose elle-même au premier lancement (« place template »)."""
    for f in Path(dossier).glob("datapacks/*/data/*/function/**/*.mcfunction"):
        for espace, nom, x, y, z in re.findall(r"^place template (\w+):(\S+) (-?\d+) (-?\d+) (-?\d+)\s*$", f.read_text(encoding="utf-8"), re.M):
            s = f
            while s.name != "data": s = s.parent
            s = s / espace / "structure" / f"{nom}.nbt"
            if not s.exists(): continue
            d = nbt(deplier(s.read_bytes()))
            pal = [famille(nom_bloc(e)) for e in d["palette"]]
            for b in d["blocks"]:
                c, p = pal[b["state"]], [int(o) + q for o, q in zip((x, y, z), b["pos"])]
                if c and not any(v & 1 for v in p): lieu[tuple(v >> 1 for v in p)] = c


# ------------------------------------------------------------------------------------------ réduire
def reduire(lieu, coupe):
    """{(x, y, z): matière} en petits cubes, posés autour du milieu."""
    bornes = [(min(p[a] for p in lieu), max(p[a] for p in lieu) + 1) for a in range(3)]
    pas = max(2, -(-max(b - a for a, b in bornes) // CASES))
    milieu = [(a + b) / 2 for a, b in bornes]
    decal = [int(m) % pas - pas // 2 for m in milieu]
    tout, dessus = {}, {}
    for (x, y, z), c in lieu.items():
        k = ((x - decal[0]) // pas, (y - decal[1]) // pas, (z - decal[2]) // pas)
        tout.setdefault(k, Counter())[c] += 1
        if (x, y + 1, z) not in lieu: dessus.setdefault(k, Counter())[c] += 1
    plein, cubes = pas ** 3, {}
    for k, n in tout.items():
        if sum(n.values()) < plein * .38: continue
        d = dessus.get(k)
        cubes[k] = (d if d and sum(d.values()) >= pas * pas * .35 else n).most_common(1)[0][0]
    m = [round((a + b) / 2 / pas) for a, b in bornes]
    if coupe:       # on enlève un quart : l'aventure est à l'intérieur
        cubes = {p: c for p, c in cubes.items() if not (p[0] >= m[0] and p[2] >= m[2])}
    return nettoyer({(x - m[0], y - m[1], z - m[2]): c for (x, y, z), c in cubes.items()})


def nettoyer(cubes):
    # les miettes qui flottent
    reste, garde = set(cubes), {}
    while reste:
        pile, bloc = [reste.pop()], []
        while pile:
            x, y, z = p = pile.pop(); bloc.append(p)
            for q in ((x+1,y,z),(x-1,y,z),(x,y+1,z),(x,y-1,z),(x,y,z+1),(x,y,z-1)):
                if q in reste: reste.remove(q); pile.append(q)
        if len(bloc) > 5: garde.update((p, cubes[p]) for p in bloc)
    # de grandes taches plutôt que du bruit : un cube de terrain presque seul prend la couleur de ses voisins
    for _ in range(2):
        r = dict(garde)
        for (x, y, z), c in garde.items():
            if c not in TERRAIN or (x, y + 1, z) in garde: continue
            v = Counter(garde[q] for a in (-1, 0, 1) for b in (-1, 0, 1) for h in (-1, 0, 1)
                        if (a or b) and (q := (x + a, y + h, z + b)) in garde and (x + a, y + h + 1, z + b) not in garde)
            t = [(n, k) for k, n in v.items() if k in TERRAIN]
            if t and v[c] <= 2 and max(t)[0] >= 4: r[x, y, z] = max(t)[1]
        garde = r
    return garde


# ------------------------------------------------------------------------------------------ boîtes
COTES = {"east": (1, 0, 0), "west": (-1, 0, 0), "up": (0, 1, 0), "down": (0, -1, 0), "south": (0, 0, 1), "north": (0, 0, -1)}


def boites(cubes):
    """Le moins de boîtes possible. Un cube caché peut entrer dans n'importe laquelle."""
    vus = {p for p in cubes if any((p[0] + a, p[1] + b, p[2] + c) not in cubes for a, b, c in COTES.values())}
    r, faits = [], set()
    for p in sorted(vus, key=lambda p: (-p[1], p[2], p[0])):
        if p in faits: continue
        c, (x, y, z) = cubes[p], p
        bon = lambda q: q in cubes and q not in faits and (cubes[q] == c or q not in vus)
        def rang(x0, x1, yy, zz): return all(bon((i, yy, zz)) for i in range(x0, x1))
        x1, z1, y0 = x + 1, z + 1, y
        while bon((x1, y, z)): x1 += 1
        while rang(x, x1, y, z1): z1 += 1
        while all(rang(x, x1, y0 - 1, j) for j in range(z, z1)): y0 -= 1
        # inutile de garder les bords faits seulement de cubes cachés
        while y0 < y and not any((i, y0, j) in vus for i in range(x, x1) for j in range(z, z1)): y0 += 1
        for i in range(x, x1):
            for h in range(y0, y + 1):
                for j in range(z, z1): faits.add((i, h, j))
        r.append(((x, y0, z), (x1, y + 1, z1), c))
    return r


def modele(cubes, ouverte):
    """Le modèle d'objet, centré, qui tient dans 48 unités (3 blocs) sur son plus grand côté."""
    grand = max(max(p[a] for p in cubes) - min(p[a] for p in cubes) + 1 for a in range(3))
    mi = [(max(p[a] for p in cubes) + min(p[a] for p in cubes) + 1) / 2 for a in range(3)]
    u = 48 / grand
    pose = lambda p: [round(min(32, max(-16, 8 + (p[a] - mi[a]) * u)), 3) for a in range(3)]
    elements = []
    for a, b, c in boites(cubes):
        faces = {}
        for nom, (dx, dy, dz) in COTES.items():
            xs = [b[0] - 1] if dx > 0 else [a[0]] if dx < 0 else range(a[0], b[0])
            ys = [b[1] - 1] if dy > 0 else [a[1]] if dy < 0 else range(a[1], b[1])
            zs = [b[2] - 1] if dz > 0 else [a[2]] if dz < 0 else range(a[2], b[2])
            if any((i + dx, h + dy, j + dz) not in cubes for i in xs for h in ys for j in zs):
                n = c + 32 if ouverte and not dy else c         # le jeu assombrit les côtés : on les éclaircit pour voir l'intérieur
                x, y = n % 8 * 2 + .5, n // 8 * 2 + .5
                faces[nom] = {"uv": [x, y, x + 1, y + 1], "texture": "#c"}
        if faces: elements.append({"from": pose(a), "to": pose(b), "faces": faces})
    return {"textures": {"c": "donjons:item/maquettes", "particle": "donjons:item/maquettes"}, "elements": elements}


def png(largeur, hauteur, pixel):
    lignes = b"".join(b"\0" + b"".join(bytes(pixel(x, y)) for x in range(largeur)) for y in range(hauteur))
    m = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    return b"\x89PNG\r\n\x1a\n" + m(b"IHDR", struct.pack(">IIBBBBB", largeur, hauteur, 8, 6, 0, 0, 0)) + m(b"IDAT", zlib.compress(lignes, 9)) + m(b"IEND", b"")


def palette():
    """Une seule texture de 128 x 128 : un carré de 16 par matière, pour rester net de loin. En bas, les mêmes en plus clair."""
    c = [bytes.fromhex(COULEURS[n]) if n else b"\0\0\0" for n in NOMS]
    c += [b"\0\0\0"] * (32 - len(c))
    c += [bytes(int(v + (255 - v) * .3) for v in k) for k in c]
    return png(128, 128, lambda x, y: (*c[y // 16 * 8 + x // 16], 255))


def cubes_de(dossier):
    dossier = Path(dossier)
    regions = next(iter(sorted((dossier / "monde").glob("**/overworld/region"))), dossier / "monde" / "region")
    lieu = lire_monde(regions)
    ajouter_batiments(lieu, dossier)
    haut = max(p[1] for p in lieu) - min(p[1] for p in lieu)
    large = max(p[0] for p in lieu) - min(p[0] for p in lieu)
    return reduire(lieu, haut > large)


def dessinee(dossier, ile):
    """Les cubes d'une maquette dessinée par l'île (assets/<ile>/maquette.json dans son pack de textures), ou None."""
    for f in Path(dossier).glob(f"resourcepacks/*/assets/{ile}/maquette.json"):
        return {(x, y, z): NUMERO[c] for x, y, z, c in json.loads(f.read_text(encoding="utf-8"))["cubes"]}


def toutes(dossiers):
    """{chemin dans le pack de textures: octets}, et {île: (ouverte, largeur)} : la place qu'elle prend en tournant, pour un plus grand côté de 3 blocs."""
    r, mesures = {"assets/donjons/textures/item/maquettes.png": palette()}, {}
    for i, d in dossiers.items():
        coupe = dessinee(d, i)
        c = coupe or cubes_de(d)
        x, y, z = (max(p[a] for p in c) - min(p[a] for p in c) + 1 for a in range(3))
        mx, mz = (max(p[a] for p in c) + min(p[a] for p in c) for a in (0, 2))
        rayon = max(((2 * p[0] - mx) ** 2 + (2 * p[2] - mz) ** 2) ** .5 / 2 + .7 for p in c)
        mesures[i] = (bool(coupe) or y > max(x, z), 6 * rayon / max(x, y, z))
        r[f"assets/donjons/models/item/maquette_{i}.json"] = json.dumps(modele(c, mesures[i][0]), separators=(",", ":")).encode()
        r[f"assets/donjons/items/maquette/{i}.json"] = json.dumps({"model": {"type": "minecraft:model", "model": f"donjons:item/maquette_{i}"}}).encode()
    return r, mesures
