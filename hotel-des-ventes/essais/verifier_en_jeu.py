"""Datapack d'essai : une cinquantaine de vérifications de l'hôtel des ventes, à lancer devant le marchand avec /function essai:tout"""
import json, zipfile, sys
L=[]; n=[0]
def c(*x): L.extend(x)
def nombre(nom, commande, attendu):
    n[0]+=1; c(f"scoreboard players set #r t -777", f"execute store result score #r t run {commande}", f'execute unless score #r t matches {attendu} run tellraw @a [{{text:"KO {nom} : attendu {attendu}, obtenu ",color:"red"}},{{score:{{name:"#r",objective:"t"}}}}]', f"execute if score #r t matches {attendu} run scoreboard players add #ok t 1")
def score(nom, cible, obj, attendu): nombre(nom, f"scoreboard players get {cible} {obj}", attendu)
def vrai(nom, cond):
    n[0]+=1; c("scoreboard players set #r t 0", f"execute {cond} run scoreboard players set #r t 1", f'execute if score #r t matches 0 run tellraw @a {{text:"KO {nom}",color:"red"}}', "execute if score #r t matches 1 run scoreboard players add #ok t 1")
def clic(v): c(f"scoreboard players set @s hdv {v}", "execute at @s run function hdv:clic")
def vendre(case, lot, prix): clic(100+case); c(f"scoreboard players set @s hdv.vendre{lot} {prix}", f"execute at @s run function hdv:vente/essayer {{l:{lot}}}")
moi=lambda i: c(f"scoreboard players set @s hdv.id {i}")
def acheter(lot, offre=0):       # choisit le premier objet du marché, puis le lot, puis confirme
    c("execute store result score @s hdv run data get storage hdv:marche types[0].v", "execute at @s run function hdv:clic"); clic({1:21,10:22,64:23}[lot]); clic(30)
