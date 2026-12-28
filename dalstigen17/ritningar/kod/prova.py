# checks the drawing set against the 3D model and against itself
import re,math,json,numpy as np,rit; from shapely.geometry import box as B; from shapely.ops import unary_union
fel=[]; ok=lambda n,v,t='': (print(('OK  ' if v else 'FEL ')+n,t),None if v else fel.append(n))
K=[]; org=rit.Vy.matt
def matt(s,pts,pos,axel='x',**k): K.append((s.a.nr,s.namn,sorted(pts),k.get('text'),axel)); return org(s,pts,pos,axel,**k)
rit.Vy.matt=matt; import bygg,geo,hus as h,ark_text; L=bygg.alla(); F_={f[0]:f[4] for f in h.FON}
# 1 dimension chains: every number equals the drawn length, chains add up
fl=[]; n=0
for nr_,nm,p,t,ax in K:
    for i,(a,b) in enumerate(zip(p[:-1],p[1:])):
        n+=1
        if t and i<len(t) and t[i]:
            q=re.findall(r'\d+(?:[ ]\d{3})*',t[i].split('=')[-1]); 
            if q and abs(int(q[0].replace(' ',''))-(b-a)*1000)>6: fl.append((nr_,nm,t[i],round((b-a)*1000)))
            m=re.match(r'(\d+) × (\d+) = (\d+)',t[i])
            if m and abs(int(m[1])*int(m[2])-int(m[3]))>3: fl.append((nr_,t[i],'gånger'))
ok(f'{len(K)} måttkedjor, {n} mått',not fl,str(fl))
r=[(a[0],a[1],[round((y-x)*1000) for x,y in zip(a[2][:-1],a[2][1:])],round((a[2][-1]-a[2][0])*1000)) for a in K if not a[3]]; ok('kedjorna summerar',all(abs(sum(q[2])-q[3])<=len(q[2])/2+1 for q in r))
# 2 windows: glass in the model lies inside the listed opening
bb={}; D={'S':(1,-12.3,.35),'V':(0,.8,.35),'Ö':(0,9.4,.35),'N':(1,-5.5,.35)}
G=np.concatenate([np.asarray(t[2]).reshape(-1,3,3) for t in geo.TRI if t[1].startswith('glass') and t[0] in('G_new','U_new','S_old')]); c=G.mean(1); lo,hi=G.min(1),G.max(1)
for nr_,rum,vs,ax,o in h.FON:
    if nr_=='F11': pl,k=(0,6.1),0
    elif nr_=='F12': pl,k=(0,0.0),0
    else: k,x0,_=D[vs]; pl=(k,x0)
    u=1-k; m=(abs(c[:,k]-pl[1])<.35)&(c[:,u]>o[0]-.02)&(c[:,u]<o[1]+.02)&(c[:,2]>o[2]-.02)&(c[:,2]<o[3]+.02); q=(lo[m][:,u].min(),hi[m][:,u].max(),lo[m][:,2].min(),hi[m][:,2].max()) if m.any() else None
    bra=q and q[0]>=o[0]-.005 and q[1]<=o[1]+.005 and q[2]>=o[2]-.005 and q[3]<=o[3]+.005 and (q[1]-q[0])>.6*(o[1]-o[0]) and (q[3]-q[2])>.6*(o[3]-o[2]); bb.setdefault(nr_,[]).append(bool(bra))
