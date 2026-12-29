from bot import *
def slots():
    inv=j('inventory'); return [s for s in inv['hotbar']+inv['main'] if s.get('item')]
def nb(motif): return sum(s['count'] for s in slots() if re.fullmatch('minecraft:'+motif,s['item']))
def aller():
    """Île de poche -> mon île"""
    if 'iles:' in st()['dimension']: return True
    j('close'); j('select',9); j('look',0,-60); j('use-item'); time.sleep(1); s=j('screen')
    b=[x['label'] for x in s.get('buttons',[])]; log('boutons',b)
    for l in b:
        if re.search(r'aller|rentrer|mon île',l,re.I): log(j('click-button',l)); break
    time.sleep(3); j('close'); return 'iles:' in st()['dimension']
def poser(motif,n,case):
    """met n objets (motif) dans une case de la grille ouverte, un par un"""
    s=[x for x in slots_ouverts() if re.fullmatch('minecraft:'+motif,x['item'])]
    s=max(s,key=lambda x:x['count']); return s['slot']
def slots_ouverts(): return slots()
def fabriquer(grille,combien=1,table=None):
    """grille: dict case->motif. table = position d'une table posée"""
    if table: r=j('interact',*table)
    else: r=j('open-inventory')
    time.sleep(.4)
    for k in range(combien):
        par={}
        for case,m in grille.items(): par.setdefault(m,[]).append(case)
        for m,cs in par.items():
            c=[x for x in slots() if re.fullmatch('minecraft:'+m,x['item'])]
            if not c: j('close'); return 'manque '+m
            x=max(c,key=lambda x:x['count'])
            if x['count']<len(cs): j('close'); return 'pas assez '+m
            j('click-slot',x['slot'])
            for q in cs: j('click-slot',100+q,'right')
            j('click-slot',x['slot'])
        time.sleep(.25); r=j('click-slot',200,'shift'); time.sleep(.2)
    j('close'); return 'ok'
def coffre(x,y,z,prendre=lambda n:True,pres=2.5):
    """ouvre et vide un coffre à la main ; rend ce qu'il contenait"""
    g=j('goto',x,y,z,'--near',pres,'--sprint','--timeout',30)
    if not g.get('arrived') and g.get('distance',9)>4.2: return None,g
    r=j('interact',x,y,z); time.sleep(.35); s=j('screen'); C=[q for q in s.get('slots',[]) if q.get('slot',0)>=300 and q['slot']<560 and q.get('item')]
    if 'slots' not in s: return None,s
    for q in C:
        if prendre(q['item']): j('click-slot',q['slot'],'shift')
    j('close'); return C,g
CT=['/home/user/cl/horizon-linux-x86_64/horizon-ctl','--socket','/tmp/'+NOM+'.sock']
def ctl(*a,t=60):
    r=subprocess.run(CT+[str(x) for x in a],capture_output=True,text=True,timeout=t).stdout
    try: return json.loads(r)
    except Exception: return r[:300]
def fiche(): return [(s['item'][10:],s['count']) for s in slots() if s['slot'] not in (8,17)]
def barre(item,case):
    """met un objet dans l'emplacement case (0-7) de la barre"""
    c=[s for s in slots() if re.fullmatch('minecraft:'+item,s['item'])]
    if not c: return False
    s=max(c,key=lambda x:x['count'])['slot']
    if s==case: return True
    j('open-inventory'); time.sleep(.2); j('click-slot',s); j('click-slot',case)
    if j('inventory').get('carried'): j('click-slot',s)
    j('close'); return True
TABLE=(2055,101,1030); FOUR=(2055,101,1031)
def cuire(motif,n=64):
    """ajoute minerai + combustible, prend le résultat"""
    j('interact',*FOUR); time.sleep(.4); s=j('screen'); return s
def mettre_dans(motif,case,n=None):
    c=[x for x in slots() if re.fullmatch('minecraft:'+motif,x['item'])]
    if not c: return False
    x=max(c,key=lambda x:x['count']); j('click-slot',x['slot'])
    if n is None or n>=x['count']: j('click-slot',case)
    else:
        for _ in range(n): j('click-slot',case,'right')
        j('click-slot',x['slot'])
    return True
