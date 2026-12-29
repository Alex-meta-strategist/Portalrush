import sys,glob
from ile import *
NOMI=sys.argv[1]; I=json.load(open(glob.glob(f'ilesj/{NOMI}/*/ile.json')[0])); Z=I['chef']['zone']
trier(); aller_a(*[Z[q] for q in 'xyz'],6,15,0,False)
for k in I['coffres']:
    q=(k['x'],k['y'],k['z'])
    if math.dist((k['x'],k['z']),(Z['x'],Z['z']))<=Z['rayon']+6 and abs(k['y']-Z['y'])<12:
        r=aller_a(*q,2.5,40,0,False); log(q,k['contenu'],r,vider(q) if r=='arrive' else '')
        if mort(): renaitre()
trier()
print([(nom(s),s['count'],re.findall('potion:"minecraft:([^"]*)"',s.get('components')or'')) for s in slots()]); print([nom(a) for a in j('inventory')['armor']])
