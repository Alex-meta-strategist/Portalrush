"""chaque coffre de chaque île : bloqué + icône, puis gardien battu (aide de l'opérateur), puis ouvert"""
import sys,re,glob; sys.path.insert(0,'/home/user')
from ile import *
def lit(q): return c(q)
for ile in sys.argv[1:]:
    if 'donjons:' in st()['dimension']: sortir()
    c(f'gamemode adventure {NOM}'); time.sleep(1)
    if ile=='clignombre': c(f'loot replace entity {NOM} hotbar.7 loot malenuit:objets/cle_videfer')
    print('##',ile,entrer(ile),flush=True); d=st()['dimension']; X=f'execute in {d} '
    c(f'gamemode creative {NOM}'); c(f'effect give {NOM} resistance 1000 4'); I=json.load(open(f'/home/user/srv2/donjon/{ile}/ile.json'))
    G={int(re.search(r'ile/x',"ile/x") and i):None for i in ()}
    for l in open(f'/home/user/coffres/table_{ile}.txt'):
        i,x,y,z,n,m=l.split(); 
        c(X+f'run tp {NOM} {int(x)+.5} {y} {int(z)+.5}'); time.sleep(1.6)
        def etat():
            b=lit(X+f'run data get block {x} {y} {z}'); k=lit(X+f'positioned {int(x)+.5} {y} {int(z)+.5} if entity @e[tag=coffres.icone,distance=..2]'); return ('lock:' in b,'coffres' in b,'passed' in k.lower())
        a=etat()
        if n=='-1': print(i,'LIBRE' if a==(False,True,False) else f'ERREUR {a}',m,flush=True); continue
        if a!=(True,True,True): print(i,'ERREUR avant',a,m,flush=True); continue
        p=I['postes'][int(n)]; ok=False
        c(X+f'run tp {NOM} {p["x"]} {p["y"]+2} {p["z"]}')
        for _ in range(25):
            time.sleep(.5); r=c(X+f'as @e[type=minecraft:item_display,tag=moteur.racine,scores={{gardes.poste={n}}},distance=0..] on vehicle run damage @s 5000 minecraft:player_attack by {NOM}')
            if 'Applied' in r or 'dégât' in r: ok=True; break
        time.sleep(1.2); c(X+f'run tp {NOM} {int(x)+.5} {y} {int(z)+.5}'); time.sleep(1.4); b=etat()
        print(i,'ok' if ok and b==(False,True,False) else f'ERREUR après {b} tué {ok} {r[:80]}',m,flush=True)
        if m==I['chef']['monstre']: break
