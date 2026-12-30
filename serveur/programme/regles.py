"""Les règles des donjons, écrites en commandes Minecraft : portails, copies, retour, groupes, affichage.

Tout part de donjons:tick, une fois par tick.
Rien ici ne cherche un joueur ou un monstre dans tout le serveur (@a, @e sans distance) : Horizon garderait alors
ouvertes toutes les copies, même vides, et le programme ne pourrait plus les effacer.
"""
import hashlib, json, math, re
import decors as scenes, leger

ICI = " with storage donjons:ici c"

# --- apparence des portails : cadre, détails, lumière, sol ; la couleur sert à l'affichage et aux particules
STYLES = {
    "pierrame":    dict(cadre="polished_deepslate", detail="chiseled_deepslate", lumiere="shroomlight", sol="deepslate_tiles", base="deepslate", couleur="F9AA0", rgb="1.0,0.62,0.15", nom_haut=14.4),
    "golems":      dict(cadre="mossy_stone_bricks", detail="chiseled_stone_bricks", lumiere="sea_lantern", sol="stone_bricks", base="stone", couleur="51DAD", rgb="0.25,0.85,0.80"),
    "rosepine":    dict(cadre="quartz_bricks", detail="chiseled_quartz_block", lumiere="pearlescent_froglight", sol="moss_block", base="calcite", couleur="F982B", rgb="1.0,0.45,0.70"),
    "gloutonnoir": dict(cadre="prismarine_bricks", detail="dark_prismarine", lumiere="verdant_froglight", sol="prismarine", base="light_blue_terracotta", couleur="69BAF", rgb="0.35,0.70,1.0"),
    "malenuit":    dict(cadre="polished_blackstone_bricks", detail="chiseled_polished_blackstone", lumiere="shroomlight", sol="red_nether_bricks", base="deepslate", couleur="D8283", rgb="0.85,0.10,0.18"),
    "clignombre":  dict(cadre="polished_blackstone_bricks", detail="chiseled_polished_blackstone", lumiere="crying_obsidian", sol="polished_blackstone", base="deepslate", couleur="B88DF", rgb="0.72,0.55,1.0", maquette="coupe"),
    "termitaille": dict(cadre="cut_sandstone", detail="chiseled_sandstone", lumiere="ochre_froglight", sol="smooth_sandstone", base="sandstone", couleur="FB85C", rgb="1.0,0.62,0.25", maquette="coupe"),
    "couveciel":   dict(cadre="stripped_jungle_wood", detail="bone_block", lumiere="ochre_froglight", sol="moss_block", base="jungle_wood", couleur="6FC05", rgb="0.45,0.85,0.35"),
}
DEFAUT = dict(cadre="polished_blackstone_bricks", detail="chiseled_polished_blackstone", lumiere="glowstone", sol="polished_blackstone", base="blackstone", couleur="A9AAF", rgb="0.7,0.6,1.0")


# Où arrive, sur la map, celui qui finit le donjon par la sortie du chef : x y z, puis le regard. Sans ligne ici : devant le portail de l'île.
MORTS = 2           # à la 2e mort dans un donjon, le joueur est expulsé devant le portail
ARRIVEES = {"gloutonnoir": "-104.084 253 94.3 0 0"}      # la grotte au pied de la falaise, tourné vers l'ouverture
ARRIVEES["clignombre"] = "86.297 251 -131.552 177.1 2.7"   # le bout du tunnel débouche ici (coordonnées choisies par le créateur)
# Sortie au bout d'un tunnel, à la place du portail de retour : la boîte à traverser (x y z, dx dy dz). L'île fournit <ile>:monstres/sortie/ouvrir.
SORTIES = {"clignombre": ("141 44 -114", "dx=6,dy=14,dz=16")}


def style(ile): return STYLES.get(ile, DEFAUT)