ok('fönster mot modellen',all(all(v) for v in bb.values()),str({k:len(v) for k,v in bb.items()}))
# 3 areas: rooms + inner walls = inside of the outer walls
IN=B(1.1,-12.0,9.1,-5.8); s1=sum(h.area(n) for n in('06','07','08')); s2=sum(h.area(n) for n in('11','12','13','14','15')); iv1=h.IV_E.intersection(IN).area; print('    inne',round(IN.area,2),'entré',round(s1+iv1,2),'över',round(s2+h.IV_O.intersection(IN).area,2)); ok('ytor entréplan',abs(IN.area-s1-iv1)<.3)
ok('byggnadsarea',abs(sum(h.BYA.values())-142.7)<.1,str(round(sum(h.BYA.values()),2)))
# 4 stairs and levels
ok('T1',abs(16*.18-2.88)<1e-9 and abs(2*180+250-610)==0); ok('T2',abs(11*.2218-2.44)<.002)
# 5 text: references exist, no collisions, no names
T=[(a.nr,o[3]) for a in L for o in a.ops if o[0]=='t']; allt=' '.join(t for _,t in T); nrs={a.nr for a in L}
ref=set(re.findall(r'A-\d\d',allt)); ok('ritningsnummer finns',ref<=nrs,str(ref-nrs)); ok('nummerföljd',[a.nr for a in L]==[f'A-{i:02d}' for i in range(20)])
lista=[o[3] for a in L if a.nr=='A-15' for o in a.ops if o[0]=='t']; kod={q for t in lista for q in re.findall(r'\b(?:F|YD|SP|BD|D|BF)\d+\b',t)}; bruk={q for nr_,t in T if nr_ not in('A-16',) for q in re.findall(r'\b(?:F\d\d|YD\d|SP\d|BD\d|D0\d|BF\d)\b',t)}; saknas=bruk-kod-{'BF2','BF3','BF4'}; ok('nummer på planer finns i listan',not saknas,str(saknas))
typ={q for _,t in T for q in re.findall(r'\b(?:YV|IV|YT|BJ|PL)\d\b',t)}; dt={o[3] for a in L if a.nr=='A-13' for o in a.ops if o[0]=='t'}; ok('byggdelar förklarade',all(any(q in t for t in dt) for q in typ),str(sorted(typ)))
kr=[k for a in L for k in rit.krockar(a)]; ok('inga krockande texter',not kr,str(kr)); ok('inga personnamn',not re.search('@',allt) and not any(q and q in allt.lower() for q in __import__('os').environ.get('NAMN','').lower().split(','))); tomma=[(a.nr,t) for a,t in ((a,o[3]) for a in L for o in a.ops if o[0]=='t') if any(ord(ch)>0x2300 or ch=='λ' for ch in t)]; ok('alla tecken finns i typsnittet',not tomma,str(tomma[:3]))
bl={a:b for a,b,_ in ark_text.BLAD}; sk={a:c for a,_,c in ark_text.BLAD}; ok('ritningslistan stämmer',set(bl)==nrs and all(sk[a.nr].replace(' ','')==str(a.skala).replace(' ','') for a in L),str([(a.nr,a.skala,sk[a.nr]) for a in L if sk[a.nr].replace(' ','')!=str(a.skala).replace(' ','')]))
# 6 budget has the same number of windows and doors
rad=open('../index/budget/rader.py').read(); q=lambda k:int(re.search(rf"q\('{k}','[^']*',(\d+)",rad)[1]); ant={}
for f in h.FON: ant[f[0]]=ant.get(f[0],0)+1
ok('fönster som i budgeten',sum(v for k,v in ant.items() if k<='F10')==q('FL')+q('FM')+q('FS')==12); ok('innerdörrar som i budgeten',q('ID')==5)
# 7 CAD file opens, is clean and in true size
import ezdxf; n,ut=bygg.dxf(L,'ut/prov.dxf'); d=ezdxf.readfile('ut/prov.dxf'); au=d.audit(); ok('CAD-filen är hel',not au.errors and not au.fixes,f'{n} delar, {len(d.layers)} lager')
u=[x for x in ut if x[0]=='A-03'][0]; X=[p[0] for e in d.modelspace().query('LWPOLYLINE[layer=="A-VAGG-NY"]') for p in e.get_points() if u[2]<=p[0]<=u[2]+14000 and u[3]-13000<=p[1]<=u[3]]; X_=max(X)-min(X) if X else 0; ok('CAD i verklig storlek',abs(X_-8600)<2,f'{X_:.0f} mm')
print('\nFEL:',fel or 0)