M="hdv:marche"
c("scoreboard objectives add t dummy","scoreboard players set #ok t 0","clear @s",f"data modify storage {M} types set value []",f"data remove storage {M} ventes",f"data remove storage {M} cours","data remove storage hdv:joueurs dus","scoreboard players set @s skycoins 0","scoreboard players set @s hdv.gagne 0"); moi(1)
c("item replace entity @s container.1 with minecraft:iron_ingot 64")
vendre(1,10,375)
nombre("pile entamée","data get entity @s Inventory[{Slot:1b}].count",54); nombre("offre notée",f"data get storage {M} types[0].p10[0].p",375); nombre("ma liste",f"data get storage {M} ventes.j1",1); nombre("prix à l'unité",f"data get storage {M} types[0].u",38); score("bourse intacte","@s","skycoins",0); score("message mis en vente","#m","hdv.var",2)
acheter(10); score("ma propre vente","#m","hdv.var",13); nombre("offre toujours là",f"data get storage {M} types[0].p10",1)
moi(77); c("scoreboard players set @s skycoins 374"); acheter(10); score("trop pauvre","#m","hdv.var",10); score("bourse gardée","@s","skycoins",374)
c("scoreboard players set @s skycoins 1000",*[f"item replace entity @s container.{k} with minecraft:dirt 64" for k in range(36) if k!=1]); acheter(10); score("inventaire plein","#m","hdv.var",11); score("bourse gardée (plein)","@s","skycoins",1000); nombre("offre gardée (plein)",f"data get storage {M} types[0].p10",1)
c("item replace entity @s container.20 with minecraft:air"); acheter(10); score("achat","#m","hdv.var",1); score("payé","@s","skycoins",625); nombre("lingots reçus","data get entity @s Inventory[{Slot:20b}].count",10); vrai("bon objet","if items entity @s container.20 minecraft:iron_ingot"); nombre("marché vidé",f"data get storage {M} types",0); nombre("liste du vendeur vidée",f"data get storage {M} ventes.j1",0); nombre("argent en attente","data get storage hdv:joueurs dus.j1.s",368); nombre("prix moyen",f'data get storage {M} cours."minecraft:iron_ingot"',37)
clic(30); score("double achat : bourse","@s","skycoins",625)
moi(1); c("scoreboard players set @s skycoins 5","function hdv:joueur/retour"); score("payé au retour","@s","skycoins",373); score("total gagné","@s","hdv.gagne",368); vrai("rien en double","unless data storage hdv:joueurs dus.j1"); c("function hdv:joueur/retour"); score("payé une seule fois","@s","skycoins",373)
# objet unique : enchantements, usure, nom
c("clear @s",'item replace entity @s container.3 with minecraft:diamond_sword[enchantments={sharpness:3,looting:2},damage=17,custom_name={text:"Lame \\"du\\" matin",color:"aqua"}] 1',"item replace entity @s container.4 with minecraft:diamond_sword 1","data modify storage essai:x a set from entity @s Inventory[{Slot:3b}].components")
vendre(3,1,48000); vendre(4,1,100); vrai("épée partie","unless items entity @s container.3 *"); nombre("deux épées, deux lignes",f"data get storage {M} types",2); vrai("nom avec guillemets nettoyé",'if data storage hdv:marche types[{n:"Lame du matin"}]')
c(f"data remove storage {M} types[0]"); moi(77); c("scoreboard players set @s skycoins 50000"); acheter(1); score("épée payée","@s","skycoins",2000); c("data modify storage essai:x b set from entity @s Inventory[{Slot:0b}].components"); nombre("épée identique","data modify storage essai:x b set from storage essai:x a",0)
# classement des offres
c("clear @s",f"data modify storage {M} types set value []",f"data remove storage {M} ventes","item replace entity @s container.0 with minecraft:diamond 64"); moi(1)
for p in (50,40,45,40,9999999): vendre(0,1,p)
for k,p in enumerate((40,40,45,50,9999999)): nombre(f"classement {k}",f"data get storage {M} types[0].p1[{k}].p",p)
nombre("une seule ligne",f"data get storage {M} types",1); nombre("diamants restants","data get entity @s Inventory[{Slot:0b}].count",59)
vendre(0,64,100); score("pas assez pour 64","#m","hdv.var",16); vendre(0,1,10000000); score("trop cher","#m","hdv.var",17); nombre("rien de pris","data get entity @s Inventory[{Slot:0b}].count",59)
clic(100); c("item replace entity @s container.0 with minecraft:dirt 5","scoreboard players set @s hdv.vendre1 30","execute at @s run function hdv:vente/essayer {l:1}"); score("objet échangé en cachette","#m","hdv.var",15); nombre("terre gardée","data get entity @s Inventory[{Slot:0b}].count",5); nombre("pas de vente fantôme",f"data get storage {M} types[0].p1",5)
clic(100); c("item replace entity @s container.0 with minecraft:air","scoreboard players set @s hdv.vendre1 30","execute at @s run function hdv:vente/essayer {l:1}"); score("case vidée en cachette","#m","hdv.var",15)
# le prix a changé pendant la confirmation
moi(77); c("scoreboard players set @s skycoins 1000","execute store result score @s hdv run data get storage hdv:marche types[0].v","execute at @s run function hdv:clic"); clic(21); c(f"data remove storage {M} types[0].p1[0]"); clic(30); score("doublé par un autre","#m","hdv.var",12); score("rien payé","@s","skycoins",1000)
# annuler
moi(1); c("clear @s",f"execute store result score @s hdv run data get storage {M} ventes.j1[0].z","execute at @s run function hdv:clic"); score("annulation","#m","hdv.var",3); vrai("diamant rendu","if items entity @s container.0 minecraft:diamond"); nombre("offre à 9 999 999 retirée",f"data get storage {M} types[0].p1",3)
clic(500000001); score("annuler ce qui n'est pas à moi","#m","hdv.var",18); nombre("toujours un seul objet","data get entity @s Inventory",1)
# vingt ventes au plus
c("clear @s",f"data modify storage {M} types set value []",f"data remove storage {M} ventes","item replace entity @s container.0 with minecraft:coal 64")
for k in range(21): vendre(0,1,10+k)
nombre("vingt ventes",f"data get storage {M} ventes.j1",20); nombre("charbon restant","data get entity @s Inventory[{Slot:0b}].count",44); score("maximum atteint","#m","hdv.var",14)
# tout vendre d'une pile, loin du marchand, gros montants
c("clear @s",f"data modify storage {M} types set value []",f"data remove storage {M} ventes","item replace entity @s container.0 with minecraft:coal 64"); vendre(0,64,9999999); vrai("pile entière partie","unless items entity @s container.0 *"); moi(77); c("scoreboard players set @s skycoins 2000000000"); acheter(64); score("gros achat","@s","skycoins",1990000001); nombre("64 reçus","data get entity @s Inventory[{Slot:0b}].count",64); nombre("commission",f"data get storage hdv:joueurs dus.j1.s",9847040)
moi(1); c("scoreboard players set @s skycoins 1999999999","function hdv:joueur/retour"); score("plafond","@s","skycoins",2000000000)
c("scoreboard players set @s hdv.cat 0","scoreboard players set @s hdv 13","execute positioned ~100 ~ ~ run function hdv:clic"); score("loin du marchand","@s","hdv.cat",0)
moi(1); c(f"data modify storage {M} types set value []",f"data remove storage {M} ventes",f"data remove storage {M} cours","data remove storage hdv:joueurs dus","scoreboard players set @s hdv.gagne 0","clear @s","dialog clear @s","tag @s remove hdv.ouvert")
c(f'tellraw @a ["Vérifications réussies : ",{{score:{{name:"#ok",objective:"t"}}}}," sur {n[0]}"]')
z=zipfile.ZipFile(sys.argv[1],"w"); z.writestr("pack.mcmeta",json.dumps({"pack":{"description":"essai","min_format":107,"max_format":9999}})); z.writestr("data/essai/function/tout.mcfunction","\n".join(L)+"\n"); z.close(); print(n[0],"vérifications,",len(L),"lignes")