ENTREES={'termitaille':(-353,247,-163,90),'couveciel':(189,253,-107,90),'pierrame':(162,299,11,90),'golems':(70,299,-118,180),'rosepine':(-162,301,-43,-90),'gloutonnoir':(-131,298,82,-90),'malenuit':(-144,253,59,90),'clignombre':(-143,253,-28,90)}
def entrer(ile):
    x,y,z,yaw=ENTREES[ile]
    j('close')
    if 'iles:' in st()['dimension']:
        j('select',9); j('look',0,-60); j('use-item'); time.sleep(.8)
        for b in j('screen').get('buttons',[]):
            if 'Retour en ville' in b['label']: j('click-button',b['label'])
        time.sleep(3); j('close')
    if 'overworld' not in st()['dimension']: return False
    c(f'execute in overworld run tp {NOM} {x} {y} {z} {yaw} 0'); time.sleep(1.5); j('key','w','down')
    for _ in range(60):
        time.sleep(.15)
        if 'donjons:' in st()['dimension']: break
    j('key','w','up'); time.sleep(3); return st()['dimension']
def sortir():
    if mort(): j('respawn'); time.sleep(2)
    j('command','trigger portalrush set 3'); time.sleep(4); return st()['dimension']
CAD=0.65
ARME=1
BORD=[False]; LOG=[]; RATE={}; STATUE=[False]
ST=set()
def statue(m):
    if STATUE[0] and 95<m['health']<=200: ST.add(m['id'])
    return m['id'] in ST
HORSS=0; RATE={}; HORS=[]; IGN={}; vit={}
def viser(e,p=None):
    """tourne la vue vers un monstre"""
    x,y,z=p or st()['player']['position']; dx,dy,dz=e['pos'][0]-x,e['pos'][1]+1-(y+1.62),e['pos'][2]-z
    return j('look',round(math.degrees(math.atan2(-dx,dz)),1),round(-math.degrees(math.atan2(dy,max(.2,math.hypot(dx,dz)))),1))
PASSIFS={'sheep','cow','pig','chicken','rabbit','mannequin','villager','bat','squid','wandering_trader','horse','goat','fox','wolf','armor_stand','cod','salmon'}
def portee():
    s=next((x for x in slots() if x['slot']==ARME-1),None); m=re.search(r'amount:([\d.]+)d,id:"[^"]*",operation:"add_value",slot:"mainhand",type:"minecraft:entity_interaction_range"',(s or {}).get('components') or '')
    return 3+(float(m[1]) if m else 0)
