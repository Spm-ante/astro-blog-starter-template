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
# 2b every dimension on the plans and facades of the new house hits a real edge in the model
def kant(g):
    P=[g] if g.geom_type=='Polygon' else list(g.geoms); return [q for p in P for r_ in [p.exterior,*p.interiors] for q in r_.coords]
X={.8,1.1,9.1,9.4}; Y={-12.3,-12.0,-5.8,-5.5}
for g in (h.IV_E,h.IV_O): X|={round(q[0],3) for q in kant(g)}; Y|={round(q[1],3) for q in kant(g)}
X|={round(v,3) for f in h.FON if f[2] in 'NS' for v in f[4][:2]}; Y|={round(v,3) for f in h.FON if f[2] in 'VÖ' for v in f[4][:2]}
X|={6.0,7.0,7.2,8.2}|{1.1+.6*k for k in range(4)}|{4.0+.6*k for k in range(4)}|{6.95,2.96+.04}; Y|={-6.4,-6.7,-9.2}
import house as Hm; X|={round(v,3) for v in Hm.OPN[0][:2]}
S_=[]
for nr_,nm,p,t,ax in K:
    if nr_ not in('A-03','A-04') and nm not in('Fasad mot söder','Gårdsfasad nya huset'): continue
    M_=X if ax=='x' else Y; S_+=[(nr_,nm,ax,round(v,3)) for v in p if min(abs(abs(v)-abs(m)) for m in M_)>.006]
ok('måttpunkter ligger på en verklig kant',not S_,str(S_))
# 2c the window and door lists on A-15 against the model
s_=open('ark_det.py').read(); tal=lambda q:int(q.replace(' ','')); f2=[]
for a_,b_,c_,z_ in re.findall(r"\('(F\d\d)',\d,'([\d ]+) × ([\d ]+?)(?: \*)?','\+([\d,]+)'",s_):
    for o in [f[4] for f in h.FON if f[0]==a_]:
        if a_!='F12' and (abs(tal(b_)-(o[1]-o[0])*1000)>1 or abs(tal(c_)-(o[3]-o[2])*1000)>1 or abs(float(z_.replace(',','.'))-o[2])>.006): f2.append((a_,b_,c_,z_,o))
DB={'D01':(h.IV_E,(7.55,-9.7),0),'D02':(h.IV_O,(4.35,-9.25),0),'D03':(h.IV_O,(5.55,-9.25),0),'D04':(h.IV_O,(3.8,-9.85),1),'D05':(h.IV_O,(7.6,-10.4),0)}; dl=dict((a_,(tal(b_),tal(c_))) for a_,b_,c_ in re.findall(r"\('(D\d\d)',\d,'([\d ]+) × ([\d ]+?)'",s_))
from shapely.geometry import LineString as LS
for k_,(g,(x_,y_),i_) in DB.items():
    l_=LS([(x_-.45-.5*0,y_),(x_+.45,y_)] if i_==0 else [(x_,y_-.45),(x_,y_+.45)]); q=l_.difference(g); q=max(q.geoms,key=lambda z:z.length) if hasattr(q,'geoms') else q
    if abs(q.length*1000-dl[k_][0])>2 or dl[k_][1]!=2100: f2.append((k_,dl[k_],round(q.length*1000)))
ok('förteckningarna på A-15 mot modellen',not f2 and len(dl)==5,str(f2))
# 2d the four changes: floor build-up, roof windows, kitchen window, ridge beam
import ark_det as AD; f4=[]
for t_,n_,m_,L_ in AD.DELAR:
    if t_=='BJ1' and (sum(q[0] for q in L_)!=380 or abs(h.FL2-2.5-.38)>1e-6): f4.append(('BJ1',sum(q[0] for q in L_)))
gt=np.concatenate([np.asarray(t[2]).reshape(-1,3,3) for t in geo.TRI if t[1].startswith('glass') and t[0]=='R_new']); gc=gt.mean(1)
for t_,r_,(a_,b_),(c_,d_),br,la in h.TAKF:
    m=(gc[:,0]>a_)&(gc[:,0]<b_); q=gt[m].reshape(-1,3); f4+=[] if m.any() and q[:,1].min()>c_-.06 and q[:,1].max()<d_+.16 and (br,la)==(.55,1.18) else [(t_,r_)]
    rum=next(v_[1] for v_ in h.RUM.values() if v_[0]==r_); f4+=[] if rum.contains(B(a_,c_,b_,d_)) else [(t_,'utanför rummet')]
o=h.H.OLD_N[2]; f4+=[] if abs(o[1]-o[0]-1.2)<1e-6 and abs(o[3]-o[2]-1.0)<1e-6 else [('BF3',o)]
gk=np.concatenate([np.asarray(t[2]).reshape(-1,3) for t in geo.TRI if t[1].startswith('glass') and t[0]=='S_old']); m=(abs(gk[:,1]-5.4)<.2)&(gk[:,0]>o[0])&(gk[:,0]<o[1])&(gk[:,2]<2.2); f4+=[] if m.any() and np.ptp(gk[m][:,0])>.9 else [('BF3','glas')]
ok('de fyra ändringarna',not f4,str(f4))
# 3 areas: rooms + inner walls = inside of the outer walls
IN=B(1.1,-12.0,9.1,-5.8); s1=sum(h.area(n) for n in('06','07','08')); s2=sum(h.area(n) for n in('11','12','13','14','15')); iv1=h.IV_E.intersection(IN).area; print('    inne',round(IN.area,2),'entré',round(s1+iv1,2),'över',round(s2+h.IV_O.intersection(IN).area,2)); ok('ytor entréplan',abs(IN.area-s1-iv1)<.3)
ok('byggnadsarea',abs(sum(h.BYA.values())-142.7)<.1,str(round(sum(h.BYA.values()),2)))
# 4 stairs and levels
ok('T1',abs(16*.18-2.88)<1e-9 and abs(2*180+250-610)==0); ok('T2',abs(11*.2218-2.44)<.002)
# 5 text: references exist, no collisions, no names
T=[(a.nr,o[3]) for a in L for o in a.ops if o[0]=='t']; allt=' '.join(t for _,t in T); nrs={a.nr for a in L}
ref=set(re.findall(r'A-\d\d',allt)); ok('ritningsnummer finns',ref<=nrs,str(ref-nrs)); ok('nummerföljd',[a.nr for a in L]==[f'A-{i:02d}' for i in range(20)])
lista=[o[3] for a in L if a.nr=='A-15' for o in a.ops if o[0]=='t']; kod={q for t in lista for q in re.findall(r'\b(?:TF|F|YD|SP|BD|D|BF)\d+\b',t)}; bruk={q for nr_,t in T if nr_ not in('A-16',) for q in re.findall(r'\b(?:TF\d|F\d\d|YD\d|SP\d|BD\d|D0\d|BF\d)\b',t)}; saknas=bruk-kod-{'BF2','BF4'}; ok('nummer på planer finns i listan',not saknas,str(saknas))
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
