import zipfile,sys
src,dst=sys.argv[1:3]
M='components."minecraft:custom_data"{carnaval_marotte:1b}'; I=M.replace('carnaval_marotte','iles_poche')
z=zipfile.ZipFile(src);o=zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED);k=0
for i in z.infolist():
    b=z.read(i)
    if i.filename in('data/hdv/function/vente/lire.mcfunction','data/hdv/function/page/vente_objet.mcfunction') and b'iles_poche' not in b:
        L=[]
        for l in b.decode().split('\n'):
            L.append(l)
            if M in l: L.append(l.replace('carnaval_marotte','iles_poche'));k+=1
        b='\n'.join(L).encode()
    o.writestr(i,b)
o.close();assert k==2,k;print('hdv retouché',k)