def lutte(rayon=13,secs=55,fuite=7,cible=None,stats=None):
    """se bat contre tout ce qui approche, en gardant la même cible et en ne frappant que ce qu'il voit ; rend 'libre' quand plus rien dans le rayon"""
    j('select',ARME); R=portee(); t=time.time(); dern=t-CAD; vus={}; tues=coups=0; libre=None; suivi=cible; touches={}; der_touche=t; murs=0; cote='a'; der_goto=0
    def tenir(**v):
        for k in ('w','s','a','d','ctrl'):
            b=bool(v.get(k))
            if touches.get(k,False)!=b: j('key',k,'down' if b else 'up'); touches[k]=b
    try:
        while time.time()-t<secs:
            s=st(); p=s['player']
            if mort(s): return 'mort',tues,coups
            if fuite and p['health']<=fuite: return 'fuite',tues,coups
            x,y,z=p['position']; M=mobs(rayon+6); ids={m['id'] for m in M}
            for i in list(vus):
                if i not in ids:
                    if vus[i]<12: tues+=1
                    del vus[i]
            for m in M: vus[m['id']]=m['health']
            pres=[m for m in M if m['distance']<=rayon and (not statue(m) or m['distance']<3.1) and abs(m['pos'][1]-y)<6 and IGN.get(m['id'],0)<time.time()]
            if pres and all(statue(m) for m in pres): pres=[]
            if not pres:
                tenir(); libre=libre or time.time()
                if time.time()-libre>.8: return 'libre',tues,coups
                continue
            libre=None
            e=next((m for m in pres if m['id']==suivi and m['distance']<R+2),None) or min(pres,key=lambda m:m['distance']+m['health']/25)
            if e['id']!=suivi: suivi=e['id']; der_touche=time.time(); murs=0
            d=math.dist((x,z),(e['pos'][0],e['pos'][2])); viser(e,p['position']); pret=time.time()-dern>=CAD
            if d>8 and time.time()-der_goto>.2:
                tenir(); g=j('goto',*e['pos'],'--near',4,'--sprint','--timeout',1.5); der_goto=time.time()
                if 'walking path' in str(g.get('error','')): IGN[e['id']]=time.time()+30
                continue
            if pret and d<=R+.3:
                v=st()['looking_at']; q=v.get('entity') or {}
                if v['kind']=='entity' and q.get('id') in ids:
                    dern=time.time(); a=j('mouse','left','click')
                    if not a.get('error'): coups+=1; der_touche=time.time(); murs=0; tenir(s=not BORD[0]); continue
                murs+=1
                if murs%6==0: cote='d' if cote=='a' else 'a'
                tenir(**{'w':d>1.6,cote:True})
                if murs%4==0: j('key','space','tap')
            elif pret: tenir(w=True,ctrl=d>4.5); (e['pos'][1]>y+.6) and j('key','space','tap')
            else: tenir(s=d<R-.4 and not BORD[0],w=d>R)
            if time.time()-der_touche>7:
                tenir(); g=j('goto',*e['pos'],'--near',1.8,'--sprint','--timeout',2.5); der_touche=time.time()-3
                if not g.get('arrived') and 'walking path' in str(g.get('error','')): IGN[e['id']]=time.time()+25; suivi=None
    finally: j('release')
    return 'temps',tues,coups
REPAS=r'(golden_carrot|cooked_\w+|baked_potato|bread|pumpkin_pie|apple|carrot|cookie|melon_slice|mushroom_stew|rabbit_stew|beetroot_soup|honey_bottle|dried_kelp|glow_berries|sweet_berries)'
def souffler(cible=18.5):
    """mange puis attend de remonter"""
    t=time.time()
    while time.time()-t<30:
        s=st()['player']
        if mort() or s['health']>=cible: return
        M=mobs(12); S=[m for m in M if statue(m)]
        if any(m['distance']<9 and not statue(m) and IGN.get(m['id'],0)<time.time() for m in M): return
        if S:
            pr=min(S,key=lambda m:m['distance']); viser(pr)
            if pr['distance']<3.4: j('select',1); j('attack',pr['id'])
        if s['food']<20 and nb(REPAS) and (s['food']<18 or s['health']<14):
            barre(REPAS,2); j('select',3); j('use-item','--hold',1.7)
        else: time.sleep(.5)
def fuir():
    s=st()['player']['position']; M=mobs(16)
    if not M: return
    mx=sum(m['pos'][0] for m in M)/len(M); mz=sum(m['pos'][2] for m in M)/len(M)
    a=math.atan2(s[2]-mz,s[0]-mx); 
    for da in (0,.6,-.6,1.2,-1.2,2,-2):
        x=s[0]+18*math.cos(a+da); z=s[2]+18*math.sin(a+da)
        g=j('goto',round(x),round(s[1]),round(z),'--near',4,'--sprint','--timeout',5)
        if not g.get('error') or 'path' not in g.get('error',''): return
ETAPES=[None,[]]
def etapes():
    m=re.search(r'donjons:([a-z]+)_',st()['dimension'])
    if m and ETAPES[0]!=m[1]:
        I=json.load(open(f'/home/user/ilesj/{m[1]}/x/ile.json')); ETAPES[0]=m[1]
        ETAPES[1]=[(p['x'],p['y'],p['z']) for p in I['postes']+I['tentes']+I['coffres']+[I['depart']]]
    return ETAPES[1]
