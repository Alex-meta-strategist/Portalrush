import sys,struct,zlib,gzip,re,glob,os
import numpy as np
sys.path.insert(0,'/tmp/w')
import nbtlib_ as nbt
def nom(e):
    if isinstance(e,str): return e.replace('minecraft:','')
    if '' in e: return e[''].replace('minecraft:','')
    n=(e.get('Name') or e.get('id')).replace('minecraft:',''); p=e.get('Properties') or e.get('properties') or {}
    return n+('['+','.join(f'{k}={v}' for k,v in sorted(p.items()))+']' if p else '')
def chunks(d):
    for f in glob.glob(d+'/*.mca'):
        b=open(f,'rb').read()
        for i in range(1024):
            o=struct.unpack_from('>I',b,4*i)[0]>>8
            if not o: continue
            n,c=struct.unpack_from('>IB',b,o*4096); r=b[o*4096+5:o*4096+4+n]
            yield f,i,nbt.loads(b'\x0a'+(zlib.decompress(r) if c==2 else gzip.decompress(r) if c==1 else r)[1:])
def volume(d,x0,x1,z0,z1,y0=-64,ny=384):
    """[y,z,x], bornes multiples de 16"""
    V=np.zeros((ny,z1-z0,x1-x0),np.uint16); noms=['air']; ix={'air':0}; BL=np.zeros(V.shape,np.uint8); SL=np.zeros(V.shape,np.uint8); infos={'lit':0,'n':0}
    for f,i,t in chunks(d):
        cx,cz=int(t['xPos']),int(t['zPos']); a,b=cx*16-x0,cz*16-z0
        if not(0<=a<x1-x0 and 0<=b<z1-z0): continue
        infos['n']+=1; infos['lit']+=bool(t.get('isLightOn'))
        for s in t['sections']:
            y=int(s['Y'])*16-y0
            if not 0<=y<ny: continue
            sl=(slice(y,y+16),slice(b,b+16),slice(a,a+16))
            for k,A in(('BlockLight',BL),('SkyLight',SL)):
                if k in s:
                    q=np.array(s[k],np.int8).astype(np.uint8); u=np.empty(4096,np.uint8);u[0::2]=q&15;u[1::2]=q>>4;A[sl]=u.reshape(16,16,16)
            e=s.get('block_states')
            if not e or not e.get('palette'): continue
            p=[]
            for q in e['palette']:
                n=nom(q)
                if n in('cave_air','void_air'): n='air'
                if n not in ix: ix[n]=len(noms);noms.append(n)
                p.append(ix[n])
            p=np.array(p,np.uint16)
            if 'data' in e and len(p)>1:
                bits=max(4,(len(p)-1).bit_length()); w=np.array(e['data'],np.int64).astype(np.uint64); par=64//bits
                m=(w[:,None]>>(np.arange(par,dtype=np.uint64)*np.uint64(bits)))&np.uint64((1<<bits)-1)
                V[sl]=p[m.ravel()[:4096].astype(int)].reshape(16,16,16)
            else: V[sl]=p[0]
    return V,noms,BL,SL,infos
