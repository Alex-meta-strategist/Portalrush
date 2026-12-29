# attendre.sh ROBOT SECONDES MOTIF : rend la main dès qu'un événement voulu arrive
F=/tmp/chrono_$1.jsonl; N=$(grep -cE "$3" $F); T=$(( $(date +%s)+$2 ))
while [ $(date +%s) -lt $T ]; do sleep 5; [ $(grep -cE "$3" $F) -gt $N ] && break; done
python3 - $F <<P
import json,sys
L=[json.loads(l) for l in open(sys.argv[1])]; e=[x for x in L if x['quoi']=='entree'][-1]; 
M=[x for x in L if x['t']>=e['t']]
print(e['ile'],'depuis',round((L[-1]['t']-e['t'])/60,1),'min ; morts',sum(x['quoi']=='mort' for x in M),'; coffres',sum(x['quoi']=='coffre' for x in M),'; dernier',str(L[-1])[:260])
P
