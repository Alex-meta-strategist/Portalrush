import sys; sys.path.insert(0,'/home/user')
from ile import *
if 'donjons:' in st()['dimension']: c(f'gamemode adventure {NOM}'); print(sortir())
print(entrer('pierrame')); d=st()['dimension']; X=f'execute in {d} '; c(f'effect give {NOM} resistance 300 4')
def ouvre(tp,b):
    c(X+f'run tp {NOM} {tp}'); time.sleep(2); r=j('interact',*b).get('screen'); time.sleep(.2); a=j('messages',1).get('actionbar'); return r,a
print('avant',ouvre('-125.5 101 -64.6 0 30',(-126,101,-62))); j('screenshot','/tmp/b1.png'); j('close')
print('mauvais monstre',c(X+f'as @e[type=minecraft:item_display,tag=moteur.racine,scores={{gardes.poste=3}},distance=0..] on vehicle run damage @s 5000 minecraft:player_attack by {NOM}')[:60]); time.sleep(1.5)
print('toujours',ouvre('-125.5 101 -64.6 0 30',(-126,101,-62)))
c(X+f'run tp {NOM} 64 100 36'); time.sleep(3)
print(c(X+f'as @e[type=minecraft:item_display,tag=moteur.racine,scores={{gardes.poste=0}},distance=0..] on vehicle run damage @s 5000 minecraft:player_attack by {NOM}')[:80]); time.sleep(4); print(c('data get storage donjons:etat actifs')[-90:])
print('après chef',ouvre('-125.5 101 -64.6 0 30',(-126,101,-62))); j('close'); j('screenshot','/tmp/b2.png'); print(c(X+'run data get block -126 101 -62')[:200])
