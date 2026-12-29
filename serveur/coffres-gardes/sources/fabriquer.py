"""Coffres gardés : fabrique portalrush-coffres-gardes.zip et les textures des icônes.
python3 fabriquer.py DOSSIER_DU_SERVEUR SORTIE     (lit donjon/<île>/ile.json et les noms des monstres dans leurs datapacks)
À relancer quand une île est ajoutée ou que ses coffres ou ses monstres bougent."""
import json,glob,math,re,sys,zipfile,pathlib,shutil
from icones import I as DESSINS, icone
SERV,SORTIE=map(pathlib.Path,sys.argv[1:3])
# Réglages
LOIN=50            # au-delà, un coffre reste libre
HAUTEUR=2.5        # un étage d'écart compte plus qu'une distance à plat
ETAGE={'gloutonnoir':8}  # étages d'écart permis (16 sinon) : à Gloutonnoir on descend sans pouvoir remonter
PRES_CHEF=12       # dans l'arène du chef, un monstre ordinaire ne garde un coffre que s'il est à moins de 12 blocs
PAS_GARDIENS={'clignombre':({'guettepierre'},25)}   # statues : seule une pioche les blesse, et les pioches sont dans ces coffres
LIBRES={'clignombre':{'oriel'}}                     # salle secrète : l'énigme suffit
NOMS={}
def gardien(d,c):
    exclus,loin=PAS_GARDIENS.get(d['id'],(set(),LOIN)); P=d['postes']; ch=d['chef']; z=ch['zone']
    if c['contenu'] in LIBRES.get(d['id'],()): return None
    t=lambda p:math.sqrt((p['x']-c['x']-.5)**2+(p['z']-c['z']-.5)**2+(HAUTEUR*(p['y']-c['y']))**2)
    R=sorted((t(p),n) for n,p in enumerate(P) if p['monstre'] not in exclus)
    tous=R; R=[(a,n) for a,n in R if abs(P[n]['y']-c['y'])<=ETAGE.get(d['id'],16)]
    chefs=[(a,n) for a,n in tous if P[n]['monstre']==ch['monstre'] or P[n]['monstre'] in d.get('chefs',()) or (d['id']=='couveciel' and P[n]['monstre']=='pteroi')]
    if chefs and (c['contenu'].startswith(ch['monstre']) or c['contenu']=='couple'): return chefs[0]   # le butin du chef est gardé par le chef
    if math.dist((c['x'],c['z']),(z['x'],z['z']))<=z['rayon'] and abs(c['y']-z['y'])<=20 and chefs and (not R or R[0][0]>PRES_CHEF): return chefs[0]
    return R[0] if R and R[0][0]<=loin else None
def nom(ile,m):
    for f in glob.glob(f'{SERV}/donjon/{ile}/datapacks/**/function/monstres/{m}/creer.mcfunction',recursive=True):
        r=re.search(r'CustomName:(?:\{text:)?"([^"]+)"',open(f,encoding='utf8').read())
        if r: return r[1]
    return m.capitalize()
F={}; T={}; iles=[]; monstres=set()
def f(n,*l): F[f'data/coffres/function/{n}.mcfunction']='\n'.join(l)+'\n'
SEL='@e[type=minecraft:item_display,tag=coffres.icone,distance=..2]'
for g in sorted(glob.glob(f'{SERV}/donjon/*/ile.json')):
    d=json.load(open(g,encoding='utf8')); ile=d['id']; iles.append(ile); L=[]; print('##',ile)
    for i,c in enumerate(d['coffres']):
        r=gardien(d,c); ou=(c['x'],c['y'],c['z'])
        if not r: print('  ',ou,c['contenu'],'libre'); continue
        a,n=r; p=d['postes'][n]; m=p['monstre']; N=nom(ile,m); print('  ',ou,c['contenu'],'<-',N,f'p{n}',round(a,1),'dy',round(p['y']-c['y']))
        ic=m if m in DESSINS else 'defaut'; monstres.add(ic)
        L.append(f'execute positioned {ou[0]+.5} {ou[1]} {ou[2]+.5} if entity @a[gamemode=!spectator,distance=..40] run function coffres:{ile}/{i} with storage coffres:t c')
        f(f'{ile}/{i}','execute unless block ~ ~ ~ minecraft:chest run return 0',
          'scoreboard players operation #libre coffres.var = #tout coffres.var',
          f'$execute if score #$(k).p{n} {ile}.etat matches 2 run scoreboard players set #libre coffres.var 1',
          'execute if score #libre coffres.var matches 1.. run return run function coffres:ouvrir',
          f'execute unless data block ~ ~ ~ lock run data merge block ~ ~ ~ {{lock:{{items:"minecraft:command_block"}},CustomName:{{text:"Gardé par {N} : coffre"}}}}',
          f'execute unless entity {SEL} run function coffres:poser {{icone:"{ic}"}}',
          f'execute as @e[type=minecraft:item_display,tag=moteur.racine,tag=gardes.poste,distance=0..,scores={{gardes.poste={n},moteur.mort=0}}] at @s if entity @a[distance=..32] run function coffres:signe')
    f(f'ile/{ile}',*L)