def relais(cible):
    """cible trop loin pour être calculée d'un coup : passe par un endroit connu de l'île"""
    p=st()['player']['position']; D=math.dist(p,cible)
    L=sorted((w for w in etapes() if 8<math.dist(p,w)<70 and math.dist(w,cible)<D-5),key=lambda w:math.dist(p,w)*1.15+math.dist(w,cible))
    for w in L[:14]:
        g=j('goto',*w,'--near',3,'--sprint','--timeout',2.5)
        if 'no walking path' not in str(g.get('error','')): return w
    return None
RELAIS=[None]
def aller_a(x,y,z,pres=2.5,maxi=60,fuite=7,chef=True):
    """marche en se battant ; rend arrive|mort|temps|bloque"""
    t=time.time(); bloc=0; rel=None
    while time.time()-t<maxi:
        if mort(): return 'mort'
        q=st()['player']['position']
        if BORD[0] and 88<q[1]<97.9 and math.hypot(q[0],q[2])<36:      # dans le lac : nager d'abord
            j('look',0,-30); j('key','space','down'); time.sleep(.6); g=j('goto',x,y,z,'--near',pres,'--sprint','--timeout',4); j('key','space','up')
            if g.get('arrived'): return 'arrive'
            continue
        if chef and any(m['health']>200 for m in mobs(20)): return 'chef'
        M=[m for m in mobs(11) if m['health']<=200 and not statue(m) and IGN.get(m['id'],0)<time.time() and abs(m['pos'][1]-st()['player']['position'][1])<5]
        if M:
            r=lutte(12,40,12 if nb('golden_apple')>3 else (fuite if time.time()-DERF[0]>30 else 0)); log('  lutte',r,round(st()['player']['health'],1))
            if r[0]=='mort': return 'mort'
            if r[0]=='fuite':
                if nb('golden_apple'): barre('golden_apple',4); j('select',5); j('key','s','down'); j('use-item','--hold',1.9); j('key','s','up'); j('select',1)
                elif potion(): pass
                else: DERF[0]=time.time(); fuir(); souffler()
            continue
        dd=2.5
        if STATUE[0]:
            S=[m for m in mobs(9) if statue(m)]; 
            if S:
                pr=min(S,key=lambda m:m['distance']); dd=1.6
                if pr['distance']<3.4:
                    for _ in range(3): viser(pr); j('attack',pr['id']); time.sleep(.55)
                if st()['player']['health']<13: souffler(17)
            elif st()['player']['health']<16: souffler()
        elif st()['player']['health']<16: souffler()
        if rel and math.dist(st()['player']['position'],rel)<4: rel=None
        g=j('goto',*(rel or (x,y,z)),'--near',3 if rel else pres,'--sprint','--timeout',dd)
        if g.get('arrived') and not rel: return 'arrive'
        if g.get('arrived'): rel=None; bloc=0; continue
        if 'no walking path' in str(g.get('error','')):
            rel=relais((x,y,z))
            if rel: continue
        p=st()['player']['position']; 
        if 'timeout' not in str(g) and 'time' not in str(g):
            bloc+=1
            if bloc>3: return 'bloque '+str(g)[:200]
    return 'temps'
MAT={'leather':(1,3,2,1),'golden':(2,5,3,1),'copper':(2,4,3,1),'chainmail':(2,5,4,1),'iron':(2,6,5,2),'diamond':(3,8,6,3),'netherite':(3,8,6,3),'turtle':(2,0,0,0)}
PART=['helmet','chestplate','leggings','boots']
ELEMS={'termitaille':'sculk','couveciel':'sift','pierrame':'nether','golems':'end','rosepine':'sift','gloutonnoir':'sculk','malenuit':'nether','clignombre':'end'}
FORT={'end':'nether','sift':'end','sculk':'sift','nether':'sculk'}
def elem():
    m=re.search(r'donjons:([a-z]+)_',st()['dimension']); return ELEMS.get(m[1] if m else '',None)
EL=[None]
def pts(comp,e): return sum(int(a) for a in re.findall(e+r':(\d+)b',comp)) if e else 0
def note_armure(s):
    m=re.match(r'minecraft:(\w+?)_(helmet|chestplate|leggings|boots)$',s['item'])
    if not m: return None
    k=PART.index(m[2]); comp=s.get('components') or ''
    pm=MAT.get(m[1],(1,1,1,1))[k]
    aff=sum(int(a) for a in re.findall(r'(?:nether|end|sift|sculk):(\d+)b',comp))
    return k,(5*pm+{'diamond':4,'netherite':6}.get(m[1],0))/10+pts(comp,EL[0])/7+aff*.01
