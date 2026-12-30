"""rendu à plat (de face) d'un ou plusieurs os d'un monstre, pour en tirer une icône"""
import json,glob,math,numpy as np
from PIL import Image
R='/home/user/srv2/donjon'
def modele(ile,m,os):
    a=glob.glob(f'{R}/{ile}/resourcepacks/*/assets')[0]; d=json.load(open(f'{a}/{ile}/models/item/monstres/{m}/{os}.json')); T={}
    for k,v in d['textures'].items():
        v=v['sprite'] if isinstance(v,dict) else v
        if v.startswith('#'): continue
        ns,p=v.split(':') if ':' in v else ('minecraft',v)
        try: T[k]=np.array(Image.open(f'{a}/{ns}/textures/{p}.png').convert('RGBA'))
        except FileNotFoundError: pass
    return d,T
COINS={'north':((1,1,0),(0,1,0),(0,0,0),(1,0,0)),'south':((0,1,1),(1,1,1),(1,0,1),(0,0,1)),'west':((0,1,0),(0,1,1),(0,0,1),(0,0,0)),'east':((1,1,1),(1,1,0),(1,0,0),(1,0,1)),'up':((0,1,0),(1,1,0),(1,1,1),(0,1,1)),'down':((0,0,1),(1,0,1),(1,0,0),(0,0,0))}
def quads(d,T,dec=(0,0,0)):
    for e in d['elements']:
        f,t=np.array(e['from'],float),np.array(e['to'],float); r=e.get('rotation'); M=np.eye(3); o=np.zeros(3)
        if r:
            o=np.array(r.get('origin',[0,0,0]),float)
            A=[(r['axis'],r['angle'])] if 'axis' in r else [(k,r.get(k,0)) for k in 'zyx'][::1]
            for ax,an in A:
                c,s=math.cos(math.radians(an)),math.sin(math.radians(an)); K={'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax]; M=M@np.array(K)
        for n,F in e['faces'].items():
            k=F['texture'].lstrip('#')
            if k not in T: continue
            P=[M@(f+(t-f)*np.array(c)-o)+o+np.array(dec) for c in COINS[n]]
            yield P,F.get('uv',[0,0,16,16]),F.get('rotation',0),T[k]
def rendre(Q,vue=(0,0),px=12,ombre=True):
    ya,pi=[math.radians(v) for v in vue]; V=np.array([[1,0,0],[0,math.cos(pi),-math.sin(pi)],[0,math.sin(pi),math.cos(pi)]])@np.array([[math.cos(ya),0,math.sin(ya)],[0,1,0],[-math.sin(ya),0,math.cos(ya)]])
    Q=[([V@p for p in P],u,r,t) for P,u,r,t in Q]; A=np.array([p for P,*_ in Q for p in P]); mi,ma=A.min(0),A.max(0); W=int((ma[0]-mi[0])*px)+2; H=int((ma[1]-mi[1])*px)+2
    I=np.zeros((H,W,4),np.uint8); Z=np.full((H,W),1e9)
    for P,u,r,t in Q:
        a,b,d=P[0],P[1]-P[0],P[3]-P[0]; no=np.cross(b,d); n=np.linalg.norm(no)
        if n<1e-6: continue
        nx=no/n; lum=min(1,.62+.38*abs(nx[2])+.12*abs(nx[1])) if ombre else 1
        na,nb=int(np.linalg.norm(b)*px*1.6)+2,int(np.linalg.norm(d)*px*1.6)+2; s,q=np.meshgrid((np.arange(na)+.5)/na,(np.arange(nb)+.5)/nb)
        X=a[0]+s*b[0]+q*d[0]; Y=a[1]+s*b[1]+q*d[1]; D=a[2]+s*b[2]+q*d[2]
        ss,qq=s,q
        for _ in range(int(r)//90): ss,qq=qq,1-ss
        h,w=t.shape[:2]; hh=min(h,w) ; tx=np.clip(((u[0]+(u[2]-u[0])*ss)/16*w).astype(int),0,w-1); ty=np.clip(((u[1]+(u[3]-u[1])*qq)/16*hh).astype(int),0,h-1); C=t[ty,tx]
        xi=np.clip(((ma[0]-X)*px).astype(int),0,W-1); yi=np.clip(((ma[1]-Y)*px).astype(int),0,H-1); ok=C[...,3]>100
        for i,k,dz,c in zip(yi[ok],xi[ok],D[ok],C[ok]):
            if dz<Z[i,k]: Z[i,k]=dz; I[i,k]=[*(c[:3]*lum).astype(np.uint8),255]
    return Image.fromarray(I)
