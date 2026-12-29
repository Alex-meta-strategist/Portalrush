"""Les fonctions du datapack : pose, personnages, Marotte, saut."""
import json, math
V = "carnaval.var"; sc = "scoreboard players"; ex = "execute"; OW = "execute in minecraft:overworld"
DIT = {
 "fil": ("Fil", "#9fe0b0", ["Mille mercis de votre visite ! Trois dagues pour vous. Elles sont vraies : les fausses font de si vilains bruits.", "Restez bien droit, je vous prie. Je ne vise jamais les clients. Jamais ceux qui ont payé, en tout cas.",
   "Mon dernier assistant ? Il a pris sa retraite. Très vite. Très bas."]),
 "soupir": ("Dame Soupir", "#ffb0d0", ["Une pomme, mon trésor ? Oh, pas la verte. La verte est pour quelqu'un.", "Le goût d'amande ? C'est la recette. Vous êtes le premier à pouvoir m'en reparler.", "Vous avez une mine superbe. Profitez-en, c'est fragile."]),
 "murmure": ("Mère Murmure", "#c8b8ff", ["Je vois... un long voyage. Vertical, le voyage.", "Votre nom ? Inutile, mon enfant. Il est déjà sur la liste.", "Les cartes disent toujours vrai. C'est nous qui les aidons un peu."]),
 "reverence": ("Monsieur Révérence", "#ffd76a", ["Bienvenue, bienvenue ! Chez nous, on rit jusqu'au dernier. Ensuite, on compte.", "Il nous manque un volontaire pour la malle. Le précédent était très... partagé.", "Nos artistes ne ratent jamais leur sortie. Ni celle des autres."])}
