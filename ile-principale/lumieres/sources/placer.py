import sys;sys.path.insert(0,'/tmp/w')
from sombre import *
import json
VIDES=('air',)
OPQ_OK=re.compile('glass|slab|stairs|wall|fence|leaves|chain|bars|carpet|skull|head|pot|campfire|bone_block$^')
def prop(L,passe,n=14):
    L=L.copy()
    for _ in range(n):
        v=np.zeros_like(L)
        for ax in range(3):
            a=[slice(None)]*3;b=[slice(None)]*3;a[ax]=slice(1,None);b[ax]=slice(None,-1);a=tuple(a);b=tuple(b)
            np.maximum(v[a],L[b],out=v[a]);np.maximum(v[b],L[a],out=v[b])
        v=np.where(v>0,v-1,0).astype(np.uint8);v[~passe]=0
        np.maximum(L,v,out=L)
    return L
def placer(nom,yb,seuil,but,niveau,haut,exclu=None,coin=None):
    V,noms,BL,SL=charge(nom)
    if coin: V,BL,SL=[a[:,coin[0]:coin[1],coin[0]:coin[1]] for a in(V,BL,SL)]
    dem=V.shape[2]//2
    deb,libre,B,S,W=zones(V,noms,BL,SL,yb)
    passe=libre|np.array([bool(OPQ_OK.search(n)) for n in noms])[W]
    air=W==0
    ok=np.ones(len(noms),bool)
    if exclu: ok=np.array([not re.search(exclu,n) for n in noms])
    sol=np.zeros_like(deb); sol[1:]=ok[W[:-1]]
    cible=deb&sol&(eclat(B.astype(np.float32),S.astype(np.float32))<seuil)
    lab,n=ni.label(ni.binary_dilation(cible,iterations=1)); c=np.bincount((lab*cible).ravel(),minlength=n+1); cible&=c[lab]>=6
    L=B.copy(); poses=[]; pris=np.zeros(V.shape[:0]+W.shape,bool); rng=np.random.default_rng(1)
    for tour in range(7):
        sombre=cible&(L<but)
        if sombre.sum()<max(20,cible.sum()*.01): break
        y,z,x=np.nonzero(sombre); m=ni.uniform_filter(sombre.astype(np.float32),9)[y,z,x]+rng.random(len(y))*.001
        pr=np.zeros(W.shape,bool); src=np.zeros(W.shape,np.uint8)
        for k in np.argsort(-m):
            a,b,c_=y[k],z[k],x[k]
            if pr[a,b,c_]: continue
            h=a
            while h-a<haut and h+1<W.shape[0] and air[h+1,b,c_]: h+=1
            if h-a>=2 and h-a<haut: h-=0
            if not air[h,b,c_]: continue
            src[h,b,c_]=niveau; poses.append((int(c_-dem),int(h+yb[0]-64),int(b-dem)))
            pr[max(0,a-5):a+6,max(0,b-7):b+8,max(0,c_-7):c_+8]=True
        L=np.maximum(L,prop(src,passe,niveau-1))
    poses=sorted(set(poses)); r=L[cible]
    print(nom,'cases sombres',int(cible.sum()),'lumières',len(poses),'restent sous',but,':',int((r<but).sum()),'(%.1f%%)'%((r<but).mean()*100),'niveau médian',np.median(r),'max',r.max(),'éclat',round(float(eclat(B[cible].astype(float),S[cible].astype(float)).mean()),2),'->',round(float(eclat(r.astype(float),S[cible].astype(float)).mean()),2), 'boite',[ (min(p[k] for p in poses),max(p[k] for p in poses)) for k in range(3)])
    json.dump(poses,open(f'/tmp/w/{nom}.json','w')); return poses
if __name__=='__main__':
    q=sys.argv[1]
    if q=='p': placer('pierrame',(60,300),.35,7,11,5)
    if q=='g': placer('gloutonnoir',(60,330),.35,7,14,4)
    if q=='i': placer('ile_principale',(100,440),.3,6,12,4,'wool|concrete|terracotta|glass',(192,832))
