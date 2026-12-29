"""2D dans l'inventaire, 3D ailleurs, en plus petit. python construire3d.py <sortie> <dossier des îles dézippées>
Le dessin 2D va dans item/icones/, l'arme 3D garde son nom et sa texture d'origine (dans le zip de l'île) ; seule sa tenue change."""
import json,sys,shutil
from pathlib import Path
from pixels import G,dessin,arc_tendu
from mesure import bornes
from vue1 import coins,cadre
S,Z=Path(sys.argv[1]),Path(sys.argv[2]); shutil.rmtree(S,ignore_errors=True)
M1,M3=(-.6,-1.2,-3.2),(0,-1.36,1.45)      # la main, d'après dessiner_armes.py
# longueur voulue, en seizièmes de bloc : (vue par les autres, première personne)
EPEE,LOURD,LONG=(20,10),(22,9.5),(25,11.5)
V={'tube_lubrifiant':(8,5),'tete_meduse':(8.5,5.5),'sanguine':(6,4),'cle_videfer':(10,6.5),'arc_meduse':(20,12.5)}
V.update({k:LOURD for k in 'masse grande_ventouse marteau_graveternel poing_cognegres patte_gargouffre tranchoir hache_tonnebraise massue_briseos labrys lame_orabraise lame_gravee canne_a_colle sceptre_seve'.split()})
V.update({k:LONG for k in 'patte_crachesoie pique_menhir couvert epieu_chasse baton_murmurant baton_cendrorage'.split()})
def ec(p,o):
    p.parent.mkdir(parents=True,exist_ok=True)
    o.save(p) if hasattr(o,'save') else p.write_text(json.dumps(o,separators=(',',':')))
def reduire(d,k,point):
    d['translation']=[round(m+(t-m)*k,2) for t,m in zip(d['translation'],point)]; d['scale']=[round(x*k,3) for x in d['scale']]
def modele2d(ile,c): return {'type':'minecraft:model','model':f'{ile}:item/icones/{c}'}
def a_droite(m,x):
    """Première personne : deux fois plus grand (le créateur, 29/12 09:20Z) et en bas à droite (le créateur, 08:48Z).
    Centre à 0,86, bord gauche à 0,38 au moins ; haut à 0,03 au plus (juste au-dessus du milieu de l'écran) ; le manche sort par le bas."""
    P=coins(m); D=m['display']; d=D['firstperson_righthand']; t0=list(d['translation'])
    for q in('firstperson_righthand','firstperson_lefthand'): D[q]['scale']=[round(v*2,3) for v in D[q]['scale']]
    for _ in range(12):
        a,b=cadre(P,d); h=b[1]-a[1]
        d['translation'][0]+=(min(1.,max(.86,.38+(b[0]-a[0])/2))-(a[0]+b[0])/2)*16; d['translation'][1]+=(min(-.07 if x=='arc_meduse' else .03,h-.52)-b[1])*16
    d['translation']=[round(v,2) for v in d['translation']]
    g=D['firstperson_lefthand']['translation']      # la main gauche est le miroir : mêmes décalages
    for i in range(3): g[i]=round(g[i]+d['translation'][i]-t0[i],2)
for n in G:
    ile,c=n.split(':'); x=c.split('/')[1]; A=S/'assets'/ile
    src=next((Z/ile).glob(f'*/resourcepacks/*/assets/{ile}/models/item/{c}.json')); m=json.loads(src.read_text())
    a,b=bornes(m); L=max(b-a); t3,t1=V.get(x,EPEE)
    for q,d in m['display'].items():
        e=d['scale'][0]
        if q[:5]=='third': reduire(d,min(1,t3/(L*e)),M3)
        elif q[:5]=='first': reduire(d,min(1,t1/(L*e)),M1)
        if q[:5]=='first' and x=='tete_meduse': d['translation'][1]=round(d['translation'][1]+3.2,2)   # sinon on ne voit que les serpents
        if q=='ground': reduire(d,.7,(0,4,0))
        elif q=='fixed': reduire(d,.8,(0,0,0))
    a_droite(m,x)
    ec(A/f'models/item/{c}.json',m)
    ec(A/f'textures/item/icones/{x}.png',dessin(n))
    ec(A/f'models/item/icones/{x}.json',{'parent':'minecraft:item/generated','textures':{'layer0':f'{ile}:item/icones/{x}'}})
    dedans=modele2d(ile,x)
    if x=='arc_meduse':
        for k in range(3):
            ec(A/f'textures/item/icones/{x}_tendu_{k}.png',dessin(n,arc_tendu(k+1)))
            ec(A/f'models/item/icones/{x}_tendu_{k}.json',{'parent':'minecraft:item/generated','textures':{'layer0':f'{ile}:item/icones/{x}_tendu_{k}'}})
        T=lambda k:modele2d(ile,f'{x}_tendu_{k}')
        dedans={'type':'minecraft:condition','property':'minecraft:using_item','on_false':dedans,'on_true':{'type':'minecraft:range_dispatch','property':'minecraft:use_duration','scale':.05,'entries':[{'threshold':.65,'model':T(1)},{'threshold':.9,'model':T(2)}],'fallback':T(0)}}
    ec(A/f'items/{c}.json',{'model':{'type':'minecraft:select','property':'minecraft:display_context','cases':[{'when':'gui','model':dedans}],'fallback':{'type':'minecraft:model','model':f'{ile}:item/{c}'}}})
    if ile in('pierrame','golems','rosepine','gloutonnoir'): ec(S/f'assets/hdv/textures/objet/{ile}_{x}.png',dessin(n))
print(sum(f.is_file() for f in S.rglob('*')),'fichiers')
