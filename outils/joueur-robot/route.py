import sys,glob
from ile import *
NOMI=sys.argv[1]; I=json.load(open(glob.glob(f'ilesj/{NOMI}/*/ile.json')[0])); Z=I['chef']['zone']
W=sorted([(p['x'],p['y'],p['z']) for p in I['postes'][1:]],key=lambda p:-p[1]); morts=0
if NOMI=='gloutonnoir': W=[w for w in W if not 97.5<w[1]<100]
BORD[0]=NOMI=='gloutonnoir'
VITE=len(sys.argv)>2
C={(k['x'],k['y'],k['z']) for k in I['coffres'] if math.dist((k['x'],k['z']),(Z['x'],Z['z']))>18 or abs(k['y']-Z['y'])>12}
W=sorted(W+list(C),key=lambda p:-p[1]) if NOMI=='gloutonnoir' else sorted(C|{(t['x'],t['y'],t['z']) for t in I['tentes']},key=lambda p:-p[2]); ouverts=set()
if NOMI=='clignombre':
    STATUE[0]=True; C={w for w in C if w[1]!=91}; W=[(0,111,100),(-30,99,22),(-20,99,14),(0,96,3),(20,92,-10),(16,85,-41),(-13,77,-56),(-25,77,-58),(-57,75,-54),(-92,73,-38),(-105,73,-34),(-108,68,-78),(-105,63,-118),(-120,63,-124),(-67,61,-131),(-28,57,-120),(-24,57,-139),(8,54,-99),(40,51,-97),(42,51,-84),(63,48,-98),(88,45,-105)]
if len(sys.argv)>2: W=[w for w in W if w not in C]
def passe():
    global morts
    rate=0
    if NOMI=='gloutonnoir' and st()['player']['position'][0]>30:
        for w in ((40,234,-4),(36,234,-4),(36,234,1),(35,235,3),(33,234,1),(33.5,234,-3.8),(31,234,-3.8),(28,234,-2)): j('goto',*w,'--near',.35,'--timeout',5); print([round(v,1) for v in st()['player']['position']],end=' ')

    for w in W: # depuis
        if NOMI=='clignombre' and w[1]>st()['player']['position'][1]+3: continue
        if NOMI=='gloutonnoir' and w[1]>st()['player']['position'][1]+3: continue
        if w in ouverts: continue
        r=aller_a(*w,2.6 if w in C else 3,30,9 if NOMI=='clignombre' else 0,True); s=st()['player']; log(w,r[:60],[round(v) for v in s['position']],round(s['health'],1))
        if mort(): morts+=1; renaitre(); log('MORT',morts,j('messages',2)['chat'][-1:]); return False
        if w in C and r=='arrive':
            v=vider(w); log('  coffre',v); note('coffre',ile=NOMI,ou=w,pris=v if v.__class__ is list else None); ouverts.add(w); trier()
        if r=='chef': return True
        if r!='arrive':
            rate+=1
            if rate>(4 if NOMI=='gloutonnoir' else 9): return None
        else: rate=0
    return True
for _ in range(12):
    r=passe()
    if r: break
log('ROUTE',r,st()['player']['position'])