def note_arme(s):
    if s['item'].endswith(('_pickaxe','_shovel','_hoe')): return None
    comp=s.get('components') or ''; it=s['item'][10:]
    d=re.search(r'amount:([\d.]+)d,id:"minecraft:base_attack_damage"',comp); v=re.search(r'amount:(-?[\d.]+)d,id:"minecraft:base_attack_speed"',comp)
    if d: d=1+float(d[1]); v=4+float(v[1]) if v else 1.6
    else:
        T={'wooden_sword':(4,1.6),'stone_sword':(5,1.6),'copper_sword':(5,1.6),'iron_sword':(6,1.6),'diamond_sword':(7,1.6),'stone_axe':(9,.8),'iron_axe':(9,.9),'diamond_axe':(9,1)}
        if it not in T: return None
        d,v=T[it]
    aff=sum(int(a) for a in re.findall(r'(?:nether|end|sift|sculk):(\d+)b',comp))
    e=EL[0]; b=pts(comp,FORT.get(e)); n=pts(comp,e)
    return d*min(v,1.7)*(1+(aff+b*1.5-n*.6)/60),v,nom(s)
def nom(s):
    m=re.search(r'item_name":(\{.*?\})[,}]',s.get('components') or ''); t=re.search(r'text:"([^"]*)"',m[1]) if m else None
    return t[1] if t else s['item'][10:]
def equiper():
    global CAD
    EL[0]=elem()
    inv=j('inventory'); port={PART.index({'head':'helmet','chest':'chestplate','legs':'leggings','feet':'boots'}[a['part']]):(note_armure(a) or (0,-1))[1] if a.get('item') else -1 for a in inv['armor']}
    best={}
    for s in slots():
        n=note_armure(s)
        if n and n[1]>best.get(n[0],(port[n[0]],0))[0]: best[n[0]]=(n[1],s)
    if best:
        j('open-inventory'); time.sleep(.2)
        for k,(n,s) in best.items():
            if port[k]>=0: j('click-slot',s['slot']); j('click-slot',560+k); j('click-slot',s['slot'])
            else: j('click-slot',s['slot'],'shift')
            log('  équipé',nom(s))
        j('close')
    A=[(note_arme(s),s) for s in slots() if note_arme(s)]
    if A:
        n,s=max(A,key=lambda a:a[0][0]); 
        if s['slot']!=0:
            j('open-inventory'); time.sleep(.2); j('click-slot',s['slot']); j('click-slot',0); j('click-slot',s['slot']); j('close'); log('  arme',n)
        CAD=1/n[1]+.03
    
    return [nom(a) if a.get('item') else None for a in j('inventory')['armor']]
def jeter(motif):
    pass
JUNK='bone|bone_meal|string|written_book|lapis_lazuli|redstone|raw_copper|oak_sapling|raw_gold|lava_bucket|melon_seeds|sugar_cane|wheat_seeds|torch|sweet_berries|stone_sword|leather_boots|flint|feather|rotten_flesh|gunpowder|spider_eye|slime_ball|paper|leather|gold_nugget|iron_nugget|glass_bottle|ink_sac|.*_dye|.*_sapling|.*seeds|snowball|egg|coal|amethyst_shard|clay_ball|moss_block|mud.*|sculk.*|red_mushroom|brown_mushroom|bowl|.*candle|wooden_.*|arrow'
def prendre_utile(it): return not re.fullmatch('minecraft:('+JUNK+')',it)
def vider(k):
    """le coffre : on y laisse le bazar, on prend l'utile, on s'équipe"""
    C,g=coffre(*k,prendre=lambda n:False)
    if C is None: return 'inaccessible '+str(g)[:150]
    j('interact',*k); time.sleep(.3)
    if len(slots())>24:
        for s in slots():
            if s['slot'] not in(8,17) and not prendre_utile(s['item']): j('click-slot',s['slot'],'shift')
    pris=[]
    for q in C:
        if prendre_utile(q['item']): j('click-slot',q['slot'],'shift'); pris.append(nom(q))
    j('close'); equiper(); return pris