f('charger','scoreboard objectives add coffres.var dummy')
f('tick','scoreboard players add #t coffres.var 1','execute if score #t coffres.var matches ..9 run return 0','scoreboard players set #t coffres.var 0',
  'execute unless data storage donjons:etat actifs[0] run return 0','execute store result score #niveau coffres.var run difficulty',
  'data modify storage coffres:t l set from storage donjons:etat actifs','function coffres:copie')
f('copie','data modify storage coffres:t c set from storage coffres:t l[0]','data remove storage coffres:t l[0]','function coffres:une with storage coffres:t c','execute if data storage coffres:t l[0] run function coffres:copie')
f('une','# Donjon fini ou difficulté paisible : tous les coffres sont ouverts.','scoreboard players set #tout coffres.var 0','execute if score #niveau coffres.var matches 0 run scoreboard players set #tout coffres.var 1',
  '$execute if data storage donjons:etat actifs[{d:"$(d)",f:"$(ile)/tick_fini"}] run scoreboard players set #tout coffres.var 1',
  '$execute in $(d) positioned 0 0 0 run function coffres:ile/$(ile)')
f('poser','$summon minecraft:item_display ~ ~1.35 ~ {Tags:["coffres.icone"],billboard:"center",brightness:{sky:15,block:15},view_range:0.6f,item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"coffres:$(icone)"}},item_display:"none",transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.7f,0.7f,0.7f],right_rotation:[0f,0f,0f,1f]}}')
f('ouvrir',f'execute unless entity {SEL} unless data block ~ ~ ~ lock run return 0',f'kill {SEL}','data remove block ~ ~ ~ lock','data remove block ~ ~ ~ CustomName',
  'playsound minecraft:block.trial_spawner.open_shutter block @a[distance=..40] ~ ~ ~ 1.5 1.2','playsound minecraft:block.chest.locked block @a[distance=..40] ~ ~ ~ 1 1.6','particle minecraft:wax_on ~ ~1 ~ 0.35 0.35 0.35 0 14')
f('signe','particle minecraft:wax_on ~ ~2.2 ~ 0.25 0.15 0.25 0 2 normal @a[distance=..32]')
J=lambda x:json.dumps(x,ensure_ascii=False)
F['pack.mcmeta']=J({'pack':{'description':'PortalRush : coffres gardés par le monstre le plus proche','min_format':107,'max_format':9999}})
F['data/minecraft/tags/function/load.json']=J({'values':['coffres:charger']}); F['data/minecraft/tags/function/tick.json']=J({'values':['coffres:tick']})
SORTIE.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile(SORTIE/'portalrush-coffres-gardes.zip','w',zipfile.ZIP_DEFLATED) as z:
    for n in sorted(F): z.writestr(zipfile.ZipInfo(n,(2026,1,1,0,0,0)),F[n])
A=SORTIE/'textures/assets/coffres'; shutil.rmtree(A,ignore_errors=True)
for s in('items','models/item','textures/item'): (A/s).mkdir(parents=True)
for m in sorted(monstres|{'defaut'}):
    icone(m).save(A/f'textures/item/{m}.png'); (A/f'items/{m}.json').write_text(J({'model':{'type':'minecraft:model','model':f'coffres:item/{m}'}})); (A/f'models/item/{m}.json').write_text(J({'parent':'minecraft:item/generated','textures':{'layer0':f'coffres:item/{m}'}}))

print(len(F),'fichiers,',len(monstres),'icônes')
