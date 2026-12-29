import sys,glob
from ile import *
NOMI=sys.argv[1]; EVIT=set(sys.argv[2].split(',')) if len(sys.argv)>2 else set()
I=json.load(open(glob.glob(f'ilesj/{NOMI}/*/ile.json')[0])); D=I['depart']; Z=I['chef']['zone']
morts=0
def relever():
    global morts
    if mort(): morts+=1; renaitre(); log('MORT',morts,'-> depart',[x for x in j('messages',3).get('chat',[]) if 'slain' in x or 'Testeur' in x][:1]); return True
if 'donjons:'+NOMI not in st()['dimension']:
    sortir() if 'donjons:' in st()['dimension'] else 0
    log('entree',entrer(NOMI))
F=f'/tmp/etat_{NOMI}_{st()["dimension"].split("_")[-1]}.json'
try: fait=json.load(open(F))
except Exception: fait=[]
CH=I['chef']['zone']; reste=[(k['x'],k['y'],k['z']) for k in I['coffres'] if [k['x'],k['y'],k['z']] not in fait and k.get('contenu') not in EVIT and math.dist((k['x'],k['z']),(CH['x'],CH['z']))>18]
essais=Counter()
def rang(q):
    if NOMI=='couveciel': return q[1]//8
    if NOMI in('golems','rosepine'): return 0
    return min(range(len(I['tentes'])),key=lambda i:math.dist(q,[I['tentes'][i][a] for a in 'xyz'])) if I.get('tentes') else 0
while reste:
    relever()
    if not any(m['distance']<16 for m in mobs(16)): forger()
    p=st()['player']['position']; k=min(reste,key=lambda q:(int(essais[q]),rang(q),math.dist(p,q)))
    r=aller_a(*k,2.5,120,7,False); s=st()['player']; log(k,r,'pv',round(s['health'],1),'morts',morts)
    if r=='chef': log('  chef trop pres, abandonne',k); reste.remove(k); continue
    if r=='arrive':
        v=vider(k); log('  coffre',v); note('coffre',ile=NOMI,ou=k,pris=v if v.__class__ is list else None); 
        if v.__class__ is list: reste.remove(k); fait.append(list(k)); json.dump(fait,open(F,'w')); continue
    essais[k]+=1 if r!='mort' else .34
    if essais[k]>=3: reste.remove(k); log('  abandonne',k)
log('COFFRES FINIS',morts); note('coffres finis',ile=NOMI)