JUNK+='|gold_ingot|blaze_powder|glowstone_dust|experience_bottle|enchanted_book|blaze_rod|ender_pearl|iron_sword(?!x)|bucket|name_tag|saddle|lead|quartz|string|emerald|diamond_horse_armor|.*horse_armor|.*_banner.*|music_disc.*|.*_block|.*_shard|cobweb'
JUNK=JUNK.replace('|iron_sword(?!x)','')
def lacher(motif):
    """jette au sol les piles qui correspondent, en vérifiant ce que tient le curseur"""
    j('open-inventory'); time.sleep(.2); n=0
    for s in slots():
        if s['slot'] in (8,17): continue
        if re.fullmatch('minecraft:('+motif+')',s['item']): n+=jette(s['slot'],motif)
    j('close'); return n
def jette(case,motif=None,garde=()):
    j('click-slot',case); q=j('inventory').get('carried')
    if not q: return 0
    if motif and not re.fullmatch('minecraft:('+motif+')',q['item']): j('click-slot',case); return 0
    j('click-at',5,130); return 1
def stable():
    """attend que l'inventaire rendu après une mort ne bouge plus"""
    a=None
    for _ in range(12):
        b=[(s['slot'],s['item'],s['count']) for s in slots()]
        if a==b and b: return
        a=b; time.sleep(.5)
def trier():
    """garde l'arme en main, la hache et rien des armures moins bonnes que celles portées"""
    j('open-inventory'); time.sleep(.2); n=0
    for s in slots():
        if s['slot'] in(0,8,17): continue
        if note_armure(s) or note_arme(s) or re.fullmatch('minecraft:('+JUNK+'|mace|iron_spear|trident)',s['item']):
            n+=jette(s['slot'],re.escape(s['item'][10:]))
    j('close'); return n
