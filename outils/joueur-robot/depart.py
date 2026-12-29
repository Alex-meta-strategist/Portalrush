from ile import *
T0=time.time(); note('debut')
j('close'); j('select',9); j('look',0,-60); j('use-item'); time.sleep(1)
b=[x['label'] for x in j('screen').get('buttons',[]) if re.search('cr[ée]er',x['label'],re.I)][0]; j('click-button',b); time.sleep(4); note('ile creee')
p=st()['player']['position']; X=round(p[0]-.5)-3072; q=lambda x,y,z:(x+X,y,z); log(p)
print(coffre(*q(3069,101,1025))[0] is not None)
for w in ((3067,102,1018),(3065,102,1020),(3067,102,1017),(3066,102,1018),(3066,103,1018),(3065,102,1019)):
    j('goto',*q(*w),'--near',3.2,'--timeout',8); j('break',*q(*w),'--collect')
for w in ((3067,101,1019),(3066,101,1016),(3065,101,1020),(3065,101,1017)): j('goto',*q(*w),'--near',.8,'--timeout',4)
print(fabriquer({0:'oak_wood'},3),fabriquer({0:'oak_planks',2:'oak_planks'},1),fabriquer({0:'oak_planks',1:'oak_planks',2:'oak_planks',3:'oak_planks'},1))
G=q(3082,101,1029)
def generateur(): return coffre(*G,prendre=lambda n:re.search('raw_iron|coal|cobble',n))[0]
generateur()
while nb('raw_iron')<2 or not nb('coal'): time.sleep(8); generateur()
T=poser_table(); barre('furnace',3); print('table',T,fabriquer({k:'cobblestone' for k in (0,1,2,3,5,6,7,8)},1,T)); barre('furnace',3)
for F in ((3080,101,1027),(3079,101,1029),(3080,101,1026),(3078,101,1028)):
    F=q(*F); r=j('place',*F,'--item','minecraft:furnace')
    if not r.get('error'): break
print(F,r.get('error')); j('interact',*F); time.sleep(.4); mettre_dans('raw_iron',300); mettre_dans('coal',301); time.sleep(21.5)
j('click-slot',302,'shift'); j('close'); print(fabriquer({1:'iron_ingot',4:'iron_ingot',7:'stick'},1,T)); j('break',*T,'--collect'); time.sleep(.3); j('goto',*T,'--near',.7,'--timeout',3)
lacher(JUNK+'|torch|stone_sword'); print(equiper(),fiche()); note('fin ile',objets=fiche())
