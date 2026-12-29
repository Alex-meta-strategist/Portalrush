"""Image calculée des objets tenus en première personne, sur écran large (2,39)."""
import json,glob,sys
from pathlib import Path
from PIL import Image,ImageDraw
from vue1 import *
F={'north':((1,1,0),(0,1,0),(0,0,0),(1,0,0)),'south':((0,1,1),(1,1,1),(1,0,1),(0,0,1)),'west':((0,1,0),(0,1,1),(0,0,1),(0,0,0)),'east':((1,1,1),(1,1,0),(1,0,0),(1,0,1)),'up':((0,1,0),(1,1,0),(1,1,1),(0,1,1)),'down':((0,0,1),(1,0,1),(1,0,0),(0,0,0))}
O={'up':1,'down':.55,'north':.8,'south':.8,'east':.65,'west':.65}
def tex(ref):
    a,b=ref.split(':'); f=[g for r in('z','pose3/assets/..') for g in glob.glob(f'/tmp/w/{r}/**/assets/{a}/textures/{b}.png',recursive=True)]
    return np.array(Image.open(f[0]).convert('RGBA'))
def rendre(j,W=1147,H=480):
    im=np.zeros((H,W,3),np.uint8); im[:]=(150,190,235); im[H//2:]=(150,150,150); Z=np.full((H,W),9e9); d=j['display']['firstperson_righthand']
    T={k:tex(v) for k,v in j['textures'].items() if v[0]!='#' and not v.startswith('minecraft')}; k=H/2/.504
    M=R(*d['rotation']); ombre={}
    for e in j['elements']:
        a,b=np.array(e['from'],float),np.array(e['to'],float); r=e.get('rotation')
        for n,f in e['faces'].items():
            t=T.get(f['texture'].lstrip('#')); 
            if t is None: continue
            q=np.array([[ (a,b)[c[i]][i] for i in range(3)] for c in F[n]])
            if r:
                o=np.array(r['origin'],float); rot=[0,0,0]
                if 'axis' in r: rot['xyz'.index(r['axis'])]=r['angle']
                else: rot=[r.get(c,0) for c in 'xyz']
                q=(q-o)@modele.tourner(rot)[:3,:3].T+o
            v=((q/16-.5)*np.array(d['scale']))@M.T+np.array(d['translation'])/16+[.56,-.52,-.72]
            N=140; s,u=np.meshgrid((np.arange(N)+.5)/N,(np.arange(N)+.5)/N)
            p=v[0]+s[...,None]*(v[1]-v[0])+u[...,None]*(v[3]-v[0]); z=-p[...,2]; ok=z>.05
            X=(W/2+p[...,0]/z*.72*k).astype(int); Y=(H/2-p[...,1]/z*.72*k).astype(int)
            uv=f.get('uv',[0,0,16,16]); S=s; U=u
            for _ in range(int(f.get('rotation',0))//90): S,U=U,1-S
            h,w=t.shape[:2]; c=t[np.clip(((uv[1]+U*(uv[3]-uv[1]))/16*h).astype(int),0,h-1),np.clip(((uv[0]+S*(uv[2]-uv[0]))/16*w).astype(int),0,w-1)]
            ok&=(X>=0)&(X<W)&(Y>=0)&(Y<H)&(c[...,3]>10)
            for x,y,zz,cc in zip(X[ok],Y[ok],z[ok],c[ok]):
                if zz<Z[y,x]: Z[y,x]=zz; im[y,x]=cc[:3]*O[n]
    return Image.fromarray(im)
if __name__=='__main__':
    L=[f for f in sorted(glob.glob('/tmp/w/pose3/assets/*/models/item/*/*.json')) if 'elements' in open(f).read()]
    o=Image.new('RGB',(6*382,6*160+0))
    for i,f in enumerate(L):
        m=rendre(json.load(open(f))); g=ImageDraw.Draw(m)
        for s in(-1,1): g.line([(573+s*427,0),(573+s*427,480)],fill=(255,0,0))
        g.text((8,8),Path(f).stem,fill=(0,0,0),font_size=34); g.line([(563,240),(583,240)],fill=(255,255,255),width=2); g.line([(573,230),(573,250)],fill=(255,255,255),width=2)
        o.paste(m.resize((382,160)),(i%6*382,i//6*160))
        if Path(f).stem in('lame_orabraise',): m.save('/tmp/w/lame.png')
    o.save(sys.argv[1])