def poser_table():
    s=[int(v//1) for v in st()['player']['position']]; barre('crafting_table',5)
    for dy in (0,1,-1):
        for dx,dz in((2,0),(0,2),(-2,0),(0,-2),(1,0),(0,1),(-1,0),(0,-1)):
            T=(s[0]+dx,s[1]+dy,s[2]+dz); r=j('place',*T,'--item','minecraft:crafting_table')
            if not r.get('error'): return T
    return None
DIAG=[]; COUPS=[]; DERF=[0]
def duel(i,secs=30,fuite=0,dernier=[0]):
    """au contact, bouclier levé entre les coups"""
    j('select',1); t=time.time(); dern=0; bou=False; av=False; coups=0; h0=None; h=None; hist=[]
    def bouc(b):
        nonlocal bou
        if b!=bou: j('mouse','right','down' if b else 'up'); bou=b
    try:
        while time.time()-t<secs:
            s=st(); p=s['player']
            if mort(s): return 'mort',coups,h0,h
            if fuite and p['health']<=fuite: return 'fuite',coups,h0,h
            M=mobs(14); x,y,z=p['position']
            if not M: return 'libre',coups,h0,h
            # renforts tout proches d'abord
            pres=[m for m in M if m['id']!=i and m['distance']<4.2 and IGN.get(m['id'],0)<time.time()]
            e=min(pres,key=lambda m:m['health']) if pres else next((m for m in M if m['id']==i),None)
            b=next((m for m in M if m['id']==i),None)
            if b: h=b['health']; h0=h0 or h
            if e is None: e=M[0]
            viser(e); d=math.dist((x,z),(e['pos'][0],e['pos'][2]))
            if d>3.1:
                bouc(False); DIAG.append((round(time.time()-t,1),round(d,1),round(p['health'],1)))
                if not av: j('key','ctrl','down'); j('key','w','down'); av=True
            elif av: j('key','w','up'); j('key','ctrl','up'); av=False
            if d<1.7 and e['health']>200:
                bouc(False); j('key','s','down'); time.sleep(.25); j('key','s','up'); continue
            if d<=3.6 and time.time()-dern>=CAD:
                bouc(False); dern=time.time(); a=j('attack',e['id']); coups+=1; COUPS.append((e['id']==i,round(d,1),a.get('health_before'),a.get('health'),a.get('error','')[:30]))
                if a.get('error'):
                    RATE[e['id']]=RATE.get(e['id'],0)+1
                    if RATE[e['id']]>6: IGN[e['id']]=time.time()+8; RATE[e['id']]=0
                bouc(True)
            elif d<=3.1: bouc(True)
            time.sleep(.02)
        return 'temps',coups,h0,h
    finally: j('mouse','right','up'); j('release')

def ticks():
    """temps du jeu en secondes, compté par le serveur (20 pas par seconde), donc juste même si la machine ralentit"""
    m=re.search(r'(\d+)\D*$',c('time query gametime')); return int(m[1])/20
def note(quoi,**k):
    with open('/tmp/chrono_%s.jsonl'%NOM,'a') as f: f.write(json.dumps({'t':ticks(),'reel':time.time(),'quoi':quoi,**k},ensure_ascii=False)+'\n')
def renaitre():
    m=[x for x in j('messages',4).get('chat',[]) if NOM in x][:1]; note('mort',par=m,ou=[round(v) for v in st()['player']['position']],dim=st()['dimension'])
    j('respawn'); time.sleep(1.5); stable(); lacher(JUNK); equiper()
    if not any(note_arme(s) for s in slots()): note('PLUS D ARME')
def potion():
    for s in slots():
        if s['item']=='minecraft:potion' and re.search('healing|regeneration',s.get('components') or ''):
            j('open-inventory'); time.sleep(.15); j('click-slot',s['slot']); j('click-slot',5)
            if j('inventory').get('carried'): j('click-slot',s['slot'])
            j('close'); j('select',6); j('key','s','down'); j('use-item','--hold',1.7); j('key','s','up'); j('select',1); log('   potion bue'); return True
    return False
RECETTES=[('chestplate',(0,2,3,4,5,6,7,8)),('leggings',(0,1,2,3,5,6,8)),('helmet',(0,1,2,3,5)),('boots',(0,2,3,5))]
def forger():
    """fabrique du fer avec les lingots trouvés, comme le ferait un joueur : épée si l'arme s'use, sinon armure"""
    fer=nb('iron_ingot'); usure=sum(s.get('durability_left') or 0 for s in slots() if note_arme(s)); a=[x.get('item') for x in j('inventory')['armor']]
    faire=[]
    mat={}
    if usure<110 and (fer>=2 or nb('cobblestone')>=2):
        faire.append(('sword',(1,4))); mat['sword']='iron_ingot' if fer>=2 else 'cobblestone'; fer-=2 if fer>=2 else 0
    for k,(n,q) in enumerate(RECETTES):
        if not a[PART.index(n)] and fer>=len(q): faire.append((n,q)); fer-=len(q)
    if not faire: return
    bois=nb('oak_planks')+4*nb('oak_wood')
    if bois<4+(2 if faire[0][0]=='sword' and not nb('stick') else 0) and not nb('crafting_table'): log('  pas de bois pour forger'); return
    while nb('oak_wood') and nb('oak_planks')<6: 
        if fabriquer({0:'oak_wood'},1)!='ok': break
    if not nb('crafting_table'): log(fabriquer({0:'oak_planks',1:'oak_planks',2:'oak_planks',3:'oak_planks'},1))
    if faire[0][0]=='sword' and not nb('stick'): fabriquer({0:'oak_planks',2:'oak_planks'},1)
    T=poser_table()
    if not T: log('  table impossible'); return
    for n,q in faire:
        g={k:mat.get(n,'iron_ingot') for k in q}
        if n=='sword': g[7]='stick'
        r=fabriquer(g,1,T); log('  forgé',n,r); note('forge',quoi_=n,r=r)
    j('break',*T,'--collect'); time.sleep(.3); j('goto',*T,'--near',.7,'--timeout',2); equiper()
_equ=equiper
