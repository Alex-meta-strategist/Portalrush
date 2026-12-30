import socket,json,time,math,re,subprocess,sys
S='/tmp/%s.sock'; NOM=__import__('os').environ.get('ROBOT','Testeur')
class J:
    def __init__(s,n=NOM): s.n=n
    def __call__(s,*a,t=70):
        k=socket.socket(socket.AF_UNIX); k.settimeout(t); k.connect(S%s.n); k.sendall((' '.join(map(str,a))+'\n').encode()); b=b''
        while not b.endswith(b'\n'):
            d=k.recv(1<<16)
            if not d: break
            b+=d
        k.close()
        try: return json.loads(b)
        except Exception: return {'brut':b.decode()[:500]}
def c(x,d=__import__('os').environ.get('SRV','/home/user/srv2')):
    r=subprocess.run(["/home/user/hz/horizon-server-linux-x86_64/horizon-server","--dir",d,"cmd",x],capture_output=True,text=True,timeout=10); return (r.stdout+r.stderr).strip()
j=J()
def pos(): p=j('state')['player']; return p['position'],p['health'],p['food']
