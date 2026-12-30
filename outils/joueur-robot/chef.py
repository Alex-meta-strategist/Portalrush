import sys,glob
from ile import *
NOMI=sys.argv[1]; DUREE=float(sys.argv[2]) if len(sys.argv)>2 else 900
I=json.load(open(glob.glob(f'ilesj/{NOMI}/*/ile.json')[0])); Z=I['chef']['zone']
B=[p for p in I['postes'] if p['monstre']==I['chef']['monstre']][0]
morts=0; mini=None; t0=time.time(); vu=False; combat_s=0
BID=None
VMAX=max(150,{'tonnebraise':200}.get(B['monstre'],250))
def boss():
    global BID
    M=mobs(60); b=next((m for m in M if m['id']==BID),None)
    if b: return b
    M=[m for m in M if m['health']>VMAX]
def gagne():
    return "tick_fini" in str(c("data get storage donjons:etat actifs"))
    return any('portail de retour est ouvert' in x for x in j('messages',14).get('chat',[]))
def pomme():
    for it in ('golden_apple','enchanted_golden_apple'):
        if nb(it): barre(it,4); j('select',5); j('key','s','down'); j('use-item','--hold',1.9); j('key','s','up'); j('select',1); return True
    return False
equiper(); fin=False; b=None
def totem():
    o=(j('inventory').get('offhand') or {}).get('item') or ''
    if 'totem' in o or not nb('totem_of_undying'): return
    t=[x for x in slots() if x['item']=='minecraft:totem_of_undying'][0]['slot']
    j('open-inventory'); time.sleep(.15); j('click-slot',t); j('click-slot',564); j('click-slot',t); j('close'); log('   totem en main gauche',nb('totem_of_undying'))
def boire(quoi):
    for s in slots():
        if s['item']=='minecraft:potion' and quoi in (s.get('components') or ''):
            j('open-inventory'); time.sleep(.2); j('click-slot',s['slot']); j('click-slot',5); 
            if j('inventory').get('carried'): j('click-slot',s['slot'])
            j('close'); j('select',6); j('use-item','--hold',1.7); j('select',1); log('   bu',quoi); return True
while time.time()-t0<DUREE and not fin:
    if gagne(): fin=True; break
    if mort(): BID=None; morts+=1; bm=[x for x in j('messages',3).get('chat',[]) if NOM in x][:1]; renaitre(); log('MORT',morts,bm,'chef',mini,'reel',b and round(b['health']) if 'b2' in globals() else '')
    if NOMI=='gloutonnoir' and st()['player']['position'][1]>45: j('stop'); subprocess.run(['python3','-u','route.py',NOMI,'suite'])
    r=aller_a(B['x'],B['y'],B['z'],14,90); log('trajet',r,round(st()['player']['health'],1))
    if r!='arrive' and r!='mort' : log(st()['player']['position'])
    while True:
        if mort(): break
        b=boss()
        if not b:
            if vu and gagne(): j('screenshot','/tmp/fin.png'); log('CHEF VAINCU',j('messages',2)['chat']); fin=True
            break
        if not vu: vu=True; t1=time.time(); note('chef vu',ile=NOMI); log('CHEF VU',b); boire('strength'); boire('regeneration') or pomme()
        mini=b['health'] if mini is None else min(mini,b['health'])
        totem(); g=b['distance']>12 and j('goto',*b['pos'],'--near',7,'--sprint','--timeout',4)
        if st()['player']['health']<=10.5 and (boire('healing') or pomme()): log('pomme',round(st()['player']['health'],1),'chef',round(b['health'])); 
        r=duel(b['id'],6,10 if (nb('golden_apple') or any(s['item']=='minecraft:potion' and 'healing' in (s.get('components') or '') for s in slots())) else 0)
        b2=boss(); mini=min(mini,b2['health']) if b2 else mini
        if r[0]!='mort': DIAG.clear(); log('      ',COUPS); COUPS.clear(); log('   chef',[round(v) for v in st()['player']['position']],b2 and [round(v) for v in b2['pos']],round(b2['health'] if b2 else -1),'pv',round(st()['player']['health'],1),r)
note('chef vaincu' if fin else 'abandon',ile=NOMI,mini=mini); log('FIN',fin,'morts',morts,'duree',round(time.time()-t0))
