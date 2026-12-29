import sys;sys.path.insert(0,'/tmp/w')
from lire import *
import collections
R='/mnt/user-data/uploads/PortalRush/serveur-horizon/'
for i,d in [(k,R+f'donjon/{k}/pret/region') for k in('pierrame','golems','rosepine','gloutonnoir')]+[('ile_principale',R+'world/dimensions/minecraft/overworld/region')]:
    x=512 if i=='ile_principale' else 256
    V,noms,BL,SL,inf=volume(d,-x,x,-x,x,ny=448)
    np.savez('/tmp/w/'+i+'.npz',V=V,BL=BL,SL=SL,noms=np.array(noms))
    ys,zs,xs=np.nonzero(V)
    nn=np.bincount(V.ravel(),minlength=len(noms)); 
    print('==',i,inf,'boite',[(int(a.min()),int(a.max())) for a in(ys-64,zs-x,xs-x)],'maxBL',BL.max(),'SL',SL.max())
    print([ (noms[k],int(nn[k])) for k in np.argsort(-nn)[:25]])
    print('lumineux',[(n,int(nn[k])) for k,n in enumerate(noms) if re.search('light|lantern|torch|lava|candle|fire|glow|magma|crying|beacon|sea_|end_rod|lamp|amethyst_cl|sculk',n)][:25])