# --- l'affichage en haut à gauche -------------------------------------------------------------------------------
# Une barre de boss invisible par joueur. Son titre est déplacé par le pack de textures (assets/minecraft/shaders/
# core/text.vsh), qui reconnaît les couleurs dont les trois canaux finissent par 1, 2 et 4 + numéro de ligne.
# Chaque texte est suivi du même texte dans la police donjons:recul, de largeur négative : le titre a donc toujours
# une largeur nulle, et la ligne suivante repart du bord gauche.
def teinte(hexa, ligne):
    r, g, b = (int(hexa[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02X%02X%02X" % (r & 0xF8 | 1, g & 0xF8 | 2, b & 0xF8 | 4 | ligne)


def ombre(ligne): return (0xFF111214 + ligne) - (1 << 32)


def bout(contenu, ligne, couleur, police="hud"):
    s = f'{contenu},font:"donjons:{police}",color:"{couleur}",shadow_color:{ombre(ligne)}'
    return "{" + s + "}"


# caractères à nous dans la police donjons:hud : espace de 2 pixels, coeur
def signes(s): return s.replace("{R}", "\uE000").replace("{C}", "\uE001")


def ligne_hud(n, present):
    """Une ligne : pseudo, coeur, vie, île où il se trouve."""
    blanc, gris = teinte("FFFFFF", n), teinte("9AA0A8", n)
    if present:
        morceaux = [
            ('text:"$(n%d)"' % n, blanc), ('text:" {C}{R}"', teinte("FF5555", n)),
            ('score:{name:"$(n%d)",objective:"donjons.vie"}' % n, blanc), ('text:" $(l%d)"' % n, "#$(c%d)%d" % (n, 4 + n))]
    else:
        morceaux = [('text:"$(n%d)"' % n, gris), ('text:" absent"', gris)]
    r = ['{text:"{R}",font:"donjons:hud"}']
    r += [bout(c, n, t) for c, t in morceaux]
    r.append('{text:"{R}",font:"donjons:recul"}')
    r += [bout(c, n, t, "recul") for c, t in morceaux]
    return signes(",".join(r))


def entete():
    c = teinte("FFD75E", 0)
    g = teinte("C8CCD2", 0)
    m = [('text:"Groupe "', c), ('text:"$(taille)/3"', g)]
    return signes(",".join(['{text:"{R}",font:"donjons:hud"}'] + [bout(a, 0, b) for a, b in m] +
                           ['{text:"{R}",font:"donjons:recul"}'] + [bout(a, 0, b, "recul") for a, b in m]))


# --- la forme des portails --------------------------------------------------------------------------------------
LOIN = 30        # tout ce qui habille un portail est à moins de 30 blocs de son pied
FOND_NOM = 0xD0100C12 - (1 << 32)       # le panneau derrière le nom : presque noir, à peine transparent
TOURS = 40       # nombre de pas pour deux tours de maquette


def tour(n, ouverte):
    """La rotation d'une maquette au pas n. Celle qui est ouverte se balance seulement, pour montrer son intérieur."""
    balance = math.sin(4 * math.pi * n / TOURS)
    a = 180 + 9 * balance if ouverte == "coupe" else 135 + 24 * balance if ouverte else 720 / TOURS * n
    return f"[0f,{math.sin(math.radians(a / 2)):.5f}f,0f,{math.cos(math.radians(a / 2)):.5f}f]"


def arche(s):
    """Blocs (u, hauteur, profondeur, bloc) d'un portail de 5 x 8 dans son arche."""
    vide = {(u, v) for u in range(-2, 3) for v in range(8)} - {(-2, 7), (2, 7), (-2, 0), (2, 0)}
    blocs = {}
    for u in range(-4, 5):
        for d in range(-4, 5):
            if u * u + d * d <= 20:
                bord = u * u + d * d > 12
                blocs[u, -1, d] = s["cadre"] if bord else s["sol"]
                for v in range(-5, -1): blocs[u, v, d] = "?" + s["base"]      # seulement s'il n'y a rien dessous
    for (u, v) in vide:
        for du in (-1, 0, 1):
            for dv in (-1, 0, 1):
                c = (u + du, v + dv)
                if c in vide or c[1] < 0: continue
                blocs[c[0], c[1], 0] = s["cadre"]
    for v in range(0, 8):                                  # deux piliers plus épais, en escalier
        for u in (-3, 3):
            for d in (-1, 1):
                if v <= 2: blocs[u, v, d] = s["cadre"]
                elif v == 3: blocs[u, v, d] = s["detail"]
    for u in (-3, 3): blocs[u, 4, 0] = s["lumiere"]; blocs[u, 1, 0] = s["detail"]
    blocs[0, 8, 0] = s["lumiere"]
    for u, v in ((-1, 9), (0, 9), (1, 9), (0, 10)): blocs[u, v, 0] = s["detail"] if (u, v) == (0, 10) else s["cadre"]
    for u in (-4, 4): blocs[u, 0, 0] = s["cadre"]; blocs[u, 1, 0] = s["detail"]
    return vide, blocs


def teinte_nom(ile):
    """La couleur de l'île, éclaircie : le nom du portail doit se lire de loin. Elle finit par F, donc le pack ne la prend pas pour une ligne de l'affichage."""
    c = style(ile)["couleur"] + "F"
    clair = [round(int(c[i:i + 2], 16) * .25 + 255 * .75) for i in (0, 2, 4)]
    return "#%02X%02X%02X" % tuple(v | 7 for v in clair)


def taille_nom(nom):
    """Le nom en grand, sans dépasser 11 blocs de large. Un point de texte fait 1/40 de bloc ; en gras, une lettre en prend 7 au plus."""
    points = sum({"i": 3, "l": 4, "t": 5, " ": 5, "'": 3}.get(c, 7) for c in nom)
    return round(min(6.5, 11 * 40 / points), 1)


def poser_portail(ile, fiche, axe, mesure):
    s = style(ile)
    vide, blocs = arche(s)
    pos = (lambda u, v, d: f"~{u or ''} ~{v or ''} ~{d or ''}") if axe == "x" else (lambda u, v, d: f"~{d or ''} ~{v or ''} ~{u or ''}")
    r = [f"fill {pos(-3, 0, -2)} {pos(3, 7, 2)} minecraft:air", f"fill {pos(-2, 8, 0)} {pos(2, 10, 0)} minecraft:air"]
    defaire = []
    for (u, v, d), b in sorted(blocs.items(), key=lambda x: (x[0][1], x[0])):
        if b[0] == "?":
            r.append(f"fill {pos(u, v, d)} {pos(u, v, d)} minecraft:{b[1:]} replace #minecraft:replaceable")
        else:
            r.append(f"setblock {pos(u, v, d)} minecraft:{b}")
            if v >= 0: defaire.append(f"fill {pos(u, v, d)} {pos(u, v, d)} minecraft:air replace minecraft:{b}")
    boite = "{ox:-2.5,oz:-0.5,dx:4,dz:0}" if axe == "x" else "{ox:-0.5,oz:-2.5,dx:0,dz:4}"
    tags = f'Tags:["donjons.portail.piece","donjons.portail.{ile}"]'
    nom, devise = fiche["nom"], fiche["devise"].replace('"', "'")
    # Dans l'arche : la maquette de l'île, penchée vers celui qui la regarde. Une île toute en hauteur est ouverte sur le devant.
    ouverte, large = mesure
    e, y, penche = (1.9, 4, 14) if ouverte else (round(5.1 / large, 2), 3.4, 38)      # l'ouverture de l'arche fait 5 blocs
    avance, haut_nom, genre = 0, s.get("nom_haut", 12.4), "ouverte" if ouverte else "tourne"
    if s.get("maquette") == "coupe":      # une longue tranche vue de côté : dans l'ouverture de l'arche, à hauteur des yeux (demande du créateur) ; au-dessus, on voit le tunnel
        ouverte = genre = "coupe"; e, y, penche, haut_nom = 1.6, 2.2, 14, 12.9
    r += [
        f"kill @e[tag=donjons.portail.{ile},distance=..{LOIN}]",
        f'summon minecraft:item_display ~ ~{y} ~ {{Tags:["donjons.portail.piece","donjons.portail.{ile}","donjons.maquette","donjons.maquette.{genre}"],billboard:"vertical",view_range:4f,width:6f,height:6f,brightness:{{sky:15,block:15}},transformation:{{translation:[0f,0f,{avance}f],left_rotation:[{math.sin(math.radians(penche / 2)):.4f}f,0f,0f,{math.cos(math.radians(penche / 2)):.4f}f],scale:[{e}f,{e}f,{e}f],right_rotation:{tour(0, ouverte)}}},item:{{id:"minecraft:paper",count:1,components:{{"minecraft:item_model":"donjons:maquette/{ile}"}}}}}}',
        # Le nom : grand, clair, sur un panneau sombre, le nombre de joueurs en petit dessous. Avancé vers celui qui regarde pour qu'aucun mur ne le coupe de biais.
        *[f'summon minecraft:text_display ~ ~{haut_nom} ~ {{{tags},billboard:"center",view_range:5f,background:{FOND_NOM},shadow:1b,line_width:400,brightness:{{sky:15,block:15}},transformation:{{translation:[0f,{monte}f,{max(2.5, 1.7 * avance):.1f}f],left_rotation:[0f,0f,0f,1f],scale:[{g}f,{g}f,{g}f],right_rotation:[0f,0f,0f,1f]}},text:{{text:"{texte}",color:"{teinte}",bold:{gras}}}}}'
          for texte, teinte, gras, g, monte in ((nom, teinte_nom(ile), "true", taille_nom(nom), .9), ("1 à 3 joueurs", "white", "false", 3.4, 0))],
        f'summon minecraft:marker ~ ~ ~ {{Tags:["donjons.portail","donjons.portail.{ile}"],data:{{ile:"{ile}",rgb:[{style(ile)["rgb"]}],b:{boite}}}}}']
    return r, defaire + [f"kill @e[tag=donjons.portail.{ile},distance=..{LOIN}]"]


def bloc_arche(ile, axe):
    """{(dx, dy, dz)} : les blocs qu'un portail remplace, vus depuis son pied."""
    vide, blocs = arche(style(ile))
    c = {(u, v, d) for u in range(-3, 4) for v in range(8) for d in range(-2, 3)} | {(u, v, 0) for u in range(-2, 3) for v in range(8, 11)} | set(blocs)
    return {(d, v, u) for u, v, d in c} if axe == "z" else c


# --- l'île fermée à clé : objet exigé (custom_data), ce qu'on lit devant la porte. La clé n'est pas consommée ; un porteur ouvre pour son groupe.
CLES = {"clignombre": dict(objet="malenuit:cle_videfer", refus=[{"text": "La porte est fermée. ", "color": "gray"}, {"text": "Il faut la Clé de Videfer", "color": "dark_red"}])}


def porte_a_cle(f, ile, cle, colonnes, devant):
    """La porte noire devant le portail d'une île. colonnes : [[(x, y, z, bloc)]], du milieu vers les bords ; elles s'ouvrent et se ferment l'une après l'autre."""
    n, d, garde = len(colonnes), f"donjons:porte/{ile}", f"donjons.cle.{ile}"
    texte = json.dumps(cle["refus"], ensure_ascii=False)
    porteur = " ".join(["execute if items entity @s", "%s", f'*[minecraft:custom_data~{{objet:"{cle["objet"]}"}}] run tag @s add donjons.porteur'])
    f(f"{d}/droit", [
        f"tag @s remove {garde}", "tag @s remove donjons.porteur",
        porteur % "container.*", porteur % "weapon.offhand", porteur % "player.cursor",
        f"execute if entity @s[tag=donjons.porteur] run tag @s add {garde}"])      # la clé, et rien d'autre : ni le mode créatif, ni un billet gardé
    f(f"{d}/par_le_groupe", [
        "# Quelqu'un de mon groupe a la clé sur lui, en ce moment, près de la porte ou déjà dans cette île.",
        "scoreboard players operation #gp donjons.var = @s donjons.groupe",
        "scoreboard players set #ami donjons.var 0",
        "execute as @a[distance=..24,tag=donjons.porteur] if score @s donjons.groupe = #gp donjons.var run scoreboard players set #ami donjons.var 1",
        *[f"execute as @a[scores={{donjons.place=1..}}] if score @s donjons.groupe = #gp donjons.var if score @s donjons.ile = #{ile} donjons.ile if items entity @s {ou} *[minecraft:custom_data~{{objet:\"{cle['objet']}\"}}] run scoreboard players set #ami donjons.var 1" for ou in ("container.*", "weapon.offhand", "player.cursor")],
        f"execute if score #ami donjons.var matches 1 run tag @s add {garde}"])
    xs, zs = [b[0] for c in colonnes for b in c], [b[2] for c in colonnes for b in c]
    y0 = min(b[1] for c in colonnes for b in c)
    boite = lambda x0, x1, z0, z1: f"@a[x={x0},y={y0 - 12},z={z0},dx={x1 - x0},dy=28,dz={z1 - z0},gamemode=!spectator]"
    passage = boite(min(xs) - 1, max(xs) + 1, min(zs), max(zs))      # dans l'encadrement : la porte n'écrase personne
    dx, dz = devant; fond = 36                                        # derrière la porte : on peut toujours ressortir
    ax, bx = (sorted((min(xs), min(xs) - dx * fond)) if dx else (min(xs) - 9, max(xs) + 9)); az, bz = (sorted((min(zs), min(zs) - dz * fond)) if dz else (min(zs) - 9, max(zs) + 9))
    dedans = boite(ax, bx, az, bz)
    f(f"{d}/veiller", [
        "# Cinq fois par seconde, exécutée par le portail quand un joueur est à moins de 40 blocs.",
        f"execute as @a[distance=..40] run function {d}/droit",
        f"execute as @a[distance=..40,tag=!donjons.porteur,scores={{donjons.groupe=1..}}] at @s run function {d}/par_le_groupe",
        "scoreboard players set #vers donjons.var 0",
        f"execute if entity @a[distance=..13,tag={garde}] run scoreboard players set #vers donjons.var {n}",
        f"execute if entity {dedans} run scoreboard players set #vers donjons.var {n}",
        f"execute if score #vers donjons.var matches 0 as @a[distance=..11,gamemode=!spectator] run title @s actionbar {texte}",
        f"execute if score #porte_{ile} donjons.var = #vers donjons.var run return 0",
        f"execute if score #vers donjons.var matches 1.. run return run function {d}/ouvrir",
        f"execute if entity {passage} run return 0",
        f"function {d}/fermer"])
    boites = []
    for col in colonnes:                       # une colonne = une ou deux piles de blocs
        piles = {}
        for x, y, z, b in col: piles.setdefault((x, z), []).append((y, b))
        boites.append(piles)
    son = lambda nom, v, h: "playsound minecraft:%s block @a[distance=..32] ~ ~4 ~ %s %s" % (nom, v, h)
    f(f"{d}/ouvrir", [
        f"execute if score #porte_{ile} donjons.var matches ..0 run {son('block.vault.open_shutter', 2, .5)}",
        f"execute if score #porte_{ile} donjons.var matches ..0 run {son('block.iron_door.open', 2, .5)}",
        f"scoreboard players add #porte_{ile} donjons.var 1", son("block.grindstone.use", .9, .5),
        *[f"execute if score #porte_{ile} donjons.var matches {i} run fill {x} {min(y for y, _ in l)} {z} {x} {max(y for y, _ in l)} {z} minecraft:air" for i, piles in enumerate(boites, 1) for (x, z), l in piles.items()]])
    f(f"{d}/fermer", [
        *[f"execute if score #porte_{ile} donjons.var matches {i} run setblock {x} {y} {z} minecraft:{b}" for i, piles in enumerate(boites, 1) for (x, z), l in piles.items() for y, b in l],
        f"scoreboard players remove #porte_{ile} donjons.var 1", son("block.grindstone.use", .9, .4),
        f"execute if score #porte_{ile} donjons.var matches ..0 run {son('block.iron_door.close', 2, .5)}"])
    f(f"{d}/refus", ["scoreboard players set @s donjons.attente 20", f"title @s actionbar {texte}"])


def repere_au_depart(depart):
    """Le départ d'une île pose aussi le point de réapparition : à sa première mort, le joueur revient ici, sans passer par la map.
    Coordonnées écrites en toutes lettres : juste après le tp, le jeu croit encore le joueur devant le portail, et « ~ ~ ~ » visait la map."""
    r = []
    for l in depart:
        r.append(l)
        if m := re.match(r"tp @s (-?[\d.]+) (-?[\d.]+) (-?[\d.]+)(?: (-?[\d.]+) (-?[\d.]+))?\s*$", l):
            x, y, z = (math.floor(float(v)) for v in m.groups()[:3])
            r.append(f"spawnpoint @s {x} {y} {z} {m[4] or 0} {m[5] or 0}")
    return r


def construire(iles, base, mesures, decors, signatures, places=None):
    """{nom de fonction: [lignes]}. iles : {id: iles.Ile} ; base : point d'apparition de la map."""
    F, ids = {}, list(iles)
    f = F.__setitem__
    vides = ",".join(f"{i}:[]" for i in ids)

    # ------------------------------------------------------------------ chargement et horloge
    f("donjons:charger", [
        *[f"scoreboard objectives add donjons.{o} dummy" for o in
          "var groupe rang ile place serie etat membres vide joueur retard attente tic quart vise vise_id invite invite_fin envoye envoye_fin vu morts derniere".split()],
        "scoreboard objectives add donjons.vie health",
        "scoreboard objectives add donjons.mort deathCount",
        "scoreboard objectives add donjons.quitte minecraft.custom:minecraft.leave_game",
        "scoreboard objectives add portalrush trigger",
        "scoreboard objectives add party_leave trigger",
        "scoreboard objectives add donjons.shift minecraft.custom:minecraft.sneak_time",
        *[f"scoreboard players set #{n} donjons.var {n}" for n in (5, 10, 20, 100, 400)],
        *[f"scoreboard players set #{i} donjons.ile {n}" for n, i in enumerate(ids, 1)],
        "data merge storage donjons:places_1 {pierrame:{x:157,y:299,z:11},golems:{x:189,y:174,z:184},rosepine:{x:-157,y:301,z:-43},gloutonnoir:{x:405,y:240,z:264}}",
        "data merge storage donjons:noms {" + ",".join(f'{i}:"{iles[i].fiche["nom"]}"' for i in ids) + "}",
        "data merge storage donjons:couleurs {" + ",".join(f'{i}:"{style(i)["couleur"]}"' for i in ids) + "}",
        f"execute unless data storage donjons:etat prets run data merge storage donjons:etat {{prets:{{{vides}}},actifs:[],fermes:[],effacer:[]}}",
        "scoreboard players add #vol donjons.var 0", *[f"scoreboard players add #porte_{i} donjons.var 0" for i in CLES], "scoreboard players add #retard donjons.var 0", "scoreboard players add #t moteur.var 0",
        "function donjons:horloge/reprendre",
        "gamerule minecraft:max_command_sequence_length 10000000",
        "forceload add -1 -1 0 0",
        "execute if data storage donjons:portails chantier[0] run schedule function donjons:portail/chantier 3s replace"])

    # Le programme appelle ceci à chaque démarrage : aucune copie n'est ouverte, les anciens billets ne valent plus rien.
    f("donjons:programme/demarrage", [
        "data modify storage donjons:tmp boucle set from storage donjons:etat actifs",
        "execute if data storage donjons:tmp boucle[0] run function donjons:programme/oublier",
        f"data merge storage donjons:etat {{prets:{{{vides}}},actifs:[],fermes:[],effacer:[]}}"])
    f("donjons:programme/oublier", [
        "# Le serveur s'est arrêté pendant un donjon : ses compteurs ne servent plus.",
        "data modify storage donjons:ici c set from storage donjons:tmp boucle[0]",
        "data remove storage donjons:tmp boucle[0]",
        "function donjons:programme/oublier_un" + ICI,
        "execute if data storage donjons:tmp boucle[0] run function donjons:programme/oublier"])
    f("donjons:programme/oublier_un", ["scoreboard players reset #$(ile)_$(k)", "function donjons:ile/$(ile)/oublier" + ICI])

    # Horizon relit chaque ligne à chaque passage : ce qui tourne à chaque tick doit rester très court.
    # Toutes les armes à pouvoir se déclenchent avec le même objet : un seul compteur suffit à savoir que quelqu'un a cliqué.
    clic = f"@a[distance=0..,scores={{{ids[0]}.armes.clic=1..}}]"
    f("donjons:armes/clics", [f"function {i}:armes/clics" for i in ids])
    f("donjons:armes/en_vol", [f"function {i}:armes/en_vol" for i in ids if iles[i].f[f"{i}:armes/en_vol"]])
    monde = 'data modify storage donjons:ici c set value {ile:"monde",k:0}'
    f("donjons:monde/clics", [monde, "function donjons:armes/clics"])
    f("donjons:monde/en_vol", [monde, "function donjons:armes/en_vol"])
    # L'horloge. donjons:h f = [maintenant, maintenant + 1, ...] ; donjons:p v.c = {m<k % 20>: rang du tick dans la seconde de cette copie}
    f("donjons:tick", [
        "scoreboard players add #t moteur.var 1",
        "data remove storage donjons:h f[0]",
        "function donjons:horloge/case",
        "function donjons:horloge/suivant with storage donjons:p v",
        "execute if score #frappe moteur.var matches 1.. run scoreboard players remove #frappe moteur.var 1",
        "execute positioned 0 0 0 run function donjons:monde",
        "data modify storage donjons:tmp boucle set from storage donjons:etat actifs",
        "execute if data storage donjons:tmp boucle[0] run function donjons:place/boucle",
        "execute if score #q20 moteur.var matches 5 if data storage donjons:etat fermes[0] run function donjons:place/fermes"])

    joueurs = "execute as @a[distance=0..] if score @s donjons.rang = #cinq donjons.var at @s run function donjons:joueur/quart"
    f("donjons:horloge/case", [
        "data modify storage donjons:h f append value 0",
        "execute store result storage donjons:h f[-1] int 1 run scoreboard players add #futur donjons.var 1"])
    f("donjons:horloge/suivant", ["function donjons:horloge/$(n)"])
    for n in range(20):
        c = ",".join(f"m{(d - n) % 20}:{d}" for d in (1, 2, 3, 4, 12, 13))
        f(f"donjons:horloge/{n}", [leger.ecrire("", "", *qui.split(), *(((leger.VRAI if v else leger.VRAI.replace("if", "unless", 1)), "success") if v < 2 else (f"run function donjons:n/{v}",)))
                                   for qui, v in (("#q moteur.var", n % 4), ("#q20 moteur.var", n), ("#cinq donjons.var", n % 5))] +
          [f"data modify storage donjons:p v set value {{n:{(n + 1) % 20},c:{{{c}}}}}"])
        f(f"donjons:n/{n}", [f"return {n}"])
    f("donjons:horloge/reprendre", [
        "scoreboard players operation #q20 moteur.var = #t moteur.var",
        "scoreboard players add #q20 moteur.var 1",
        "scoreboard players operation #q20 moteur.var %= #20 donjons.var",
        "data modify storage donjons:p v set value {n:0,c:{}}",
        "execute store result storage donjons:p v.n int 1 run scoreboard players get #q20 moteur.var",
        "data modify storage donjons:h f set value []",
        "scoreboard players operation #futur donjons.var = #t moteur.var",
        "scoreboard players remove #futur donjons.var 1",
        *["function donjons:horloge/case"] * (leger.CASES + 1)])

    # les îles à clé : seulement si la place de leur portail est connue, sinon le portail reste ouvert à tous
    fermees = [i for i in ids if i in CLES and places and i in places and any(i + "_" in n for n in decors)]
    for i in fermees: porte_a_cle(f, i, CLES[i], scenes.porte_noire(*places[i]), places[i][3])
    f("donjons:monde", [
        f"execute if entity {clic} run function donjons:monde/clics",
        "execute if score #vol donjons.var >= #t moteur.var run function donjons:monde/en_vol",
        "execute as @e[type=minecraft:marker,tag=donjons.portail,distance=0..] at @s if entity @a[distance=..9] run function donjons:portail/surveiller",
        "execute if score #q moteur.var matches 1 as @e[type=minecraft:marker,tag=donjons.portail,distance=0..] at @s if entity @a[distance=..48] run function donjons:portail/ambiance with entity @s data",
        *[f"execute if score #q moteur.var matches 3 as @e[type=minecraft:marker,tag=donjons.portail.{i},distance=0..] at @s if entity @a[distance=..40] run function donjons:porte/{i}/veiller" for i in fermees],
        joueurs,
        "execute if score #q20 moteur.var matches 7 run function donjons:monde/seconde",
        "execute if score #q20 moteur.var matches 9 run function donjons:portail/tourner"])
    f("donjons:monde/seconde", [
        "tag @a[distance=0..] remove donjons.present",
        "execute as @a[distance=0..] unless score @s donjons.joueur matches 1.. at @s run function donjons:joueur/premiere_fois",
        "# pour l'affichage des groupes : pas vu depuis 2 secondes = absent, pas vu depuis 10 minutes = oublié",
        "scoreboard players operation #limite donjons.var = #t moteur.var", "scoreboard players remove #limite donjons.var 40",
        "scoreboard players operation #oubli donjons.var = #t moteur.var", "scoreboard players remove #oubli donjons.var 12000"])

    # ------------------------------------------------------------------ copies ouvertes
    f("donjons:place/boucle", [
        "data modify storage donjons:ici c set from storage donjons:tmp boucle[0]",
        "data remove storage donjons:tmp boucle[0]",
        "function donjons:place/tick" + ICI,
        "execute if data storage donjons:tmp boucle[0] run function donjons:place/boucle"])
    f("donjons:place/tick", [
        "# Chaque copie a son décalage, pour que les gros calculs ne tombent pas tous au même tick.",
        "execute store result score #d20 donjons.var run data get storage donjons:p v.c.m$(m)",
        "execute in $(d) positioned 0 0 0 run function donjons:ile/$(f)"])
    f("donjons:place/minuterie", [
        "scoreboard players set #d400 donjons.var $(k)",
        "scoreboard players operation #d400 donjons.var += #t moteur.var",
        "scoreboard players operation #d400 donjons.var %= #400 donjons.var",
        "scoreboard players operation #d100 donjons.var = #d400 donjons.var",
        "scoreboard players operation #d100 donjons.var %= #100 donjons.var"])
    f("donjons:place/ouvrir", [
        "scoreboard players add #serie donjons.var 1",
        "scoreboard players operation #$(ile)_$(k) donjons.serie = #serie donjons.var",
        "scoreboard players set #$(ile)_$(k) donjons.etat 2",
        "scoreboard players set #$(ile)_$(k) donjons.membres 0",
        "scoreboard players set #$(ile)_$(k) donjons.vide 0",
        'data modify storage donjons:ici c set value {ile:"$(ile)",k:$(k),d:"donjons:$(ile)_$(k)",f:"$(ile)/tick"}',
        "data modify storage donjons:etat actifs append from storage donjons:ici c",
        "scoreboard players set #m donjons.var $(k)",
        "scoreboard players operation #m donjons.var %= #20 donjons.var",
        "execute store result storage donjons:etat actifs[-1].m int 1 run scoreboard players get #m donjons.var",
        "execute in donjons:$(ile)_$(k) positioned 0 0 0 run function donjons:ile/$(ile)/ouvrir" + ICI])
    f("donjons:place/surveiller", [
        "# Une fois par seconde. Plus personne et plus aucun billet : on ferme. Une déconnexion ou une mort laisse 3 minutes.",
        "tag @a[distance=0..] add donjons.present",
        "execute if entity @a[distance=0..] if score #$(ile)_$(k) donjons.vide matches 1.. run scoreboard players set #$(ile)_$(k) donjons.vide 0",
        "execute if entity @a[distance=0..] run return 0",
        "scoreboard players add #$(ile)_$(k) donjons.vide 1",
        "execute if score #$(ile)_$(k) donjons.membres matches ..0 if score #$(ile)_$(k) donjons.vide matches 3.. run return run function donjons:place/fermer" + ICI,
        "execute if score #$(ile)_$(k) donjons.vide matches 180.. run function donjons:place/fermer" + ICI])
    f("donjons:place/fermer", [
        "scoreboard players reset #$(ile)_$(k)",
        'data remove storage donjons:etat actifs[{d:"$(d)"}]',
        "scoreboard players reset @e[type=!minecraft:player,distance=0..]",
        "forceload remove all",
        "function donjons:ile/$(ile)/fermer" + ICI,
        'data modify storage donjons:etat fermes append value {ile:"$(ile)",k:$(k),pret:0b}',
        "function donjons:place/dater"])
    f("donjons:place/dater", [
        "# Horizon libère une dimension après 300 ticks sans personne : on ne la signale au programme qu'après 400.",
        "scoreboard players operation #fin donjons.var = #t moteur.var",
        "scoreboard players operation #fin donjons.var += #400 donjons.var",
        "execute store result storage donjons:etat fermes[-1].quand int 1 run scoreboard players get #fin donjons.var"])
    f("donjons:place/fermes", [
        "execute store result score #fin donjons.var run data get storage donjons:etat fermes[0].quand",
        "execute if score #fin donjons.var > #t moteur.var run return 0",
        "data modify storage donjons:etat effacer append from storage donjons:etat fermes[0]",
        "data remove storage donjons:etat fermes[0]",
        "execute if data storage donjons:etat fermes[0] run function donjons:place/fermes"])

    # ------------------------------------------------------------------ atelier : préparer une île une seule fois
    f("donjons:atelier/commencer", [
        "scoreboard players set #$(ile)_$(k) donjons.etat 5",
        'data modify storage donjons:ici c set value {ile:"$(ile)",k:$(k),d:"donjons:$(ile)_$(k)",f:"$(ile)/atelier"}',
        "data modify storage donjons:etat actifs append from storage donjons:ici c",
        "scoreboard players set #m donjons.var $(k)",
        "scoreboard players operation #m donjons.var %= #20 donjons.var",
        "execute store result storage donjons:etat actifs[-1].m int 1 run scoreboard players get #m donjons.var",
        "execute in donjons:$(ile)_$(k) positioned 0 0 0 run function donjons:ile/$(ile)/atelier_debut" + ICI])
    f("donjons:atelier/finir", [
        "kill @e[type=minecraft:item,distance=0..]",
        "forceload remove all",
        "scoreboard players reset #$(ile)_$(k)",
        "function donjons:ile/$(ile)/oublier" + ICI,
        'data remove storage donjons:etat actifs[{d:"$(d)"}]',
        'data modify storage donjons:etat fermes append value {ile:"$(ile)",k:$(k),pret:1b}',
        "function donjons:place/dater"])

    # ------------------------------------------------------------------ une île
    for i in ids:
        ile, fi = iles[i], iles[i].fiche
        postes = sorted({n for n in ile.noms if re.fullmatch(r"p\d+", n[0]) and n[1] == f"{i}.etat"}, key=lambda n: int(n[0][1:]))
        noms = sorted({n for n in ile.noms if not re.fullmatch(r"p\d+", n[0])})
        lu_a_zero = {m for ls in ile.f.values() for l in ls for m in re.findall(r"#\$\(k\)\.(\w+) \S+ matches (?:\.\.)?0\b", l)}
        zero = [f"scoreboard players set #$(k).{n} {o} 0" for n, o in noms if n in lu_a_zero]
        barres = [ile.par_copie(l) for ls in ile.barres.values() for l in ls]
        trou = f"{i}:trou/tick" in ile.f
        f(f"donjons:ile/{i}/ouvrir", [
            "forceload add -1 -1 0 0", f"data modify storage {i}:tmp k set value $(k)", *zero,
            f"scoreboard players set #$(k).installe {i}.var 1", f"scoreboard players set #$(k).peuplee {i}.var 1", *barres])
        f(f"donjons:ile/{i}/fermer", [f"bossbar remove {b}_$(k)" for b in ile.barres] + [f"function donjons:ile/{i}/oublier" + ICI])
        f(f"donjons:ile/{i}/oublier", [
            "# Les compteurs de cette copie, et d'elle seule (la copie 2 de chaque île a les mêmes noms) : sans ça, la liste des scores grossirait à chaque donjon.",
            *[f"execute if score #$(k).{n} {o} matches -2147483648.. run scoreboard players reset #$(k).{n} {o}" for n, o in postes + noms],
            *[f"execute if score #{i}_$(k).r{n} donjons.retard matches 0.. run scoreboard players reset #{i}_$(k).r{n}" for n in ile.retards.values()]])
        def appel(nom): return f"function {nom}" + (ICI if nom in ile.macros else "")
        f(f"donjons:ile/{i}/tick", [
            f"execute if score #d20 donjons.var matches 1..4 run function donjons:ile/{i}/lent",
            f"execute if score #d20 donjons.var matches 12 run function donjons:ile/{i}/habitants",
            f"execute if entity {clic} run function donjons:armes/clics",
            f"execute if score #vol donjons.var >= #t moteur.var run function donjons:ile/{i}/en_vol",
            f"execute if score #retard donjons.var >= #t moteur.var run {appel(f'donjons:retard/{i}/verifier')}",
            joueurs,
            *ile.f[f"{i}:monstres/tick"],
            *ile.f[f"{i}:moteur/tick"],
            *([appel(f"{i}:trou/tick")] if trou else [])])
        f(f"donjons:ile/{i}/en_vol", [f"function {i}:monstres/en_vol", "function donjons:armes/en_vol"])
        f(f"donjons:ile/{i}/habitants", [f"data modify storage {i}:tmp k set from storage donjons:ici c.k", appel(f"{i}:habitants/boucle")])
        f(f"donjons:ile/{i}/lent", [
            "# Une fois par seconde, étalé sur quatre ticks.",
            f"execute if score #d20 donjons.var matches 1 run return run function donjons:ile/{i}/seconde",
            f"execute if score #d20 donjons.var matches 3 run return run function {i}:gardes/boucle",
            f"execute if score #d20 donjons.var matches 4 run return run {appel(f'{i}:habitants/apparitions_loin')}",
            f"function donjons:ile/{i}/habitants"])
        bout = i in SORTIES and f"{i}:monstres/sortie/ouvrir" in ile.f
        f(f"donjons:ile/{i}/seconde", [
            f"function {i}:moteur/proies",
            f"function {i}:gardes/sommeil/corps",
            f"function {i}:monstres/oeufs/eclore_tous",
            "function donjons:place/minuterie" + ICI,
            f"execute if score #d100 donjons.var matches 41 run function {i}:moteur/entretien/boucle",
            f"execute if score #d400 donjons.var matches 221 run function {i}:moteur/entretien/orphelins",
            *([f"execute if score #d400 donjons.var matches 61 run function {i}:trou/gargouillis"] if trou else []),
            "function donjons:place/surveiller" + ICI])
        f(f"donjons:ile/{i}/tick_fini", [
            f"function donjons:ile/{i}/tick",
            f"execute positioned {SORTIES[i][0]} as @a[gamemode=!spectator,{SORTIES[i][1]}] unless score @s donjons.attente matches 1.. run function donjons:ile/{i}/sortir" if bout else
            "execute as @e[type=minecraft:marker,tag=donjons.retour,distance=0..] at @s run function donjons:sortie/surveiller"])
        f(f"donjons:ile/{i}/atelier_debut", [
            "forceload add -1 -1 0 0", f"data modify storage {i}:tmp k set value $(k)", *zero, f"scoreboard players set #$(k).coffres {i}.var 0", f"function {i}:terrain/installer" + (ICI if f"{i}:terrain/installer" in ile.macros else "")])
        f(f"donjons:ile/{i}/atelier", [
            f"function donjons:retard/{i}/verifier" + ICI,
            f"execute if score #d20 donjons.var matches 13 run function donjons:ile/{i}/atelier_suite" + ICI])
        f(f"donjons:ile/{i}/atelier_suite", [
            f"execute unless score #$(k).installe {i}.var matches 1 run return 0",
            f"execute if score #$(k).coffres {i}.var matches 1 run return run function donjons:atelier/finir" + ICI,
            f"execute if score #$(k).coffres {i}.var matches 0 run function {i}:butin/reinitialiser",
            f"scoreboard players set #$(k).coffres {i}.var -1"])
        ch = fi["chef"]
        z = ch["zone"] if "zone" in ch else ch
        f(f"donjons:ile/{i}/fini", [
            "scoreboard players set #$(ile)_$(k) donjons.etat 3"] + ([] if trou else [
                'data modify storage donjons:etat actifs[{d:"$(d)"}].f set value "$(ile)/tick_fini"',
                *([f"function {i}:monstres/sortie/ouvrir",
                   'tellraw @a[distance=0..] {text:"La sortie est ouverte : suis la lumière, au bout du tunnel.",color:"green"}'] if bout else
                  [f"execute positioned {z['x']} {z['y']} {z['z']} align y run function donjons:sortie/ouvrir"])]))
        if bout:
            f(f"donjons:ile/{i}/sortir", [
                "scoreboard players set @s donjons.attente 60",
                "function donjons:joueur/quitter_copie",
                f"execute in minecraft:overworld run tp @s {ARRIVEES[i]}",
                "execute at @s run playsound minecraft:block.portal.travel player @s ~ ~ ~ 0.25 1.5"])

    # ------------------------------------------------------------------ portails de la map
    f("donjons:portail/surveiller", ["function donjons:portail/surveiller_boite with entity @s data.b"])
    f("donjons:portail/surveiller_boite", [
        "execute positioned ~$(ox) ~ ~$(oz) unless entity @a[gamemode=!spectator,dx=$(dx),dy=7,dz=$(dz)] run return 0",
        "data modify storage donjons:entree ile set from entity @s data.ile",
        "execute positioned ~$(ox) ~ ~$(oz) as @a[gamemode=!spectator,dx=$(dx),dy=7,dz=$(dz)] unless score @s donjons.attente matches 1.. run function donjons:entree/traverser"])
    f("donjons:portail/tourner", [
        "# Les maquettes font un tour en 40 secondes : un pas toutes les 2 secondes, que le jeu lisse.",
        "scoreboard players add #tour donjons.var 1",
        f"execute if score #tour donjons.var matches {2 * TOURS}.. run scoreboard players set #tour donjons.var 0",
        *[f'execute if score #tour donjons.var matches {2 * n} as @e[type=minecraft:item_display,tag=donjons.maquette.{t},distance=0..] at @s if entity @a[distance=..96] run '
          f"data merge entity @s {{start_interpolation:0,interpolation_duration:40,transformation:{{right_rotation:{tour(n, t == 'ouverte')}}}}}" for n in range(TOURS) for t in ("tourne", "ouverte")]])
    f("donjons:portail/ambiance", [
        "particle minecraft:dust{color:$(rgb),scale:1.1} ~ ~4 ~ 1.3 2 1.3 0 3 normal @a[distance=..48]",
        "execute if score #q20 moteur.var matches 5 run playsound minecraft:block.beacon.ambient ambient @a[distance=..20] ~ ~4 ~ 0.7 0.7"])
    habits = {}         # change quand l'allure du portail change : ceux déjà posés sont alors refaits
    for i in ids:
        for axe in "xz":
            faire, defaire = poser_portail(i, iles[i].fiche, axe, mesures[i])
            f(f"donjons:portail/poser/{i}_{axe}", faire)
            habits[i] = hashlib.sha1((habits.get(i, "") + "\n".join(faire)).encode()).hexdigest()[:12]
            f(f"donjons:portail/effacer/{i}_{axe}", defaire)
    for i in ids: habits[i] += signatures.get(i, "")
    f("donjons:portail/diamant", [
        "# Retire un diamant : verre rouge, blanc, violet, et la lumière au centre.",
        *[f"fill ~-6 ~-1 ~-6 ~6 ~18 ~6 minecraft:air replace minecraft:{b}" for b in ("red_stained_glass", "white_stained_glass", "purple_stained_glass", "pearlescent_froglight")]])
    f("donjons:portail/placer", [
        "# À taper en jeu, face à l'endroit voulu :  /function donjons:portail/placer {ile:\"golems\"}",
        'data modify storage donjons:chantier ile set value "$(ile)"',
        'execute unless data storage donjons:noms $(ile) run return run tellraw @s {text:"Je ne connais pas cette île.",color:"red"}',
        'execute if data storage donjons:portails $(ile) run function donjons:portail/quitter with storage donjons:portails $(ile)',
        "execute if entity @s[y_rotation=-45..45] align xyz positioned ~.5 ~ ~5.5 run return run function donjons:portail/fixer {axe:\"x\",rx:0,rz:-4,yaw:180}",
        "execute if entity @s[y_rotation=45..135] align xyz positioned ~-4.5 ~ ~.5 run return run function donjons:portail/fixer {axe:\"z\",rx:4,rz:0,yaw:-90}",
        "execute if entity @s[y_rotation=-135..-45] align xyz positioned ~5.5 ~ ~.5 run return run function donjons:portail/fixer {axe:\"z\",rx:-4,rz:0,yaw:90}",
        "execute align xyz positioned ~.5 ~ ~-4.5 run function donjons:portail/fixer {axe:\"x\",rx:0,rz:4,yaw:0}"])
    f("donjons:portail/fixer", [
        "summon minecraft:marker ~ ~ ~ {Tags:[\"donjons.mesure\"]}",
        *[f"execute store result storage donjons:chantier {a} int 1 run data get entity @n[type=minecraft:marker,tag=donjons.mesure,distance=..2] Pos[{n}] 1" for n, a in enumerate("xyz")],
        "kill @e[type=minecraft:marker,tag=donjons.mesure,distance=..2]",
        'data modify storage donjons:chantier axe set value "$(axe)"',
        *[f"data modify storage donjons:chantier {a} set value $({a})" for a in ("rx", "rz", "yaw")],
        "function donjons:portail/inscrire with storage donjons:chantier",
        'tellraw @s {text:"Le portail arrive ici. Son décor en blocs viendra au prochain démarrage du serveur.",color:"green"}'])
    f("donjons:portail/enlever", [
        'data modify storage donjons:portails chantier append value {action:"effacer",ile:"$(ile)",axe:"$(axe)",x:$(x),y:$(y),z:$(z)}',
        "function donjons:portail/charger {x:$(x),z:$(z)}"])
    f("donjons:portail/inscrire", [
        "# Note la place du portail et lance le chantier.  Arguments : ile, axe, x, y, z, rx, rz (côté du retour), yaw",
        'data modify storage donjons:portails $(ile) set value {ile:"$(ile)",axe:"$(axe)",x:$(x),y:$(y),z:$(z),yaw:$(yaw)}',
        *[c for a in "xz" for c in (
            f"scoreboard players set #s{a} donjons.var $({a})", f"scoreboard players set #r{a} donjons.var $(r{a})",
            f"scoreboard players operation #s{a} donjons.var += #r{a} donjons.var",
            f"execute store result storage donjons:portails $(ile).s{a} int 1 run scoreboard players get #s{a} donjons.var")],
        *[f'data modify storage donjons:portails chantier append value {{action:"{a}",ile:"$(ile)",axe:"$(axe)",x:$(x),y:$(y),z:$(z)}}' for a in ("decor", "poser")],
        "function donjons:portail/charger {x:$(x),z:$(z)}"])
    f("donjons:portail/charger", [
        "execute in minecraft:overworld positioned $(x) 0 $(z) run forceload add ~-80 ~-80 ~80 ~80",
        "schedule function donjons:portail/chantier 2s replace"])
    f("donjons:portail/premier", [
        "# Demandé par le programme à chaque démarrage, avec la place écrite dans reglages.json.",
        "# Rien à faire si elle n'a pas changé : un portail déplacé en jeu reste où il est.",
        "execute positioned $(x) 0 $(z) run forceload remove ~-80 ~-80 ~80 ~80",
        'execute if data storage donjons:portails $(ile) unless data storage donjons:portails prevu.$(ile) run data modify storage donjons:portails prevu.$(ile) set from storage donjons:places_1 $(ile)',
        "data modify storage donjons:tmp prevu set value {x:$(x),y:$(y),z:$(z)}",
        "execute if data storage donjons:portails $(ile) store success score #change donjons.var run data modify storage donjons:tmp prevu set from storage donjons:portails prevu.$(ile)",
        "execute if data storage donjons:portails $(ile) if score #change donjons.var matches 0 run return run function donjons:portail/rhabiller {ile:$(ile)}",
        "data modify storage donjons:portails prevu.$(ile) set value {x:$(x),y:$(y),z:$(z)}",
        "execute if data storage donjons:portails $(ile) run function donjons:portail/quitter with storage donjons:portails $(ile)",
        'data modify storage donjons:portails chantier append value {action:"diamant",ile:"$(ile)",axe:"$(axe)",x:$(x),y:$(y),z:$(z)}',
        "function donjons:portail/inscrire {ile:\"$(ile)\",axe:\"$(axe)\",x:$(x),y:$(y),z:$(z),rx:$(rx),rz:$(rz),yaw:$(yaw)}"])
    f("donjons:portail/rhabiller", [
        "# Même place, mais l'allure du portail a peut-être changé depuis qu'il a été posé.",
        "data merge storage donjons:habits {" + ",".join(f'{i}:"{h}"' for i, h in habits.items()) + "}",
        'execute unless data storage donjons:portails habit.$(ile) run data modify storage donjons:portails habit.$(ile) set value ""',
        "data modify storage donjons:tmp habit set from storage donjons:habits $(ile)",
        "execute store success score #change donjons.var run data modify storage donjons:tmp habit set from storage donjons:portails habit.$(ile)",
        "execute if score #change donjons.var matches 0 run return 0",
        "function donjons:portail/refaire with storage donjons:portails $(ile)"])
    f("donjons:portail/refaire", [
        *[f'data modify storage donjons:portails chantier append value {{action:"{a}",ile:"$(ile)",axe:"$(axe)",x:$(x),y:$(y),z:$(z)}}' for a in ("decor", "poser")],
        "function donjons:portail/charger {x:$(x),z:$(z)}"])
    f("donjons:portail/quitter", [
        "function donjons:portail/enlever {ile:\"$(ile)\",axe:\"$(axe)\",x:$(x),y:$(y),z:$(z)}",
        'data modify storage donjons:portails chantier append value {action:"origine",ile:"$(ile)",axe:"$(axe)",x:$(x),y:$(y),z:$(z)}'])
    F.update(decors)
    f("donjons:portail/origine_un", ["function donjons:portail/origine_ici with storage donjons:portails chantier[0]"])
    f("donjons:portail/origine_ici", ["# Rien ne se passe si cet endroit n'a pas de terrain rangé.", "function donjons:portail/origine/$(ile)_$(x)_$(y)_$(z)"])
    f("donjons:portail/decor_un", ["function donjons:portail/decor_ici with storage donjons:portails chantier[0]"])
    f("donjons:portail/decor_ici", ["# Rien ne se passe si cet endroit n'a pas de décor : un portail placé en jeu reçoit le sien au démarrage suivant.",
        "function donjons:portail/decor/$(ile)_$(x)_$(y)_$(z)"])
    f("donjons:portail/chantier", [
        "execute unless data storage donjons:portails chantier[0] run return 0",
        "function donjons:portail/chantier_un with storage donjons:portails chantier[0]"])
    f("donjons:portail/chantier_un", [
        *[f"execute positioned $(x) $(y) $(z) unless loaded ~{a} ~ ~{b} run return run function donjons:portail/charger {{x:$(x),z:$(z)}}" for a in range(-80, 81, 16) for b in range(-80, 81, 16)],
        "execute positioned $(x) $(y) $(z) align xyz positioned ~.5 ~ ~.5 run function donjons:portail/$(action)_un {ile:\"$(ile)\",axe:\"$(axe)\"}",
        "data remove storage donjons:portails chantier[0]",
        "execute positioned $(x) 0 $(z) run forceload remove ~-80 ~-80 ~80 ~80",
        "forceload add -1 -1 0 0",
        "execute if data storage donjons:portails chantier[0] run schedule function donjons:portail/chantier 2t replace"])
    f("donjons:portail/diamant_un", ["function donjons:portail/diamant"])
    f("donjons:portail/poser_un", [
        "function donjons:portail/poser/$(ile)_$(axe)",
        "data merge storage donjons:habits {" + ",".join(f'{i}:"{h}"' for i, h in habits.items()) + "}",
        "data modify storage donjons:portails habit.$(ile) set from storage donjons:habits $(ile)"])
    f("donjons:portail/effacer_un", ["function donjons:portail/effacer/$(ile)_$(axe)"])

    # ------------------------------------------------------------------ entrer
    f("donjons:entree/traverser", [
        "# @s passe un portail. L'île est dans donjons:entree ile. Dans l'ordre : son billet, la copie du groupe, une neuve.",
        *[f'execute if data storage donjons:entree {{ile:"{i}"}} unless entity @s[tag=donjons.cle.{i}] run return run function donjons:porte/{i}/refus' for i in fermees],
        "# Mort dans un donjon et pas encore traité : cela passe avant le portail.",
        "execute if entity @s[tag=donjons.dedans] if score @s donjons.mort matches 1.. run return run function donjons:joueur/apres_mort",
        "scoreboard players set @s donjons.attente 60",
        "execute unless score @s donjons.joueur matches 1.. run return 0",
        *[f"execute store result storage donjons:entree {c} int 1 run scoreboard players get @s donjons.{o}" for c, o in (("j", "joueur"), ("g", "groupe"), ("k", "place"))],
        "scoreboard players set #k donjons.var 0",
        "function donjons:entree/billet with storage donjons:entree",
        "execute if score #k donjons.var matches 0 if score @s donjons.groupe matches 1.. run function donjons:entree/groupe with storage donjons:entree",
        "execute if score #k donjons.var matches 0 run function donjons:entree/nouvelle with storage donjons:entree",
        "execute if score #k donjons.var matches ..0 run return 0",
        "execute store result storage donjons:entree k int 1 run scoreboard players get #k donjons.var",
        "function donjons:entree/entrer with storage donjons:entree"])
    f("donjons:entree/billet", [
        "execute if score @s donjons.ile = #$(ile) donjons.ile if score @s donjons.serie = #$(ile)_$(k) donjons.serie if score #$(ile)_$(k) donjons.etat matches 2..3 run scoreboard players operation #k donjons.var = @s donjons.place"])
    f("donjons:entree/groupe", [
        "execute unless data storage donjons:groupes g$(g).$(ile) run return 0",
        "data modify storage donjons:entree kg set from storage donjons:groupes g$(g).$(ile).k",
        "execute store result score #kg donjons.var run data get storage donjons:groupes g$(g).$(ile).k",
        "execute store result score #sg donjons.var run data get storage donjons:groupes g$(g).$(ile).s",
        "function donjons:entree/groupe_ici with storage donjons:entree"])
    f("donjons:entree/groupe_ici", [
        "execute unless score #$(ile)_$(kg) donjons.serie = #sg donjons.var run return 0",
        "# Expulsé de ce donjon-là : ses compagnons continuent sans lui, il en recommence un neuf.",
        f"execute if score @s donjons.derniere = #sg donjons.var if score @s donjons.morts matches {MORTS}.. run return 0",
        "execute unless score #$(ile)_$(kg) donjons.etat matches 2 run return 0",
        'execute if score #$(ile)_$(kg) donjons.membres matches 3.. run return run function donjons:entree/complet',
        "scoreboard players operation #k donjons.var = #kg donjons.var"])
    f("donjons:entree/complet", [
        "scoreboard players set #k donjons.var -1",
        'title @s actionbar {text:"Il y a déjà 3 joueurs dans le donjon de ton groupe",color:"red"}'])
    f("donjons:entree/nouvelle", [
        "execute unless data storage donjons:etat prets.$(ile)[0] run return run function donjons:entree/patienter",
        "execute store result score #k donjons.var run data get storage donjons:etat prets.$(ile)[0]",
        "data remove storage donjons:etat prets.$(ile)[0]",
        "execute store result storage donjons:entree k int 1 run scoreboard players get #k donjons.var",
        "function donjons:place/ouvrir with storage donjons:entree"])
    f("donjons:entree/patienter", [
        "scoreboard players set @s donjons.attente 20",
        'title @s actionbar {text:"Le donjon se prépare, reste dans le portail...",color:"yellow"}'])
    f("donjons:entree/entrer", [
        "execute unless score @s donjons.serie = #$(ile)_$(k) donjons.serie run function donjons:entree/prendre_billet with storage donjons:entree",
        "execute if score @s donjons.groupe matches 1.. if score #$(ile)_$(k) donjons.etat matches 2 run function donjons:entree/noter_groupe with storage donjons:entree",
        "scoreboard players set @s donjons.attente 100",
        "tag @s add donjons.dedans",
        "scoreboard players set @s donjons.mort 0",
        "playsound minecraft:block.portal.travel player @s ~ ~ ~ 0.25 1.3",
        "execute in donjons:$(ile)_$(k) run function $(ile):depart",
        'tellraw @s [{text:"Pour abandonner ce donjon : ",color:"gray"},{text:"[Sortir]",color:"yellow",click_event:{action:"run_command",command:"/trigger portalrush set 3"},hover_event:{action:"show_text",value:"Retour à la map"}}]'])
    f("donjons:entree/prendre_billet", [
        "function donjons:joueur/rendre_billet",
        "scoreboard players operation @s donjons.ile = #$(ile) donjons.ile",
        "scoreboard players set @s donjons.place $(k)",
        "scoreboard players operation @s donjons.serie = #$(ile)_$(k) donjons.serie",
        "scoreboard players add #$(ile)_$(k) donjons.membres 1",
        "# Les morts se comptent par donjon : sortir puis revenir dans le même ne les efface pas.",
        "execute unless score @s donjons.derniere = #$(ile)_$(k) donjons.serie run scoreboard players set @s donjons.morts 0",
        "scoreboard players operation @s donjons.derniere = #$(ile)_$(k) donjons.serie",
        'data modify storage donjons:joueurs j$(j).ile set value "$(ile)"',
        "data modify storage donjons:joueurs j$(j).lieu set from storage donjons:noms $(ile)",
        "data modify storage donjons:joueurs j$(j).couleur set from storage donjons:couleurs $(ile)"])
    f("donjons:entree/noter_groupe", [
        "data modify storage donjons:groupes g$(g).$(ile) set value {k:$(k),s:0}",
        "execute store result storage donjons:groupes g$(g).$(ile).s int 1 run scoreboard players get #$(ile)_$(k) donjons.serie"])

    # ------------------------------------------------------------------ sortir
    f("donjons:sortie/ouvrir", [
        "execute if entity @e[type=minecraft:marker,tag=donjons.retour,distance=0..] run return 0",
        'summon minecraft:marker ~ ~ ~ {Tags:["donjons.retour"]}',
        'summon minecraft:item_display ~ ~2 ~ {Tags:["donjons.retour.piece"],billboard:"vertical",view_range:3f,brightness:{sky:15,block:15},transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.5f,4f,1f],right_rotation:[0f,0f,0f,1f]},item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"donjons:portail/retour"}}}',
        'summon minecraft:text_display ~ ~4.4 ~ {Tags:["donjons.retour.piece"],billboard:"center",view_range:2f,background:0,shadow:1b,text:{text:"Retour à la map",color:"white"}}',
        "particle minecraft:end_rod ~ ~2 ~ .8 1.4 .8 0.05 80 force @a[distance=..96]",
        "playsound minecraft:block.end_portal.spawn master @a[distance=..200] ~ ~ ~ 0.5 1.4 0.3",
        'tellraw @a[distance=0..] {text:"Le portail de retour est ouvert, là où le chef vivait.",color:"green"}'])
    f("donjons:sortie/surveiller", [
        "execute if score #q moteur.var matches 1 run particle minecraft:end_rod ~ ~2 ~ .5 1 .5 0.01 2 normal @a[distance=..48]",
        "execute positioned ~-1 ~ ~-1 as @a[gamemode=!spectator,dx=1,dy=3,dz=1] unless score @s donjons.attente matches 1.. run function donjons:sortie/prendre"])
    f("donjons:sortie/prendre", [
        "scoreboard players set @s donjons.attente 60",
        "function donjons:joueur/partir",
        "playsound minecraft:block.portal.travel player @s ~ ~ ~ 0.25 1.5"])
    if "gloutonnoir" in iles:           # chez elle, la sortie existe déjà : l'anneau du niveau suivant, tout en bas
        f("donjons:ile/gloutonnoir/niveau_suivant", [
            "scoreboard players set #$(k).suite gloutonnoir.trou.var 1",
            "execute if score #$(ile)_$(k) donjons.etat matches 2 run scoreboard players set #$(ile)_$(k) donjons.etat 3",
            "function donjons:joueur/quitter_copie",
            f"execute in minecraft:overworld run tp @s {ARRIVEES['gloutonnoir']}",
            "execute at @s run playsound minecraft:block.portal.travel player @s ~ ~ ~ 0.25 1.5"])
        f("donjons:ile/gloutonnoir/anneau", ["function donjons:ile/gloutonnoir/niveau_suivant" + ICI])

    # ------------------------------------------------------------------ joueur
    f("donjons:joueur/isole", [
        "# Une fois par seconde. S'il est dans une copie qui n'est plus ouverte (le serveur a redémarré...), retour à la map.",
        "advancement revoke @s only donjons:joueur",
        "execute unless score @s donjons.joueur matches 1.. run return 0",
        "execute if score @s donjons.vu >= #limite donjons.var run return run scoreboard players set @s donjons.quart 0",
        "scoreboard players add @s donjons.quart 1",
        "execute if score @s donjons.quart matches ..3 run return 0",
        "data modify storage donjons:tmp dim set from entity @s Dimension",
        "data modify storage donjons:tmp ns set string storage donjons:tmp dim 0 8",
        'execute if data storage donjons:tmp {ns:"donjons:"} run function donjons:joueur/partir'])
    f("donjons:joueur/premiere_fois", [
        "scoreboard players add #dernier donjons.joueur 1",
        "scoreboard players operation @s donjons.joueur = #dernier donjons.joueur",
        "scoreboard players operation @s donjons.rang = @s donjons.joueur", "scoreboard players operation @s donjons.rang %= #5 donjons.var",
        "scoreboard players set @s donjons.groupe 0", "scoreboard players set @s donjons.place 0", "scoreboard players set @s donjons.quitte 0",
        "function donjons:joueur/nommer",
        'tellraw @s ["",{text:"Portalrush\\n",color:"gold"},{text:"Chaque portail mène à une île. On y va seul ou en groupe de 3 au plus.\\nPour faire un groupe : regarde un joueur pendant 2 secondes, puis accroupis-toi.\\nPour le quitter : pareil avec un membre du groupe, ou /trigger party_leave",color:"gray"}]'])
    f("donjons:joueur/reconnexion", [
        "scoreboard players set @s donjons.quitte 0",
        "function donjons:joueur/nommer",
        "execute if score @s donjons.groupe matches 1.. run function donjons:groupe/toujours_la"])
    f("donjons:joueur/nommer", [
        "# Le pseudo se lit sur un texte affiché : le jeu y écrit le nom du joueur désigné.",
        "execute store result storage donjons:tmp j int 1 run scoreboard players get @s donjons.joueur",
        "tag @s add donjons.nomme",
        'summon minecraft:text_display ~ ~ ~ {Tags:["donjons.nom"],view_range:0f,text:{selector:"@a[tag=donjons.nomme,distance=..2,limit=1]"}}',
        'data modify storage donjons:tmp nom set from entity @n[type=minecraft:text_display,tag=donjons.nom,distance=..3] text.insertion',
        "kill @e[type=minecraft:text_display,tag=donjons.nom,distance=..3]",
        "tag @s remove donjons.nomme",
        "function donjons:joueur/inscrire with storage donjons:tmp"])
    f("donjons:joueur/inscrire", [
        "execute unless data storage donjons:joueurs j$(j) run data modify storage donjons:joueurs j$(j) set value {lieu:\"\",couleur:\"F9FAF\",ile:\"\"}",
        'data modify storage donjons:joueurs j$(j).nom set value "$(nom)"',
        "bossbar add donjons:j$(j) \"\"", "bossbar set donjons:j$(j) color white", "bossbar set donjons:j$(j) visible false", "bossbar set donjons:j$(j) players @s"])
    f("donjons:joueur/quart", [
        "# Quatre fois par seconde ; chaque joueur a son rang, pour ne pas tous passer au même tick.",
        "execute if score @s donjons.quitte matches 1.. run function donjons:joueur/reconnexion",
        "execute if score @s donjons.attente matches 1.. run scoreboard players remove @s donjons.attente 5",
        "execute if score #q20 moteur.var matches 0..4 run function donjons:joueur/seconde",
        "execute if entity @a[distance=0.1..10,gamemode=!spectator] run return run function donjons:regard/chercher",
        "execute unless score @s donjons.vise matches 0 run scoreboard players set @s donjons.vise 0"])
    f("donjons:joueur/seconde", [
        "scoreboard players operation @s donjons.vu = #t moteur.var",
        "execute unless score @s portalrush matches 0 run function donjons:joueur/choix",
        "execute unless score @s party_leave matches 0 run function donjons:joueur/party_leave",
        "# Revenu sur la map (une mort, par exemple) : l'étiquette peut avoir jusqu'à une seconde de retard, et il serait pris pour un joueur encore dedans.",
        "execute if dimension minecraft:overworld run tag @s remove donjons.present",
        "execute if score @s donjons.groupe matches 1.. run function donjons:hud/maj",
        "execute if entity @s[tag=donjons.present] run return run function donjons:joueur/dedans",
        "execute if entity @s[tag=donjons.dedans] if dimension minecraft:overworld if score @s donjons.mort matches 1.. run return run function donjons:joueur/apres_mort",
        "execute if entity @s[tag=donjons.dedans] unless score @s donjons.attente matches 1.. run function donjons:joueur/dehors"])
    f("donjons:joueur/choix", [
        "# /trigger portalrush set ...   1 : accepter l'invitation, 2 : quitter le groupe, 3 : sortir du donjon",
        "execute if score @s portalrush matches 1 run function donjons:groupe/accepter",
        "execute if score @s portalrush matches 2 if score @s donjons.groupe matches 1.. run function donjons:groupe/quitter",
        "execute if score @s portalrush matches 3 if score @s donjons.place matches 1.. run function donjons:joueur/partir",
        "scoreboard players enable @s portalrush",
        "scoreboard players set @s portalrush 0"])
    f("donjons:joueur/party_leave", [
        "# /trigger party_leave : quitter le groupe",
        'execute if score @s party_leave matches 1.. unless score @s donjons.groupe matches 1.. run tellraw @s {text:"Tu n\'es dans aucun groupe.",color:"gray"}',
        "execute if score @s party_leave matches 1.. if score @s donjons.groupe matches 1.. run function donjons:groupe/quitter",
        "scoreboard players enable @s party_leave",
        "scoreboard players set @s party_leave 0"])
    f("donjons:joueur/lire", [
        "execute store result storage donjons:billet j int 1 run scoreboard players get @s donjons.joueur",
        "execute store result storage donjons:billet k int 1 run scoreboard players get @s donjons.place",
        "data modify storage donjons:billet ile set value \"aucune\"",
        "function donjons:joueur/lire_ile with storage donjons:billet"])
    f("donjons:joueur/lire_ile", ["data modify storage donjons:billet ile set from storage donjons:joueurs j$(j).ile"])
    f("donjons:joueur/dedans", [
        "# Dans une copie : a-t-il bien le billet de celle-ci ? Sinon (elle a été rendue pendant son absence), retour à la map.",
        "tag @s add donjons.dedans",
        "# Mort ici et déjà réapparu ici (pas encore sur l'écran de mort).",
        "execute if score @s donjons.mort matches 1.. unless data entity @s {Health:0.0f} run return run function donjons:joueur/apres_mort",
        "scoreboard players set #ok donjons.var 0",
        "function donjons:joueur/lire",
        "function donjons:joueur/verifier with storage donjons:billet",
        "execute if score #ok donjons.var matches 0 if score @s donjons.attente matches 1.. run return 0",
        "execute if score #ok donjons.var matches 0 run function donjons:joueur/partir"])
    f("donjons:joueur/verifier", [
        "execute if dimension donjons:$(ile)_$(k) if score @s donjons.serie = #$(ile)_$(k) donjons.serie if score #$(ile)_$(k) donjons.etat matches 2..3 run scoreboard players set #ok donjons.var 1"])
    f("donjons:joueur/dehors", [
        "# Il était dans un donjon et il est sur la map sans y être mort (déplacé par une commande...).",
        "tag @s remove donjons.dedans",
        "function donjons:joueur/repere_map",
        "scoreboard players set @s donjons.mort 0"])
    f("donjons:joueur/apres_mort", [
        f"# Il vient de réapparaître après une mort dans un donjon. À la {MORTS}e, le donjon est fini pour lui ; avant, il reprend au début.",
        "scoreboard players operation @s donjons.morts += @s donjons.mort",
        "scoreboard players set @s donjons.mort 0",
        f"execute if score @s donjons.morts matches {MORTS}.. run return run function donjons:joueur/expulser",
        "# Son point de réapparition n'a pas servi et il est sur la map : on le ramène, si son donjon est encore ouvert.",
        "execute if dimension minecraft:overworld run tag @s remove donjons.dedans",
        "execute if dimension minecraft:overworld run function donjons:joueur/revenir",
        "execute unless entity @s[tag=donjons.dedans] run return run function donjons:joueur/repere_map",
        f"execute if score @s donjons.morts matches {MORTS - 1} run function donjons:joueur/derniere_chance",
        'tellraw @s [{text:"Tu reviens au début du donjon. ",color:"gray"},{text:"Si tu meurs encore, tu es renvoyé devant le portail.",color:"red"}]'])
    f("donjons:joueur/derniere_chance", [
        "# La prochaine mort le fait réapparaître directement devant le portail, sans repasser par le donjon.",
        "function donjons:joueur/lire", "function donjons:joueur/repere_portail_de with storage donjons:billet"])
    f("donjons:joueur/repere_portail_de", ["function donjons:joueur/repere_portail with storage donjons:portails $(ile)"])
    f("donjons:joueur/repere_portail", ["execute in minecraft:overworld run spawnpoint @s $(sx) $(y) $(sz) $(yaw) 0"])
    f("donjons:joueur/expulser", [
        "# Il garde son équipement ; ses compagnons encore dedans continuent.",
        "function donjons:joueur/partir",
        'tellraw @s {text:"Deuxième mort : le donjon est fini pour toi. Passe le portail pour en recommencer un.",color:"red"}'])
    f("donjons:joueur/revenir", [
        "function donjons:joueur/lire", "function donjons:joueur/revenir_ici with storage donjons:billet"])
    f("donjons:joueur/revenir_ici", [
        "execute unless score @s donjons.serie = #$(ile)_$(k) donjons.serie run return run function donjons:joueur/rendre_billet",
        "execute unless score #$(ile)_$(k) donjons.etat matches 2..3 run return run function donjons:joueur/rendre_billet",
        "scoreboard players set @s donjons.attente 100",
        "tag @s add donjons.dedans",
        "execute in donjons:$(ile)_$(k) run function $(ile):depart"])
    f("donjons:joueur/repere_map", [
        "# Il a quitté le donjon : mourir sur la map ne doit plus l'y ramener.",
        f"execute in minecraft:overworld run spawnpoint @s {base[0]} {base[1]} {base[2]}"])
    f("donjons:joueur/rendre_billet", [
        "execute unless score @s donjons.place matches 1.. run return 0",
        "function donjons:joueur/lire", "function donjons:joueur/rendre_ici with storage donjons:billet"])
    f("donjons:joueur/rendre_ici", [
        "execute if score @s donjons.serie = #$(ile)_$(k) donjons.serie run scoreboard players remove #$(ile)_$(k) donjons.membres 1",
        "scoreboard players set @s donjons.place 0", "scoreboard players set @s donjons.serie 0", "scoreboard players set @s donjons.ile 0",
        'data modify storage donjons:joueurs j$(j).lieu set value ""'])
    f("donjons:joueur/quitter_copie", [
        "function donjons:joueur/lire",
        "function donjons:joueur/rendre_billet",
        "tag @s remove donjons.dedans",
        "tag @s remove donjons.present",
        "function donjons:joueur/repere_map",
        "scoreboard players set @s donjons.attente 60"])
    f("donjons:joueur/partir", [
        "function donjons:joueur/quitter_copie",
        "scoreboard players set #fait donjons.var 0",
        "function donjons:joueur/partir_vers with storage donjons:billet",
        f"execute if score #fait donjons.var matches 0 in minecraft:overworld run tp @s {base[0]}.5 {base[1]} {base[2]}.5"])
    f("donjons:joueur/partir_vers", [
        "execute if data storage donjons:portails $(ile) run function donjons:joueur/partir_au_portail with storage donjons:portails $(ile)"])
    f("donjons:joueur/partir_au_portail", [
        "scoreboard players set #fait donjons.var 1",
        "execute in minecraft:overworld run tp @s $(sx).5 $(y) $(sz).5 $(yaw) 0"])

    # ------------------------------------------------------------------ regarder un joueur
    # Pour chaque voisin : l'écart entre la direction du regard et celle du voisin (pieds, corps, tête), en une ligne.
    moi = "@p[tag=donjons.moi,distance=..%d]"
    vise = lambda portee, haut, ecart: (
        f"execute as @a[tag=!donjons.moi,gamemode=!spectator,distance=..{portee},sort=furthest] at @s positioned ~ ~{haut} ~ facing entity {moi % 14} eyes "
        f"positioned as {moi % 14} positioned ^ ^ ^-1 rotated as {moi % 3} positioned ^ ^ ^-1 if entity @p[tag=donjons.moi,distance=..{ecart}] run scoreboard players operation #cible donjons.var = @s donjons.joueur")
    f("donjons:regard/chercher", [
        "tag @s add donjons.moi",
        "scoreboard players set #cible donjons.var 0",
        vise(10, 0.4, 0.09), vise(10, 1, 0.09), vise(10, 1.6, 0.09), vise(3.5, 1, 0.24),
        "tag @s remove donjons.moi",
        "execute if score #cible donjons.var matches 0 unless score @s donjons.vise matches 0 run scoreboard players set @s donjons.vise 0",
        "execute if score #cible donjons.var matches 0 run return 0",
        "execute unless score @s donjons.vise_id = #cible donjons.var run scoreboard players set @s donjons.vise 0",
        "scoreboard players operation @s donjons.vise_id = #cible donjons.var",
        "scoreboard players add @s donjons.vise 5",
        "function donjons:regard/vu"])
    f("donjons:regard/vu", [
        "execute store result storage donjons:regard a int 1 run scoreboard players get @s donjons.joueur",
        "execute store result storage donjons:regard b int 1 run scoreboard players get @s donjons.vise_id",
        "function donjons:regard/noms with storage donjons:regard",
        "function donjons:regard/juger with storage donjons:regard"])
    f("donjons:regard/noms", [
        "data modify storage donjons:regard noma set from storage donjons:joueurs j$(a).nom",
        "data modify storage donjons:regard nomb set from storage donjons:joueurs j$(b).nom"])
    f("donjons:regard/juger", [
        "scoreboard players operation #gb donjons.var = $(nomb) donjons.groupe",
        "execute if score #gb donjons.var matches 1.. if score #gb donjons.var = @s donjons.groupe run return run function donjons:regard/membre with storage donjons:regard",
        "# il m'a invité : m'accroupir en le regardant suffit",
        "execute if score @s donjons.invite matches $(b) if score @s donjons.invite_fin > #t moteur.var run return run function donjons:regard/repondre with storage donjons:regard",
        'execute if score #gb donjons.var matches 1.. if score @s donjons.vise matches 20.. run return run title @s actionbar {text:"$(nomb) est déjà dans un groupe",color:"gray"}',
        "execute if score #gb donjons.var matches 1.. run return 0",
        "execute if score @s donjons.envoye matches $(b) if score @s donjons.envoye_fin > #t moteur.var run return run title @s actionbar {text:\"Invitation envoyée à $(nomb)\",color:\"green\"}",
        "function donjons:groupe/taille",
        'execute if score #taille donjons.var matches 3.. if score @s donjons.vise matches 20.. run return run title @s actionbar {text:"Ton groupe est complet (3 joueurs)",color:"gray"}',
        "execute if score #taille donjons.var matches 3.. run return 0",
        *['execute if score @s donjons.vise matches %d run return run title @s actionbar [{text:"$(nomb) ",color:"white"},{text:"%s",color:"yellow"},{text:"%s",color:"dark_gray"}]' % (n * 5, "■" * n, "■" * (8 - n)) for n in range(2, 8)],
        "execute if score @s donjons.vise matches ..39 run return 0",
        'title @s actionbar [{text:"Accroupis-toi",color:"yellow"},{text:" pour ajouter $(nomb) à ton groupe",color:"white"}]',
        "execute if predicate donjons:accroupi run function donjons:groupe/inviter with storage donjons:regard"])
    f("donjons:regard/membre", [
        "# Je regarde quelqu'un de mon groupe : 2 secondes debout, puis shift pour quitter le groupe.",
        "# Il faut appuyer après les 2 secondes : celui qui vient d'accepter une invitation, encore accroupi, ne repart pas aussitôt.",
        "execute unless entity @s[tag=donjons.pret] if predicate donjons:accroupi run return run scoreboard players set @s donjons.vise 0",
        "execute if score @s donjons.vise matches ..39 run return run tag @s remove donjons.pret",
        "execute unless entity @s[tag=donjons.pret] run function donjons:regard/se_preparer",
        'title @s actionbar [{text:"Shift",color:"yellow"},{text:" pour quitter le groupe",color:"white"}]',
        "execute if score @s donjons.shift matches 1.. run function donjons:regard/quitter"])
    f("donjons:regard/se_preparer", ["tag @s add donjons.pret", "scoreboard players set @s donjons.shift 0"])
    f("donjons:regard/quitter", [
        "tag @s remove donjons.pret",
        "function donjons:groupe/quitter",
        "# un moment avant que le même regard puisse servir à inviter à nouveau",
        "scoreboard players set @s donjons.vise 0", "scoreboard players remove @s donjons.vise 60",
        'title @s actionbar {text:"Tu as quitté le groupe",color:"gray"}'])
    f("donjons:regard/repondre", [
        'title @s actionbar [{text:"Accroupis-toi",color:"yellow"},{text:" pour rejoindre le groupe de $(nomb)",color:"white"}]',
        "execute if predicate donjons:accroupi run function donjons:groupe/accepter"])

    # ------------------------------------------------------------------ groupes, sans chef : tout le monde peut inviter et partir
    f("donjons:groupe/taille", [
        "scoreboard players set #taille donjons.var 1",
        "execute unless score @s donjons.groupe matches 1.. run return 0",
        "execute store result storage donjons:groupe g int 1 run scoreboard players get @s donjons.groupe",
        "function donjons:groupe/compter with storage donjons:groupe"])
    f("donjons:groupe/compter", ["execute store result score #taille donjons.var run data get storage donjons:groupes g$(g).m"])
    f("donjons:groupe/inviter", [
        "scoreboard players operation #fin donjons.var = #t moteur.var", "scoreboard players add #fin donjons.var 600",
        "scoreboard players set $(nomb) donjons.invite $(a)",
        "scoreboard players operation $(nomb) donjons.invite_fin = #fin donjons.var",
        "scoreboard players set @s donjons.envoye $(b)",
        "scoreboard players operation @s donjons.envoye_fin = #fin donjons.var",
        "scoreboard players remove @s donjons.envoye_fin 400",
        'tellraw $(nomb) [{text:"$(noma)",color:"gold"},{text:" te propose de rejoindre son groupe. ",color:"white"},{text:"[Accepter]",color:"green",click_event:{action:"run_command",command:"/trigger portalrush set 1"},hover_event:{action:"show_text",value:"Rejoindre le groupe"}},{text:" ou accroupis-toi en le regardant.",color:"gray"}]',
        "execute as $(nomb) at @s run playsound minecraft:block.note_block.chime player @s ~ ~ ~ 1 1.2",
        "playsound minecraft:ui.button.click player @s ~ ~ ~ 0.4 1.4"])
    f("donjons:groupe/accepter", [
        "execute unless score @s donjons.invite matches 1.. run return 0",
        'execute unless score @s donjons.invite_fin > #t moteur.var run return run tellraw @s {text:"Cette invitation a expiré.",color:"gray"}',
        'execute if score @s donjons.groupe matches 1.. run return run tellraw @s [{text:"Tu es déjà dans un groupe. ",color:"gray"},{text:"[Le quitter]",color:"yellow",click_event:{action:"run_command",command:"/trigger party_leave"}}]',
        "execute store result storage donjons:groupe a int 1 run scoreboard players get @s donjons.invite",
        "execute store result storage donjons:groupe j int 1 run scoreboard players get @s donjons.joueur",
        "function donjons:groupe/chercher with storage donjons:groupe",
        "function donjons:groupe/rejoindre with storage donjons:groupe"])
    f("donjons:groupe/chercher", [
        "data modify storage donjons:groupe noma set from storage donjons:joueurs j$(a).nom",
        "data modify storage donjons:groupe nom set from storage donjons:joueurs j$(j).nom"])
    f("donjons:groupe/rejoindre", [
        "scoreboard players set @s donjons.invite 0",
        "execute as $(noma) unless score @s donjons.groupe matches 1.. run function donjons:groupe/creer",
        "scoreboard players operation #g donjons.var = $(noma) donjons.groupe",
        'execute unless score #g donjons.var matches 1.. run return run tellraw @s {text:"$(noma) n\'est plus là.",color:"gray"}',
        "execute store result storage donjons:groupe g int 1 run scoreboard players get #g donjons.var",
        "function donjons:groupe/compter with storage donjons:groupe",
        'execute if score #taille donjons.var matches 3.. run return run tellraw @s {text:"Ce groupe est déjà complet (3 joueurs).",color:"gray"}',
        "scoreboard players operation @s donjons.groupe = #g donjons.var",
        "scoreboard players set @s donjons.vise 0", "scoreboard players set $(noma) donjons.vise 0",
        "function donjons:groupe/ajouter with storage donjons:groupe"])
    f("donjons:groupe/creer", [
        "scoreboard players add #dernier donjons.groupe 1",
        "scoreboard players operation @s donjons.groupe = #dernier donjons.groupe",
        "execute store result storage donjons:creer g int 1 run scoreboard players get @s donjons.groupe",
        "execute store result storage donjons:creer j int 1 run scoreboard players get @s donjons.joueur",
        "function donjons:groupe/creer_ici with storage donjons:creer"])
    f("donjons:groupe/creer_ici", [
        "data modify storage donjons:groupes g$(g) set value {m:[{j:$(j)}]}",
        "data modify storage donjons:groupes g$(g).m[0].nom set from storage donjons:joueurs j$(j).nom",
        "# déjà dans un donjon en solo ? Le groupe pourra l'y rejoindre.",
        "execute if score @s donjons.place matches 1.. run function donjons:groupe/partager"])
    f("donjons:groupe/partager", [
        "function donjons:joueur/lire",
        "data modify storage donjons:billet g set from storage donjons:creer g",
        "function donjons:entree/noter_groupe with storage donjons:billet"])
    f("donjons:groupe/ajouter", [
        'data modify storage donjons:groupes g$(g).m append value {j:$(j),nom:"$(nom)"}',
        "function donjons:groupe/annoncer {g:$(g),texte:\"$(nom) a rejoint le groupe\"}",
        "function donjons:hud/maj"])
    f("donjons:groupe/annoncer", [
        "data modify storage donjons:annonce m set from storage donjons:groupes g$(g).m",
        'data modify storage donjons:annonce texte set value "$(texte)"',
        "function donjons:groupe/annoncer_un"])
    f("donjons:groupe/annoncer_un", [
        "execute unless data storage donjons:annonce m[0] run return 0",
        "data modify storage donjons:annonce nom set from storage donjons:annonce m[0].nom",
        "data remove storage donjons:annonce m[0]",
        "function donjons:groupe/annoncer_a with storage donjons:annonce",
        "function donjons:groupe/annoncer_un"])
    f("donjons:groupe/annoncer_a", [
        'tellraw $(nom) [{text:"$(texte). ",color:"aqua"},{text:"[Quitter le groupe]",color:"dark_gray",click_event:{action:"run_command",command:"/trigger party_leave"},hover_event:{action:"show_text",value:"/trigger party_leave, ou regarde un membre du groupe 2 secondes puis appuie sur Shift"}}]'])
    f("donjons:groupe/quitter", [
        "execute store result storage donjons:groupe g int 1 run scoreboard players get @s donjons.groupe",
        "execute store result storage donjons:groupe j int 1 run scoreboard players get @s donjons.joueur",
        "scoreboard players set @s donjons.groupe 0",
        "function donjons:groupe/quitter_ici with storage donjons:groupe",
        'tellraw @s {text:"Tu as quitté le groupe.",color:"gray"}'])
    f("donjons:groupe/quitter_ici", [
        "function donjons:groupe/annoncer_depart with storage donjons:joueurs j$(j)",
        "data remove storage donjons:groupes g$(g).m[{j:$(j)}]",
        "bossbar set donjons:j$(j) visible false",
        "function donjons:groupe/compter {g:$(g)}",
        "execute if score #taille donjons.var matches ..1 run function donjons:groupe/dissoudre {g:$(g)}"])
    f("donjons:groupe/annoncer_depart", [
        'data modify storage donjons:annonce texte set value "$(nom) a quitté le groupe"',
        "function donjons:groupe/annoncer_depart_ici with storage donjons:groupe"])
    f("donjons:groupe/annoncer_depart_ici", [
        "data modify storage donjons:annonce m set from storage donjons:groupes g$(g).m",
        "data remove storage donjons:annonce m[{j:$(j)}]",
        "function donjons:groupe/annoncer_un"])
    f("donjons:groupe/dissoudre", [
        "execute if data storage donjons:groupes g$(g).m[0] run function donjons:groupe/liberer with storage donjons:groupes g$(g).m[0]",
        "data remove storage donjons:groupes g$(g)"])
    f("donjons:groupe/liberer", ["scoreboard players set $(nom) donjons.groupe 0", "bossbar set donjons:j$(j) visible false"])
    f("donjons:groupe/toujours_la", [
        "# À la connexion : le groupe a pu l'oublier après une longue absence, et son pseudo a pu changer.",
        "execute store result storage donjons:groupe g int 1 run scoreboard players get @s donjons.groupe",
        "execute store result storage donjons:groupe j int 1 run scoreboard players get @s donjons.joueur",
        "function donjons:groupe/toujours_la_ici with storage donjons:groupe"])
    f("donjons:groupe/toujours_la_ici", [
        "execute unless data storage donjons:groupes g$(g).m[{j:$(j)}] run return run function donjons:groupe/liberer with storage donjons:joueurs j$(j)",
        "data modify storage donjons:groupes g$(g).m[{j:$(j)}].nom set from storage donjons:joueurs j$(j).nom"])

    # ------------------------------------------------------------------ affichage
    f("donjons:hud/maj", [
        "execute store result storage donjons:hud g int 1 run scoreboard players get @s donjons.groupe",
        "execute store result storage donjons:hud j int 1 run scoreboard players get @s donjons.joueur",
        "function donjons:hud/membres with storage donjons:hud",
        "execute store result score #taille donjons.var run data get storage donjons:hud m",
        "execute if score #taille donjons.var matches ..1 run return 0",
        "execute store result storage donjons:hud taille int 1 run scoreboard players get #taille donjons.var",
        "function donjons:hud/entete with storage donjons:hud",
        'data modify storage donjons:hud t3 set value \'""\'',
        *[f"execute if data storage donjons:hud m[{n - 1}] run function donjons:hud/un{n}" for n in (1, 2, 3)],
        "function donjons:hud/montrer with storage donjons:hud"])
    f("donjons:hud/membres", ["data modify storage donjons:hud m set from storage donjons:groupes g$(g).m"])
    f("donjons:hud/entete", ["data modify storage donjons:hud t0 set value '" + entete().replace("'", "\\'") + "'"])
    for n in (1, 2, 3):
        f(f"donjons:hud/un{n}", [
            f"data modify storage donjons:hud n{n} set from storage donjons:hud m[{n - 1}].nom",
            f"data modify storage donjons:hud j{n} set from storage donjons:hud m[{n - 1}].j",
            f"function donjons:hud/deux{n} with storage donjons:hud",
            f"function donjons:hud/trois{n} with storage donjons:hud"])
        f(f"donjons:hud/deux{n}", [
            f"data modify storage donjons:hud l{n} set from storage donjons:joueurs j$(j{n}).lieu",
            f"data modify storage donjons:hud c{n} set from storage donjons:joueurs j$(j{n}).couleur"])
        f(f"donjons:hud/trois{n}", [
            f"execute if score $(n{n}) donjons.vu >= #limite donjons.var run return run data modify storage donjons:hud t{n} set value '{ligne_hud(n, True)}'",
            f"data modify storage donjons:hud t{n} set value '{ligne_hud(n, False)}'",
            "# absent depuis 10 minutes : sa place se libère",
            f"execute if score $(n{n}) donjons.vu < #oubli donjons.var run function donjons:hud/oublier {{g:$(g),j:$(j{n}),nom:\"$(n{n})\"}}"])
    f("donjons:hud/oublier", [
        "scoreboard players set $(nom) donjons.groupe 0",
        "data remove storage donjons:groupes g$(g).m[{j:$(j)}]",
        "function donjons:groupe/compter {g:$(g)}",
        "execute if score #taille donjons.var matches ..1 run function donjons:groupe/dissoudre {g:$(g)}"])
    f("donjons:hud/montrer", [
        "bossbar set donjons:j$(j) name [$(t0),$(t1),$(t2),$(t3)]",
        "bossbar set donjons:j$(j) players @s",
        "execute if score @s donjons.groupe matches 1.. run bossbar set donjons:j$(j) visible true"])

    # une ligne avec $(...) commence par $
    return {n: [("$" if "$(" in l and l[0] != "#" else "") + l for l in ls] for n, ls in F.items()}
