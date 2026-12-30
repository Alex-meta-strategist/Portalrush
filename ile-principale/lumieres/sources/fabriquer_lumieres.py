"""Fabrique les lumières invisibles : portalrush-lumieres.zip (île principale), gloutonnoir.zip, et un fond moins noir sans shader."""
import json,zipfile,hashlib,re,sys
from pathlib import Path
D=Path('/mnt/user-data/uploads/PortalRush/serveur-horizon'); S=Path('/tmp/out')
def zipper(c,f):
    with zipfile.ZipFile(c,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for n in sorted(f): z.writestr(zipfile.ZipInfo(n,(2026,1,1,0,0,0)),f[n] if isinstance(f[n],bytes) else f[n].encode(),zipfile.ZIP_DEFLATED)
# --- île principale
P=json.load(open('/tmp/w/ile_principale.json')); N=12; ver=hashlib.sha1(json.dumps(P).encode()).hexdigest()[:10]
T={}
for x,y,z in P: T.setdefault((x>>5,z>>5),[]).append((x,y,z))
O='execute in minecraft:overworld '
F={}
ordre=sorted(T)
for quoi in('poser','retirer'):
    for k,(a,b) in enumerate(ordre,1):
        moi=f'lumieres:{quoi}/{k}'; x0,z0=a*32,b*32; x1,z1=x0+31,z0+31
        L=[O+f'run forceload add {x0} {z0} {x1} {z1}']+[O+f'unless loaded {x} 300 {z} run return run schedule function {moi} 10t replace' for x in(x0,x1) for z in(z0,z1)]
        L+=[O+(f'if block {x} {y} {z} #minecraft:air run setblock {x} {y} {z} minecraft:light[level={N}]' if quoi=='poser' else f'if block {x} {y} {z} minecraft:light[level={N}] run setblock {x} {y} {z} minecraft:air') for x,y,z in T[a,b]]
        L+=[O+f'run forceload remove {x0} {z0} {x1} {z1}']
        if a in(-1,0) and b in(-1,0): L+=['# Le moteur des donjons a besoin de ce coin chargé en permanence.',O+'run forceload add -1 -1 0 0']
        L+=[f'schedule function lumieres:{quoi}/{k+1 if k<len(ordre) else "fin"} 2t replace']
        F[f'{quoi}/{k}']=L
F['poser/fin']=[f'data modify storage lumieres:etat version set value "{ver}"','tellraw @a {text:"Les zones sombres de l\'île principale sont éclairées.",color:"green"}']
F['retirer/fin']=['data modify storage lumieres:etat version set value "retiree"','tellraw @a {text:"Les lumières ajoutées sont enlevées.",color:"yellow"}']
F['charger']=['# Au chargement : pose les lumières une seule fois, après les portails des donjons.',f'execute if data storage lumieres:etat {{version:"{ver}"}} run return 0','execute if data storage lumieres:etat {version:"retiree"} run return 0','schedule function lumieres:poser/1 120s replace']
F['installer']=['function lumieres:poser/1']; F['enlever']=['# /function lumieres:enlever : remet le noir comme avant','function lumieres:retirer/1']
pk={'pack.mcmeta':json.dumps({"pack":{"description":"PortalRush : lumières invisibles dans les zones trop sombres de l'île principale","min_format":107,"max_format":9999}},ensure_ascii=False),'data/minecraft/tags/function/load.json':'{"values": ["lumieres:charger"]}'}
for n,l in F.items(): pk[f'data/lumieres/function/{n}.mcfunction']='\n'.join(l)+'\n'
zipper(S/'portalrush-lumieres.zip',pk); print('île principale',len(P),'lumières',len(ordre),'carrés')
# --- Gloutonnoir
G=json.load(open('/tmp/w/gloutonnoir.json')); f={}
with zipfile.ZipFile(D/'donjon/telechargements/gloutonnoir.zip') as z:
    for i in z.infolist():
        if not i.is_dir(): f[i.filename]=z.read(i)
R=next(iter(f)).split('/')[0]+'/'
k=R+'datapacks/gloutonnoir-terrain/data/gloutonnoir/function/terrain/decor.mcfunction'
t=f[k].decode(); assert t.count('\nkill @e[type=minecraft:armor_stand')==1
lum='\n# Lumières invisibles dans les endroits trop sombres (seulement là où il y a de l\'air).\n'+'\n'.join(f'execute if block {x} {y} {z} #minecraft:air run setblock {x} {y} {z} minecraft:light[level=14]' for x,y,z in G)
f[k]=t.replace('\nkill @e[type=minecraft:armor_stand',lum+'\nkill @e[type=minecraft:armor_stand',1).encode()
n=0
for a in f:
    if '/poses/' in a and a.endswith('.mcfunction') and b'if block' in f[a]:
        b=re.sub(rb'(if block ~ ~-[\d.]+ ~ )#minecraft:air( run tp)',rb'\1#gloutonnoir:sous_le_corps\2',f[a]); n+=b!=f[a]; f[a]=b
f[R+'datapacks/gloutonnoir-monstres/data/gloutonnoir/tags/block/sous_le_corps.json']=b'{"values": ["#minecraft:air", "minecraft:light"]}\n'
zipper(S/'gloutonnoir.zip',f); print('gloutonnoir',len(G),'lumières,',n,'poses corrigées')
# --- sans shader
j=json.loads((D/'programme/monde_vide/ile.json').read_text()); j['ambient_light']=.1; j['attributes']['minecraft:visual/ambient_light_color']='#2a2a2a'
(S/'ile.json').write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
with zipfile.ZipFile(D/'world/datapacks/portalrush-hauteur.zip') as z: h={i:z.read(i) for i in z.namelist() if not i.endswith('/')}
j=json.loads(h['data/minecraft/dimension_type/overworld.json']); j['ambient_light']=.1; j['attributes']['minecraft:visual/ambient_light_color']='#2a2a2a'
h['data/minecraft/dimension_type/overworld.json']=json.dumps(j,indent=2); zipper(S/'portalrush-hauteur.zip',h)
