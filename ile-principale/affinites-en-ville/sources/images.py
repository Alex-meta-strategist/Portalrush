"""Dessine les images du pack : la peau des mannequins et la roue des affinités.  python images.py <dossier des icônes affinites/textures/font>"""
import math, random, sys
from pathlib import Path
from PIL import Image, ImageDraw
ICI=Path(__file__).resolve().parent; S=ICI/'textures/assets/academie'; IC=Path(sys.argv[1]); h=random.Random(5)
# ---- la peau : toile de jute cousue, ficelle, paille aux mains et aux pieds
p=Image.new('RGBA',(64,64)); d=p.load()
def zone(x,y,l,ht,c=(214,178,120)):
    for i in range(x,x+l):
        for j in range(y,y+ht):
            v=h.randint(-9,9)+(6 if (i+j)%2 else -6); d[i,j]=tuple(max(0,min(255,k+v)) for k in c)+(255,)
def boite(u,v,l,ht,pr,c=(214,178,120)): zone(u+pr,v,2*l,pr,c); zone(u,v+pr,2*(pr+l),ht,c)
def bande(u,v,l,ht,pr,y0,y1,c):
    for i in range(u,u+2*(pr+l)):
        for j in range(v+pr+y0,v+pr+y1): k=h.randint(-10,10); d[i,j]=tuple(max(0,min(255,q+k)) for q in c)+(255,)
boite(0,0,8,8,8,(224,190,134)); boite(16,16,8,12,4); FIC=(146,98,52); PAI=(240,205,84)
bande(0,0,8,8,8,7,8,FIC); bande(16,16,8,12,4,9,10,FIC)
for u,v in((40,16),(32,48),(0,16),(16,48)): boite(u,v,4,12,4); bande(u,v,4,12,4,8,9,FIC); bande(u,v,4,12,4,9,12,PAI)
X=(70,44,26,255)
for cx in(9,13):
    for a,b in((0,0),(1,1),(0,1),(1,0)): d[cx+a,11+b]=X
for a in range(9,15): d[a,14]=X if a%2 else (120,78,44,255)
for j in range(20,29,2): d[23,j]=X; d[24,j]=X
(S/'textures/entity').mkdir(parents=True,exist_ok=True); p.save(S/'textures/entity/mannequin.png')
# ---- la roue
C={'nether':(255,122,51),'end':(197,139,255),'sift':(255,143,168),'sculk':(47,214,220)}
N=192; r=Image.new('RGBA',(N,N)); g=ImageDraw.Draw(r); c=N/2; R=66
pos={'nether':(-1,-1),'end':(1,-1),'sift':(1,1),'sculk':(-1,1)}; k=60
P={e:(c+a*k,c+b*k) for e,(a,b) in pos.items()}; ordre=['nether','end','sift','sculk']
for i,e in enumerate(ordre):
    (x0,y0),(x1,y1)=P[e],P[ordre[(i+1)%4]]; L=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/L,(y1-y0)/L; nx,ny=-uy,ux
    a,b,t=36,L-54,L-35; q=lambda s,w:(x0+ux*s+nx*w,y0+uy*s+ny*w)
    for ex,co in((3,(20,18,28,255)),(0,C[e]+(255,))): g.polygon([q(a-ex,-5-ex),q(b,-5-ex),q(b-ex*.4,-14-ex*1.6),q(t+ex*1.6,0),q(b-ex*.4,14+ex*1.6),q(b,5+ex),q(a-ex,5+ex)],fill=co)
for e,(x,y) in P.items():
    g.ellipse([x-31,y-31,x+31,y+31],fill=(20,18,28,255)); g.ellipse([x-28,y-28,x+28,y+28],fill=C[e]+(255,)); g.ellipse([x-23,y-23,x+23,y+23],fill=(248,244,236,255))
    o=Image.open(IC/f'{e}.png').convert('RGBA').resize((36,36),0); r.alpha_composite(o,(int(x-18),int(y-18)))
(S/'textures/font').mkdir(parents=True,exist_ok=True); r.save(S/'textures/font/roue.png'); r.resize((576,576),0).save('/tmp/lab/ac/roue_x3.png'); p.resize((384,384),0).save('/tmp/lab/ac/peau_x6.png')
import json; (S/'font').mkdir(exist_ok=True); (S/'font/images.json').write_text(json.dumps({"providers":[{"type":"bitmap","file":"academie:font/roue.png","height":192,"ascent":192,"chars":["\ue200"]}]}))
