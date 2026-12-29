"""Fabrique le dossier à poser dans programme/textures/assets : images 16x16, modèles, arc animé, icônes de l'hôtel des ventes."""
import json,sys,shutil
from pathlib import Path
from pixels import G,TAILLE,dessin,arc_tendu
S=Path(sys.argv[1]); shutil.rmtree(S,ignore_errors=True)
def ec(p,o):
    p.parent.mkdir(parents=True,exist_ok=True)
    o.save(p) if hasattr(o,'save') else p.write_text(json.dumps(o,separators=(',',':')))
def tenue(e):
    # tenue des épées du jeu, agrandie en gardant la poignée dans la main
    # seulement vu de l'extérieur : à la première personne, la taille des épées du jeu suffit et ne cache pas la vue
    t=.85*(e-1)
    return {c:dict(rotation=[0,s*90,-s*55],translation=[0,round(4+6.27*t,2),round(.5-1.1*t,2)],scale=[round(.85*e,3)]*3) for c,s in (('thirdperson_righthand',-1),('thirdperson_lefthand',1))}
for n in G:
    ile,c=n.split(':'); A=S/'assets'/ile; T=TAILLE.get(n,1)
    ec(A/f'textures/item/{c}.png',dessin(n))
    m={'parent':'minecraft:item/'+{'plat':'generated','arc':'bow'}.get(T,'handheld'),'textures':{'layer0':f'{ile}:item/{c}'}}
    if isinstance(T,(int,float)) and T!=1: m['display']=tenue(T)
    ec(A/f'models/item/{c}.json',m)
n='rosepine:armes/arc_meduse'; A=S/'assets/rosepine'
for k in range(3):
    ec(A/f'textures/item/armes/arc_meduse_tendu_{k}.png',dessin(n,arc_tendu(k+1)))
    ec(A/f'models/item/armes/arc_meduse_tendu_{k}.json',{'parent':'minecraft:item/bow','textures':{'layer0':f'rosepine:item/armes/arc_meduse_tendu_{k}'}})
M=lambda s:{'type':'minecraft:model','model':'rosepine:item/armes/arc_meduse'+s}
ec(A/'items/armes/arc_meduse.json',{'model':{'type':'minecraft:condition','property':'minecraft:using_item','on_false':M(''),'on_true':{'type':'minecraft:range_dispatch','property':'minecraft:use_duration','scale':.05,'entries':[{'threshold':.65,'model':M('_tendu_1')},{'threshold':.9,'model':M('_tendu_2')}],'fallback':M('_tendu_0')}}})
for n in G:
    ile,c=n.split(':')
    if ile in('pierrame','golems','rosepine','gloutonnoir'): ec(S/f'assets/hdv/textures/objet/{ile}_{c.split("/")[1]}.png',dessin(n))
print(sum(f.is_file() for f in S.rglob('*')),'fichiers')
