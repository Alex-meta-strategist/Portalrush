import subprocess,json,time,re
B='/home/user/hz/c/horizon-linux-x86_64/'
def c(s): return subprocess.run([B+'horizon-server','--dir','.','cmd',s],capture_output=True,text=True,cwd='/home/user/srv').stdout.strip()
def cl(n,*a):
    r=subprocess.run([B+'horizon-ctl','--socket',f'/tmp/{n}.sock',*map(str,a)],capture_output=True,text=True).stdout
    try: return json.loads(r)
    except Exception: return r
def st(n): return cl(n,'state')
def pos(n): s=st(n); return s['dimension'],[round(v,1) for v in s['player']['position']],s['gamemode']
def trig(n,v): cl(n,'command',f'trigger iles set {v}'); time.sleep(.6)
def boutons(n): return [b['label'] for b in (cl(n,'screen').get('buttons') or [])]
def presse(n,t): r=cl(n,'click-button',t); time.sleep(.8); return r
def ouvre(n): cl(n,'close');cl(n,'select',9);cl(n,'look',90,-50);time.sleep(.3); cl(n,'use-item'); time.sleep(.8); return boutons(n)
def photo(n,f): cl(n,'screenshot',f'/tmp/{f}.png')
def base(p=''): return c('data get storage iles:base '+p).split('contents: ')[-1]
def chat(n,k=2): return cl(n,'messages',k).get('chat')
def dernier(n): return cl(n,'messages',1).get('actionbar')
def sc(n,o): return c(f'scoreboard players get {n} {o}').split(' has ')[-1]