def fonctions(R, B, E, S, PAS, NAC, gr, DY, FX, FY, FZ, comp, snbt, n3, ici, U, W, DEP, centre):
    F = {}; SEUIL = R["seuil_sift"]; js = snbt
    xs = [p[0] for p in B]; zs = [p[2] for p in B]; ys = [p[1] for p in B]; x0, x1, z0, z1 = min(xs) - 1, max(xs) + 1, min(zs) - 1, max(zs) + 1; CADRE = f"{x0} {z0} {x1} {z1}"
    COINS = [(x, z) for x in range(x0, x1 + 16, 16) for z in range(z0, z1 + 16, 16)]; COINS = [(min(a, x1), min(b, z1)) for a, b in COINS]
    dx, dz = x1 - x0, z1 - z0; TOUT = f"x={x0},y=190,z={z0},dx={dx},dy=110,dz={dz}"
    def dire(nom, coul, t): return "tellraw @s " + js(["", comp(nom + " : ", coul, bold=True), *([comp(t, "#fff3df")] if isinstance(t, str) else t)])
    G_ = lambda *t: dire("Grelotin", "#ff7a6b", [comp(x, "#fff3df") if isinstance(x, str) else x for x in t])
    def attendre(ici, suite):
        voir = [f"{sc} set #pret {V} 1", *(f"{OW} unless loaded {x} 250 {z} run {sc} set #pret {V} 0" for x, z in COINS)]
        F[ici] = [f"{OW} run forceload add {CADRE}", *voir, f"execute if score #pret {V} matches 1 run return run schedule function carnaval:{suite} 2s replace", f"schedule function carnaval:{ici} 2s replace"]
        return [*voir, f"execute if score #pret {V} matches 0 run return run function carnaval:{ici}"]
    tard = lambda b: any(k in b for k in ("lantern", "chain", "short_grass", "fern", "daisy", "dandelion", "poppy", "carpet", "bell", "tulip", "cornflower", "orchid", "allium", "bluet", "bush", "petals"))
    def pose(d):
        return [f"setblock {x} {y} {z} minecraft:air" for (x, y, z), b in sorted(d.items(), key=lambda k: -k[0][1]) if b == "air"] + [f"setblock {x} {y} {z} minecraft:{b}" for (x, y, z), b in sorted(d.items(), key=lambda k: (tard(k[1]), k[0][1], k[0])) if b != "air"]
    try: av = {tuple(map(int, k.split())): v for k, v in json.loads((ici / "donnees/terrain.json").read_text()).items()}
    except FileNotFoundError: av = {}
    v1 = json.loads((ici / "donnees/pose-v1.json").read_text()); HORS = json.loads((ici / "donnees/laisser.json").read_text())      # colonnes données à d'autres décors
    RENDRE = {p: av[p] for p in (tuple(map(int, k.split())) for k in v1) if p not in B and p in av and [p[0], p[2]] not in HORS}
    MIETTES = f"kill @e[type=minecraft:item,{TOUT},nbt={{Age:0s}}]"; OBJ = ("var", "marotte", "sift", "bonus", "n", "dit", "clic", "etape", "nacelle", "bas", "y", "reussites", "alerte", "chute", "sourit", "visage")
    F["charger"] = ["# Au démarrage du serveur et après chaque /reload.", *(f"scoreboard objectives add carnaval.{o} dummy" for o in OBJ), "scoreboard objectives add carnaval.mort deathCount", "scoreboard objectives add affinites.sift dummy",
        f"{sc} set #seuil {V} {SEUIL}", f"{sc} add #h {V} 0", 'execute if data storage carnaval:etat {version:"retire"} run return 0', 'execute if data storage carnaval:etat {version:"@V@"} run return 0', "function carnaval:installer"]
    F["installer"] = ["# Pose le carnaval et le saut.   /function carnaval:installer", "schedule function carnaval:poser 5s replace"]
    F["poser_suite"] = [*attendre("poser", "poser_suite"), "kill @e[tag=carnaval]", "# La roulotte a déménagé : terrain d'origine à son ancienne place.", *(f"{OW} run {l}" for l in pose(RENDRE)), *(f"{OW} run {l}" for l in pose(B)), *(f"{OW} run {l}" for l in E), f"{OW} run {MIETTES}",
        'data modify storage carnaval:etat version set value "@V@"', "# La lumière se calcule encore pendant quelques secondes.", "schedule function carnaval:relacher 12s replace"]
    F["relacher"] = [f"{OW} run {MIETTES}", f"{OW} run forceload remove {CADRE}"]
    F["retirer"] = ["# Enlève tout et remet le terrain d'avant (diamant vert compris).   /function carnaval:retirer", *(f"schedule clear carnaval:{f}" for f in ("poser", "poser_suite", "relacher")), "function carnaval:retirer_attente"]
    F["retirer_suite"] = [*attendre("retirer_attente", "retirer_suite"), 'data modify storage carnaval:etat version set value "retire"', "kill @e[tag=carnaval]", "execute as @a run function carnaval:saut/finir",
        *(f"{OW} run setblock {x} {y} {z} minecraft:air" for (x, y, z), b in B.items() if tard(b)), *(f"{OW} run {l}" for l in pose({p: av[p] for p in B if p in av})), "schedule function carnaval:relacher 12s replace"]

    # ------------------------------------------------------------ chaque instant
    PRES = f"x={n3(gr[0])},y=250,z={n3(gr[2])},distance=..60"
    F["tick"] = [f"{sc} add #h {V} 1", "execute as @a[scores={carnaval.mort=1..}] run function carnaval:saut/mort",
        f"{sc} operation #m {V} = #h {V}", f"{sc} set #10 {V} 10", f"{sc} operation #m {V} %= #10 {V}", f"execute if score #m {V} matches 0 as @a run function carnaval:marotte/suivre",
        "execute as @a[scores={carnaval.marotte=1},gamemode=!spectator] run function carnaval:marotte/chute",
        f"execute if score #m {V} matches 5 as @e[type=minecraft:item] if items entity @s contents *[minecraft:custom_data~{{carnaval_marotte:1b}}] run kill @s",
        'execute unless data storage carnaval:etat {version:"@V@"} run return 0',
        "execute as @e[type=minecraft:interaction,tag=carnaval.clic] if data entity @s interaction at @s run function carnaval:pnj/clic",
        f"{OW} as @a[{SAUT(PAS, NAC, FX, FZ)},gamemode=!spectator] at @s run function carnaval:saut/joueur",
        "execute as @a[tag=carnaval.saut] at @s unless entity @s[" + SAUT(PAS, NAC, FX, FZ) + "] run function carnaval:saut/sorti",
        f"{OW} if entity @a[{PRES}] run function carnaval:vie"]
    F["vie"] = ["# Le manège tourne, Grelotin regarde le joueur le plus proche.", "execute as @e[type=minecraft:block_display,tag=carnaval.manege] at @s run rotate @s ~2.4 ~",
        f"execute if score #m {V} matches 0 as @e[type=minecraft:mannequin,tag=carnaval.corps] at @s if entity @p[distance=..9] facing entity @p eyes run rotate @s ~ ~",
        f"{sc} add #rire {V} 1", f"execute if score #rire {V} matches 420.. run function carnaval:pnj/rire"]
    P_ = f"{n3(gr[0])} {n3(gr[1])} {n3(gr[2])}"
    F["pnj/rire"] = [f"{sc} set #rire {V} 0", f"playsound minecraft:entity.witch.ambient neutral @a {P_} .5 1.5", f"playsound minecraft:block.bell.use neutral @a {P_} .15 2", f"particle minecraft:note {n3(gr[0] - 1.1)} {n3(gr[1] + 2)} {n3(gr[2] + 2.7)} .4 .3 .4 1 6"]
    # ------------------------------------------------------------ parler
    F["pnj/clic"] = ["data modify storage carnaval:tmp u set from entity @s interaction.player", "data remove entity @s interaction",
        *(f"execute if entity @s[tag=carnaval.{n}] run data modify storage carnaval:tmp q set value \"{n}\"" for n in ("grelotin", "fil", "soupir", "murmure", "reverence", "cloche")), "execute as @a[distance=..12] at @s run function carnaval:pnj/est_ce_lui"]
    F["pnj/est_ce_lui"] = ["data modify storage carnaval:tmp t set from storage carnaval:tmp u", "execute store success score #autre " + V + " run data modify storage carnaval:tmp t set from entity @s UUID", f"execute if score #autre {V} matches 1 run return 0",
        f"execute if score @s carnaval.clic > #h {V} run return 0", f"{sc} operation @s carnaval.clic = #h {V}", f"{sc} add @s carnaval.clic 12", "function carnaval:pnj/dire with storage carnaval:tmp"]
    F["pnj/dire"] = ["$function carnaval:pnj/$(q)"]
    for n, (nom, coul, l) in DIT.items():
        F[f"pnj/{n}"] = [f"execute store result score #a {V} run random value 0..{len(l) - 1}", "playsound minecraft:entity.villager.ambient neutral @s ~ ~ ~ .5 " + ("1.4" if n == "soupir" else ".7"), *(f"execute if score #a {V} matches {i} run " + dire(nom, coul, t) for i, t in enumerate(l))]
    val = {"score": {"name": "@s", "objective": "affinites.sift"}, "color": "#ff8fa8", "bold": True}; ic = {"text": "\ue102", "font": "affinites:icones", "color": "white"}
    ROU = lambda t: comp(t, "#ff6b6b", bold=True)
    F["pnj/grelotin"] = ["playsound minecraft:entity.witch.ambient neutral @s ~ ~ ~ .6 1.5", "execute if score @s carnaval.marotte matches 1 run return run function carnaval:pnj/grelotin_apres", f"{sc} add @s carnaval.dit 1",
        "execute if score @s carnaval.dit matches 1 run return run " + G_("Hi hi hi ! Un visiteur ! Grelotin adore les visiteurs. Ils arrivent sur deux jambes, si droits, si bavards..."),
        "execute if score @s carnaval.dit matches 2 run return run " + G_("Tu vois l'autre rive, là-bas, derrière les ballons ? Beaucoup ont sauté. Grelotin a compté. Grelotin a ", ROU("cessé"), " de compter."),
        "execute if score @s carnaval.dit matches 3 run return run " + G_("Sans une bonne affinité au Sift, n'imagine ", ROU("même pas"), " réussir. ", comp(f"{SEUIL} ", "#ff8fa8", bold=True), ic, f", pas {SEUIL - 1}. {SEUIL - 1}, c'est un joli mot pour dire plouf. Toi, tu en as ", val, "."),
        G_("Tiens. Elle s'appelle la ", comp("Marotte", "#ffd76a", bold=True), ". Elle est à toi, maintenant. Pour ", ROU("toujours"), f". Quand ton Sift atteindra {SEUIL}, elle rira, et tes jambes aussi !"),
        f"{sc} set @s carnaval.marotte 1", "function carnaval:marotte/suivre", "playsound minecraft:entity.player.levelup neutral @s ~ ~ ~ .7 1.6"]
    F["pnj/grelotin_apres"] = [f"execute unless score @s affinites.sift >= #seuil {V} run return run " + G_("Ton Sift : ", val, f" sur {SEUIL}. La Marotte boude, et Grelotin te ", ROU("déconseille"), " le vide. Reviens plus rose, hi hi !"),
        f"execute store result score #a {V} run random value 0..2",
        f"execute if score #a {V} matches 0 run " + G_("Ton Sift : ", val, ". Oh ! Elle rit ! Trois nacelles, puis la cloche de l'autre rive. Si tu tombes, on te rattrape. Grelotin a dit rattrape ? Oui, oui."),
        f"execute if score #a {V} matches 1 run " + G_("Quelqu'un a signé un contrat à ton nom. Pour rire ! Tout est ", ROU("toujours"), " pour rire ici."), f"execute if score #a {V} matches 2 run " + G_("Quand la marche est trop haute, regarde-la et saute. Quand la corde est trop fine, ne regarde rien du tout.")]
    F["pnj/cloche"] = ["playsound minecraft:block.bell.use neutral @a ~ ~ ~ 1 1.2", "function carnaval:saut/finir", f"{OW} run tp @s {n3(gr[0] - 2)} {n3(gr[1])} {n3(gr[2] - 3)} -30 0"]
    # ------------------------------------------------------------ la Marotte
    comps = snbt({"minecraft:item_model": "carnaval:marotte", "minecraft:max_stack_size": 1, "minecraft:custom_data": "@@", "minecraft:rarity": "epic", "minecraft:custom_name": {"text": "Marotte de Grelotin", "color": "#ffd76a", "bold": True, "italic": False},
        "minecraft:lore": [comp("Liée à toi pour toujours.", "#ff7a6b", italic=False), {"text": "", "italic": False, "extra": [comp(f"À partir de {SEUIL} ", "#d8dde6"), ic, comp(" Sift : grand saut.", "#d8dde6")]}, comp("Ne se jette pas, ne se perd pas.", "#9aa3b2", italic=False)]})
    comps = comps[1:-1].replace('"@@"', "{carnaval_marotte:1b}"); import re; comps = re.sub(r"(minecraft:[a-z_]+):", r'\1=', comps, count=0) if False else ",".join(comps_split(comps)); OB = f"minecraft:stick[{comps}]"
    M = "minecraft:stick[minecraft:custom_data~{carnaval_marotte:1b}]"
    MV = "minecraft:stick[minecraft:custom_data~{carnaval_marotte:1b},minecraft:custom_model_data]"
    F["marotte/suivre"] = [f"{sc} set @s carnaval.n 0", f"execute store result score @s carnaval.n run clear @s {M} 0", "execute if score @s carnaval.marotte matches 1 unless score @s carnaval.n matches 1 run function carnaval:marotte/rendre",
        f"execute unless score @s carnaval.marotte matches 1 if score @s carnaval.n matches 1.. run clear @s {M}",
        f"execute unless score @s carnaval.sourit matches 1.. if items entity @s container.* {MV} run function carnaval:marotte/calme",
        f"execute if score @s carnaval.marotte matches 1 if score @s affinites.sift >= #seuil {V} run return run function carnaval:marotte/bonus", "execute if score @s carnaval.bonus matches 1 run function carnaval:marotte/dort"]
    # le visage : 0 calme, 1 surpris, 2 grand sourire. Une vraie chute = plus de 3 blocs (4 avec le bonus, qui fait sauter plus haut) ; le rire dure encore un peu après.
    MOD = lambda n: f"minecraft:stick[minecraft:custom_data~{{carnaval_marotte:1b}},minecraft:custom_model_data={{floats:[{n}.0f]}}]"
    F["marotte/chute"] = ["execute store result score @s carnaval.chute run data get entity @s fall_distance 10", # dans le Saut du Fou, on descend parfois de 4 blocs exprès : là, il faut 7 blocs, ou être tombé pour de bon (saut/chute)
        *(f"execute if entity @s[tag={'' if t else '!'}carnaval.saut] if score @s carnaval.chute matches {h}..{b} unless data entity @s {{FallFlying:1b}} run {sc} set @s carnaval.sourit 28" for t, h, b in ((0, 30, " unless score @s carnaval.bonus matches 1"), (0, 40, " if score @s carnaval.bonus matches 1"), (1, 70, ""))),
        "execute if score @s carnaval.sourit matches 1.. run function carnaval:marotte/grimace"]
    F["marotte/grimace"] = [f"{sc} remove @s carnaval.sourit 1", "execute if score @s carnaval.sourit matches ..0 run return run function carnaval:marotte/calme", f"{sc} add @s carnaval.visage 1",
        f"{sc} set #v {V} 2", f"execute if score @s carnaval.visage matches ..3 run {sc} set #v {V} 1", f"execute if score @s carnaval.sourit matches ..3 run {sc} set #v {V} 1",
        *(f"execute if score #v {V} matches {n} if items entity @s weapon.{m} {M} unless items entity @s weapon.{m} {MOD(n)} run item modify entity @s weapon.{m} carnaval:visage_{n}" for n in (1, 2) for m in ("mainhand", "offhand"))]
    F["marotte/calme"] = [f"{sc} set @s carnaval.sourit 0", f"{sc} set @s carnaval.visage 0", *(f"execute if items entity @s {c} {MV} run item modify entity @s {c} carnaval:visage_0" for c in [f"container.{i}" for i in range(36)] + ["weapon.offhand"])]
    F["marotte/rendre"] = [f"execute if score @s carnaval.n matches 2.. run clear @s {M}", *(f"execute unless items entity @s container.{i} * run return run item replace entity @s container.{i} with {OB}" for i in range(36) if i != 17)]
    F["marotte/bonus"] = [f"effect give @s minecraft:jump_boost 1 {R['saut_niveau']} true", "execute if score @s carnaval.bonus matches 1 run return 0", f"{sc} set @s carnaval.bonus 1", "attribute @s minecraft:safe_fall_distance modifier add carnaval:marotte 2 add_value",
        "title @s actionbar " + js(["", comp("La Marotte éclate de rire : ", "#ffd76a", bold=True), comp("grand saut !", "#9fe0b0", bold=True)]), "playsound minecraft:entity.witch.celebrate player @s ~ ~ ~ .5 1.6"]
    F["marotte/dort"] = [f"{sc} set @s carnaval.bonus 0", "attribute @s minecraft:safe_fall_distance modifier remove carnaval:marotte", "title @s actionbar " + js(["", comp("La Marotte boude : ", "#ff7a6b", bold=True), comp(f"moins de {SEUIL} de Sift.", "#d8dde6")])]
    # ------------------------------------------------------------ le saut
    boite = lambda c, d, y: f"x={c[0] - d},y={y + .5:g},z={c[1] - d},dx={2 * d},dy=1,dz={2 * d}"
    PONT = f"x=-229,y={DY},z=92,dx=4,dy=6,dz=4"
    F["saut/joueur"] = ["execute if entity @s[gamemode=creative,tag=!carnaval.saut] run return 0", f"execute if entity @s[tag=!carnaval.saut,{PONT}] run return run function carnaval:saut/entrer",
        "execute if entity @s[tag=!carnaval.saut] run return run function carnaval:saut/intrus", *(f"execute if entity @s[{boite(c, d, y)}] run function carnaval:saut/etape/{i}" for i, (t, c, y, d, v) in enumerate(PAS)),
        f"execute if entity @s[{PONT}] run {sc} set @s carnaval.bas {DY - R['chute_en_plus']}", f"execute if entity @s[x={FX - 4},y={FY - 1},z={FZ - 4},dx=8,dy=5,dz=8] run return run function carnaval:saut/arrivee",
        "execute store result score @s carnaval.y run data get entity @s Pos[1]", "execute if score @s carnaval.y < @s carnaval.bas run function carnaval:saut/chute"]
    F["saut/entrer"] = [f"execute if score @s carnaval.marotte matches 1 if score @s affinites.sift >= #seuil {V} run return run function carnaval:saut/commencer", "tp @s -220.8 " + n3(gr[1]) + " 90.8 -60 0",
        "playsound minecraft:entity.villager.no neutral @s ~ ~ ~ .7 1.6", "execute unless score @s carnaval.marotte matches 1 run return run " + G_("Hop hop hop ! On ne saute pas les mains vides. Viens d'abord parler à Grelotin."),
        G_("Ah non ! Ton Sift : ", val, f". Il en faut {SEUIL}. Grelotin vient à peine de nettoyer en bas.")]
    F["saut/commencer"] = ["tag @s add carnaval.saut", f"{sc} set @s carnaval.nacelle 0", f"{sc} set @s carnaval.etape -1", f"{sc} set @s carnaval.bas {DY - R['chute_en_plus']}", "attribute @s minecraft:safe_fall_distance modifier add carnaval:saut 100 add_value",
        "title @s times 5 40 10", "title @s subtitle " + js([comp("Trois nacelles, puis l'autre rive", "#ffe9b0")]), "title @s title " + js([comp("Le Saut du Fou", "#ff7a6b", bold=True)]), "playsound minecraft:block.bell.use neutral @s ~ ~ ~ 1 1.4"]
    F["saut/intrus"] = ["# Sur les étapes sans être passé par le tremplin : retour devant Grelotin.", *(f"execute if entity @s[{boite(c, d, y)}] run return run function carnaval:saut/entrer" for i, (t, c, y, d, v) in enumerate(PAS))]
    hs = [p[2] for p in PAS] + [FY]
    for i, (t, c, y, d, v) in enumerate(PAS):
        F[f"saut/etape/{i}"] = [f"execute if score @s carnaval.etape matches {i} run return 0", f"{sc} set @s carnaval.etape {i}", f"{sc} set @s carnaval.bas {min(y, hs[i + 1]) - R['chute_en_plus']}"]
        if i in NAC:
            k = NAC.index(i) + 1; F[f"saut/etape/{i}"].append(f"execute if score @s carnaval.nacelle matches {k - 1} run function carnaval:saut/nacelle/{k}")
            F[f"saut/nacelle/{k}"] = [f"{sc} set @s carnaval.nacelle {k}", "title @s actionbar " + js(["", comp(f"Nacelle {k} sur 3", "#ffd76a", bold=True)]), f"playsound minecraft:block.note_block.bell player @s ~ ~ ~ 1 {1 + k * .25:g}"]
    F["saut/chute"] = [f"{sc} set @s carnaval.sourit 28", f"{sc} set @s carnaval.bas -999", f"{OW} run tp @s -223 {DY + 1} 94.5 90 0", "function carnaval:saut/finir", "effect give @s minecraft:resistance 2 4 true", "effect give @s minecraft:slow_falling 1 0 true", "playsound minecraft:entity.witch.celebrate neutral @s ~ ~ ~ .7 1.5",
        "title @s times 0 30 10", "title @s subtitle " + js([comp("Grelotin t'a rattrapé. Cette fois.", "#ffe9b0")]), "title @s title " + js([comp("Plouf !", "#ff6b6b", bold=True)])]
    F["saut/finir"] = ["tag @s remove carnaval.saut", f"{sc} set @s carnaval.nacelle 0", "attribute @s minecraft:safe_fall_distance modifier remove carnaval:saut"]
    F["saut/sorti"] = ["# Tombé plus bas que la zone, ou parti ailleurs.", "execute if entity @s[x=-335,y=60,z=60,dx=150,dy=250,dz=130] if score @s carnaval.y < @s carnaval.bas run return run function carnaval:saut/chute", "function carnaval:saut/finir"]
    F["saut/mort"] = [f"{sc} set @s carnaval.mort 0", "function carnaval:saut/finir", f"{sc} set @s carnaval.bonus 0", "attribute @s minecraft:safe_fall_distance modifier remove carnaval:marotte"]
    F["saut/arrivee"] = ["execute unless score @s carnaval.nacelle matches 3 run return run function carnaval:saut/finir", "function carnaval:saut/finir", f"{sc} add @s carnaval.reussites 1", "title @s times 5 60 20", "title @s subtitle " + js([comp("Le vide est très déçu.", "#ffe9b0")]),
        "title @s title " + js([comp("Tu as survécu !", "#ffd76a", bold=True)]), "playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 1 1", "tellraw @a " + js(["", {"selector": "@s", "color": "#ffd76a", "bold": True}, comp(" a réussi le Saut du Fou ! Grelotin applaudit, puis raye un nom.", "#fff3df")]),
        *(f"{OW} run summon minecraft:firework_rocket {FX + a + .5} {FY + 3} {FZ + b + .5} " + '{LifeTime:22,FireworksItem:{id:"minecraft:firework_rocket",count:1,components:{"minecraft:fireworks":{flight_duration:1,explosions:[{shape:"' + s + '",colors:[I;' + str(c) + ',16766794],has_twinkle:1b}]}}}}' for a, b, s, c in ((6, -4, "star", 11743532), (-6, 5, "large_ball", 11743532), (6, 5, "burst", 4312372)))]
    F['_rendre'] = RENDRE; return F
def SAUT(PAS, NAC, FX, FZ):
    xs = [p[1][0] for p in PAS]; zs = [p[1][1] for p in PAS] + [FZ]; return f"x={FX - 6},y=196,z={min(zs) - 9},dx={max(xs) + 3 - FX + 6},dy=72,dz={max(zs) - min(zs) + 18}"
def comps_split(s):
    """« a:b:v,c:d:w » du SNBT vers la forme a:b=v des commandes."""
    r, n, q, deb = [], 0, False, 0
    for i, c in enumerate(s + ","):
        if c == '"' and s[i - 1] != "\\": q = not q
        if q: continue
        if c in "{[": n += 1
        elif c in "}]": n -= 1
        elif c == "," and n == 0: r.append(s[deb:i]); deb = i + 1
    return [":".join(m.split(":", 2)[:2]) + "=" + m.split(":", 2)[2] for m in r]
