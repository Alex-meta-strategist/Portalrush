import sys,numpy as np,re
import scipy.ndimage as ni
PASS=re.compile(r'^(air|water|light$|light\[|.*(carpet|torch|lantern|vine|short_|tall_grass|fern|flower|_bush|petals|button|rail|sign|banner|cobweb|candle|chain|kelp|seagrass|roots|sapling|snow$|snow\[layers=1|poppy|dandelion|tulip|orchid|bluet|daisy|allium|peony|lilac|rose_bush|rod|cluster|amethyst_bud|glow_lichen|eyeblossom|pressure_plate|tripwire|string|redstone_wire|lever|mushroom$|sprouts|fungus|structure_void).*)')
def charge(i):
    z=np.load(f'/tmp/w/{i}.npz',allow_pickle=False); noms=list(z['noms']); return z['V'],noms,z['BL'],z['SL']
def eclat(bl,sl,cave=2.0,g=.5,expo=1.0):
    x,y=bl/15,sl/15
    xm=(x**8*(2.8-.6*g+1)+x*(2.8+.6*g-1))**2.25
    ym=y*y*(3-2*y)
    amb=.62
    m=(.005625+g*.043)*cave*.5*(1-ym)
    return expo*np.sqrt(xm*.115+(amb*ym)**2+m)       # .115 : gris moyen de blocklightCol
def zones(V,noms,BL,SL,yb):
    p=np.array([bool(PASS.match(n)) for n in noms])
    V=V[yb[0]:yb[1]];BL=BL[yb[0]:yb[1]];SL=SL[yb[0]:yb[1]]
    libre=p[V]; deb=libre.copy(); deb[1:-1]&=libre[2:]&~libre[:-2]; deb[[0,-1]]=False
    eau=np.array([n.startswith('water') for n in noms])[V]
    deb&=~eau
    lab,n=ni.label(libre); ext=lab[-1,0,0]; deb&=lab==ext
    return deb,libre,BL,SL,V
if __name__=='__main__':
    for i,yb in(('pierrame',(60,300)),('golems',(60,300)),('rosepine',(60,260)),('gloutonnoir',(60,330)),('ile_principale',(100,440))):
        V,noms,BL,SL=charge(i)
        if i=='ile_principale': V,BL,SL=[a[:,192:832,192:832] for a in(V,BL,SL)]
        deb,libre,B,S,_=zones(V,noms,BL,SL,yb)
        e=eclat(B[deb].astype(float),S[deb].astype(float)); t=len(e)
        h=np.histogram(e,[0,.2,.25,.3,.35,.4,.5,.7,2])[0]
        print(i,'debout',t,'part par éclat <.2 .25 .3 .35 .4 .5 .7 + :',(h/t*100).round(1),'nb <.3:',int((e<.3).sum()), 'S>=14 %.0f%%'%((S[deb]>=14).mean()*100))
        y,z,x=np.nonzero(deb); m=e<.3
        if m.any():
            o=-320 if i=='ile_principale' else -V.shape[2]//2
            k,c=np.unique(np.stack([(x[m]+o)//32*32,(z[m]+o)//32*32,(y[m]+yb[0]-64)//32*32],1),axis=0,return_counts=True)
            q=np.argsort(-c)[:10]; print('   plus gros coins (x,z,y,nb):',[tuple(map(int,k[j]))+(int(c[j]),) for j in q])
