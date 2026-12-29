cd /home/user; I=$1; L=/tmp/niv_$I.log
[ -z "$REPRISE" ] && python3 -u - >> $L 2>&1 <<P
from ile import *
print(sortir() if 'donjons:' in st()['dimension'] else ''); print(entrer('$I')); note('entree',ile='$I'); print(equiper(),st()['player']['position'],j('messages',4)['chat'])
P
case $I in gloutonnoir|clignombre) python3 -u route.py $I >> $L 2>&1;; *) python3 -u camp.py $I >> $L 2>&1;; esac
python3 -u chef.py $I ${2:-2400} >> $L 2>&1
python3 -u tresor.py $I >> $L 2>&1
python3 -c "
from ile import *
note('fini',ile='$I',sac=[(nom(s),s['count']) for s in slots()],porte=[nom(a) if a.get('item') else None for a in j('inventory')['armor']])"
