import sys
from ile import *
c('effect give '+NOM+' minecraft:resistance 300 4 true'); equiper()
print(j('command','x') and ctl('options-set','maxFps',60))

for _ in range(0):
    M=[m for m in mobs(20)]; A=sum(m['health'] for m in M); t=time.time(); r=lutte(14,20,0); X={m['id']:m['health'] for m in mobs(26)}
    print(r,'degats',round(sum(m['health']-X.get(m['id'],0) for m in M),1),'en',round(time.time()-t,1),'mobs',len(M),'portee',portee(),'CAD',__import__('ile').CAD,flush=True)
for p in ((-95,102,-14),(-88,101,-5),(-78,101,-28)):
    j('goto',*p,'--near',3,'--sprint','--timeout',12)
    M=[m for m in mobs(20)]; t=time.time(); r=lutte(14,18,0); X={m['id']:m['health'] for m in mobs(30)}
    print(r,'degats',round(sum(m['health']-X.get(m['id'],0) for m in M),1),'en',round(time.time()-t,1),'mobs',len(M),[round(v) for v in st()['player']['position']],flush=True)
