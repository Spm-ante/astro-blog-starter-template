from se import *; import plan as p, tomt; from sekt import platta, BET, CEL; from ark_plan import noter, std_fork, forklaring, RUTA, snittpil, NV
from plan import NYF, GAF
def namn(v,L,h_=2.3):
    for x,y,n in L: v.text(x,y,h.RUM[n][0].replace('Kök och allrum','Kök, allrum').replace('Hall och trappa','Hall'),h_,'B',halo=True,dy=1); v.text(x,y,f'{n}  {nr(h.area(n))} m²',1.9,halo=True,dy=-2.1)
def a_ovr():
    a=Ark('A-01','Översiktsplaner','1:100','Hela huset, båda planen'); a.rubrik(15,279,'Entréplan','1:100. Golv ±0,00.'); v=Vy(a,52,44,100,.0,-12.3,'Översikt entréplan')
    p.vinter(v,False); p.ny_entre(v,False); p.gamla(v,False); p.forhall(v,False); namn(v,[(2.7,-8.6,'07'),(7.0,-8.6,'06'),(7.75,-10.45,'08'),(6.2,-1.6,'05'),(4.5,6.45,'01'),(1.45,1.75,'03'),(1.95,4.0,'04'),(4.25,1.7,'02')])
    v.matt([.8,9.4],-13.05,av=-12.3); v.matt([-12.3,-5.5,0,5.5,7.7],-1.0,'y',av=-.0,stj=(2,)); v.matt([-12.3,7.7],-1.5,'y'); v.matt([0,8.9],9.85 if False else -.9 if False else 9.7,stj=True) if False else None; v.matt([3.63,8.77],-5.15) if False else None
    for q0,q1,n,d in (((6.6,-13.2),(6.6,-12.4),'A',(1,0)),((4.5,10.0),(4.5,9.5),'A',(1,0)),((3.34,-.4),(3.34,.2),'C',(1,0)),((3.34,8.7),(3.34,8.2),'C',(1,0)),((8.66,-13.2),(8.66,-12.4),'B',(1,0)),((8.66,-4.95),(8.66,-5.4),'B',(1,0)),((-.35,-7.6),(.6,-7.6),'E',(0,1)),((10.2,-7.6),(9.5,-7.6),'E',(0,1)),((-.45,2.2),(-.1,2.2),'G',(0,1)),((9.7,2.2),(9.0,2.2),'G',(0,1))): halvpil(v,q0,q1,n,d)
    a.rubrik(178,279,'Övre plan','1:100. Nya huset +2,88 och loftet +2,44.'); w=Vy(a,186,44,100,.0,-12.3,'Översikt övre plan'); p.ny_over(w,False); p.loft(w,False); w.rect(3.66,8.74,-5.48,-.02,w=.18,lay='TAK'); [w.line((x,-5.48),(x,-.02),w=.09,c=GRA,lay='TAK') for x in h.VXS]; w.line((3.66,-2.75),(8.74,-2.75),w=.13,lay='TAK'); w.text(6.2,-3.9,'Glastak',2.3,'B',halo=True); w.text(6.2,-3.9,'sett uppifrån',1.9,c=GRA,halo=True,dy=-3)
    q=[(2.9,5.5),(6.1,5.5),(6.1,7.7),(2.9,7.7)]; w.poly([(2.66,5.5),(2.66,8.12),(6.34,8.12),(6.34,5.5)],.18,lay='TAK'); w.line((4.5,5.5),(4.5,8.12),w=.13,lay='TAK'); w.text(4.5,6.9,'Tak över förhall',2.0,c=GRA,halo=True)
    namn(w,[(2.7,-6.5,'12'),(6.3,-7.4,'13'),(2.3,-10.95,'14'),(7.75,-11.35,'15'),(6.3,-9.8,'11'),(6.4,2.0,'21')]); w.matt([.8,9.4],-13.05,av=-12.3)
    x=300; a.text(x,279,'Rum och golvytor',2.8,'S'); y=a.tabell(x,277,[('Nr',9,'l'),('Rum',48,'l'),('m²',14,'r'),('Ritning',34,'l')],['Entréplan']+[(n,h.RUM[n][0],nr(h.area(n)),{'01':'A-05','02':'A-05','03':'A-05','04':'A-05','05':'A-06','06':'A-03','07':'A-03','08':'A-03'}[n]) for n in ('01','02','03','04','05','06','07','08')]+['Övre plan']+[(n,h.RUM[n][0],nr(h.area(n)),'A-05' if n=='21' else 'A-04') for n in ('11','12','13','14','15','21')],2.3,4.7)
    e=sum(h.area(n) for n in ('01','02','03','04','05','06','07','08')); o=sum(h.area(n) for n in ('11','12','13','14','15')); y=a.para(x,y-5,f'Entréplan {nr(e)} m² och nya husets övervåning {nr(o)} m². Loftet räknas inte in: takhöjden avgör om någon del är boarea.',105,2.3)
    b=h.BYA; y-=4; a.text(x,y,'Byggnadsarea',2.8,'S'); y=a.tabell(x,y-1,[('Del',71,'l'),('m²',14,'r'),('',20,'l')],[('Lilla huset, befintligt',nr(b['gamla']),''),('Vinterträdgård',nr(b['vinter']),'ny'),('Nya huset',nr(b['nya']),'ny'),('Förhall',nr(b['forhall']),'ersätter verandan'),('Summa',nr(sum(b.values())),'av 160 tillåtna')],2.3,4.7,huvud=False)
    y=std_fork(a,x,y-7); a.para(x,y-1,'Ringarna med bokstav visar var sektionerna A–G är tagna. D och F finns på A-06.',105,2.3); skalstock(a,186,262-7,100,[0,1,2,3,4,5]) if False else skalstock(a,300,40,100,[0,1,2,3,4,5]); norr(a,30,258,7,NV); return a
def halvpil(v,q,o,namn,d):
    q,o=np.array(q,float),np.array(o,float); u=(o-q)/np.linalg.norm(o-q); X,Y=v.X(q[0]),v.Y(q[1]); v.a.line((X,Y),(v.X(o[0]),v.Y(o[1])),w=.5); X0,Y0=X-u[0]*2.6,Y-u[1]*2.6; v.a.circ(X0,Y0,2.6,.25,fill=VIT); v.a.text(X0,Y0-.9,namn,2.5,'B','c'); e=np.array(d,float); n=np.array([-e[1],e[0]]); c=np.array([X0,Y0])+e*2.7; v.a.poly([tuple(c+e*1.7),tuple(c+n*1.4),tuple(c-n*1.4)],None,fill=INK)
# ---------------------------------------------------------------- site
C_,S_=math.cos(math.radians(29.5)),math.sin(math.radians(29.5)); no=lambda q:(q[0]*C_+q[1]*S_,-q[0]*S_+q[1]*C_)
HUS=dict(gamla=[(0,0),(8.9,0),(8.9,5.5),(0,5.5)],nya=[(.8,-12.3),(9.4,-12.3),(9.4,-5.5),(.8,-5.5)],vinter=[(3.63,-5.5),(8.77,-5.5),(8.77,0),(3.63,0)],forhall=[(2.9,5.5),(6.1,5.5),(6.1,7.7),(2.9,7.7)])
def niv(v,x0,x1,y0,y1,steg,tr,etik,ram=None,st=.25):
    import contourpy; X,Y=np.arange(x0,x1+1e-6,st),np.arange(y0,y1+1e-6,st); XX,YY=np.meshgrid(X,Y); Z=tomt.z(XX.ravel(),YY.ravel()).reshape(XX.shape)
    from scipy.ndimage import gaussian_filter; Z=gaussian_filter(Z,1.6); g=contourpy.contour_generator(X,Y,Z,line_type='Separate')
    for lv in np.arange(math.floor(Z.min()/steg)*steg,Z.max(),steg):
        for L in g.lines(lv):
            if len(L)<14: continue
            q=LineString(L).simplify(.05); q=q.intersection(ram) if ram is not None else q
            for r in (q.geoms if hasattr(q,'geoms') else [q]):
                if r.is_empty or r.length<3: continue
                v.line(*[tr(c) for c in r.coords],w=.18 if abs(lv-round(lv))<1e-6 else .09,c='#9a8f7f',lay='HOJDKURVA')
                if etik and abs(lv-round(lv))<1e-6 and r.length>8: m=tr(r.interpolate(.5,normalized=True).coords[0]); v.text(*m,f'{lv:.0f}',2.0,c='#7d715f',halo=True,dy=-.7)
def a_sit():
    a=Ark('A-02','Situationsplan och markplan','1:400, 1:200, 1:50','Överby 6:21, 2 326 m²'); GR=tomt.GRANS; from shapely.geometry import LineString as LS
    a.rubrik(15,279,'Situationsplan','1:400. Norr är uppåt.'); v=Vy(a,45,52,400,-17.6,-46.8,'Situationsplan'); T=Pg([no(q) for q in GR]); TM=Pg(GR); 
    niv(v,-9,19,-24,17,1.0,no,True,TM)
    kant=LS([GR[0],GR[1]]).buffer(6).intersection(TM); kn=Pg([no(q) for q in kant.exterior.coords]); v.skraff(kn,2.2,45,.18,'#8d958f','PRICK','prick'); v.geom(kn,.13,GRA,None,'GRANS',dash='kort')
    v.poly([no(q) for q in GR],.5,ROD,None,'punkt',lay='GRANS')
    for k,q in HUS.items(): v.poly([no(r) for r in q],.35,INK,{'gamla':'#d7dad7','nya':NYF,'vinter':'#c9d9de','forhall':NYF}[k],lay='HUS')
    for q in GR: v.circ(*no(q),.35,.25,ROD,VIT,lay='GRANS')
    for i,(q,r) in enumerate(zip(GR,np.roll(GR,-1,0))):
        L=np.linalg.norm(r-q); m=np.array(no((q+r)/2)); d=np.array(no(r))-np.array(no(q)); an=math.degrees(math.atan2(d[1],d[0])); an=an-180 if an>90 else an+180 if an<-90 else an; c=np.array(T.centroid.coords[0]); n=(m-c)/np.linalg.norm(m-c); v.a.text(v.X(m[0])+n[0]*3.4,v.Y(m[1])+n[1]*3.4-.8,f'{nr(L)} m',2.2,'M','c',an,ROD)
    def avst(hus,i,t0=.5,txt=None):
        from shapely.ops import nearest_points; A=Pg(HUS[hus]); K=LS([GR[i],GR[(i+1)%5]]); q,r=nearest_points(A,K); q,r=no(q.coords[0]),no(r.coords[0]); L=math.dist(q,r); v.line(q,r,w=.18,c=BLA,lay='MATT'); [v.circ(*k,.18,None,fill=BLA) for k in (q,r)]; v.text(q[0]+(r[0]-q[0])*t0,q[1]+(r[1]-q[1])*t0,f'{nr(L)}',2.3,'S',c=BLA,halo=True,dy=-.8,lay='MATT'); return L
    D=[avst('nya',4,.5),avst('nya',2,.55),avst('gamla',2,.6),avst('forhall',0,.5),avst('nya',3,.5),avst('gamla',4,.5)]
    v.text(*no((-10,30)),'Dalstigen',2.8,'I',halo=False,rot=2.5,dy=10.5) if False else None; m=np.array(no((GR[0]+GR[1])/2)); v.text(m[0],m[1],'Dalstigen (väg)',2.6,'I',c=GRA,rot=-5,dy=7.5); v.text(*no((30.5,8)),'Natur',2.6,'I',c=GRA,rot=-83,dx=-2); v.text(*no((-15,-10)),'Överby 6:20',2.4,'I',c=GRA,dx=2)
    v.text(*no((5.1,-9.3)),'Nya',2.1,'B',c=VIT); v.text(*no((4.4,2.7)),'Lilla',2.1,'B'); norr(a,27,250,7,0); skalstock(a,45,41,400,[0,5,10,20,30])
    a.rubrik(172,279,'Markplan','1:200. Vriden så att huset ligger rakt.'); w=Vy(a,190,72,200,-6,-18.5,'Markplan'); X0,X1,Y0,Y1=-6,18.5,-18.5,11.5; niv(w,X0,X1,Y0,Y1,.5,lambda q:q,True); w.rect(X0,X1,Y0,Y1,w=.13,c=GRA)
    ram=B(X0,Y0,X1,Y1); 
    for i in (4,): q=LS([GR[i],GR[(i+1)%5]]).intersection(ram); w.line(*q.coords,w=.5,c=ROD,dash='punkt',lay='GRANS')
    f4=LS([GR[4],GR[0]]).parallel_offset(4,'right'); q=f4.intersection(ram); (w.line(*q.coords,w=.18,c=ROD,dash='kort',lay='GRANS') if not q.is_empty else None)
    for k,q in HUS.items(): w.poly(q,.35,INK,{'gamla':'#e3e5e3','nya':'#c3c9c5','vinter':'#dfe9ec','forhall':'#c3c9c5'}[k],lay='HUS')
    # retaining wall, drainage, levels
    import mur
    for l_ in (mur.NEDRE,mur.OVRE): g_=U([B(l_[0][0],l_[0][1]-mur.TJ,l_[1][0]+mur.TJ,l_[1][1]),B(l_[1][0],l_[1][1]-mur.TJ,l_[1][0]+mur.TJ,l_[2][1])]); w.geom(g_,.25,INK,'#c9c4b8',lay='MARK_NY')
    w.line((3.35,-5.1),(.4,-5.1),(.4,-12.7),(9.8,-12.7),(9.8,-5.1),(9.05,-5.1),(9.05,.0),w=.25,c=BLA,dash='streck',lay='VVS')
    w.line((6.6,-14.78),(3.2,-17.1),w=.13); w.a.circ(w.X(6.6),w.Y(-14.78),.42,None,fill=INK); w.text(1.2,-17.5,f'Två stödmurar i natursten, ca {round(mur.YTA)} m²',2.2,'S','l',halo=True); w.text(1.2,-17.5,'högst 1,0 m var, avsats 1,0 m emellan',2.2,'R','l',halo=True,dy=-3.1); w.pil((9.8,-8.4),'Dränering runt nya huset',(12.6,-8.4),2.2); [w.text(*q_,t_,2.0,'S',halo=True) for q_,t_ in (((5.1,-13.1),'+15,75'),((8.4,-14.27),'+16,75'))]
    snittpil(w,(9.0,-12.75),(9.0,-15.7),'H',(-1,0),3.0)
    for x,y,dx,dy in ((.8,-12.3,-6,-3.4),(9.4,-12.3,8.5,2.6),(9.4,-5.5,8,1),(.8,-5.5,-7,1),(8.9,0,7,-1),(8.9,5.5,7,1.5),(0,5.5,-7,1.5),(0,0,-7,-3),(6.1,7.7,6.5,2),(2.9,7.7,-6.5,2)):
        z=float(tomt.z(x,y)[0]); w.circ(x,y,.10,None,fill=ROD); w.text(x,y,f'+{nr(z,2)}',2.1,'M',c=ROD,halo=True,dx=dx,dy=dy)
    for (x,y),t,u in (((5.1,-9.2),'Nya huset','FG +16,05'),((6.2,-2.9),'Vinterträdgård','FG +16,05'),((4.4,2.3),'Lilla huset','FG +16,05 *'),((4.5,6.3),'Förhall','')): w.text(x,y,t,2.5,'B',dy=.8); w.text(x,y,u,2.2,dy=-3)
    w.rect(-1.6,.8 if False else 0,-5.5,0,w=.13,c=GRA,dash='kort'); w.text(1.2,-2.4,'Gård',2.4,'B'); w.text(1.2,-2.4,'+15,95',2.2,dy=-3.6); w.tag(4.5,9.9,'Entré',dy=0); w.matt([-12.3,-5.5,0,5.5,7.7],-7.0,'y'); w.matt([.8,9.4],-15.0) if False else None; norr(a,182,247,6,NV); skalstock(a,190,62,200,[0,1,2,3,4,5,10])
    x=318; y=noter(a,x,279,87,['**Underlag:** gräns ur detaljplanekartan, höjder ur Lantmäteriets höjddata (RH2000). Gränsen kan avvika ±0,5 m. **Nybyggnadskarta** krävs före bygglov och utsättning.',f'Nya huset ligger {nr(D[0])} m från gränsen i väster. Detaljplanen kräver minst 4,0 m (tunn röd linje).','Marken inom 6 m från vägen får inte bebyggas (prickad yta).','**±0,00 = +16,05** är antaget. Golvet i lilla huset mäts in först.','Röda höjder är dagens mark vid hushörnen. Ny mark intill husen +15,55 (0,50 under golv). Söder och öster om nya huset +15,75 (0,30 under golv). Fall minst 1:20 ut från huset.','Sydöstra hörnet skärs in i slänten. Räkna med ca 60 m³ schakt för husen och upp till 84 bakom murarna, ungefär hälften berg. **Provgräv i alla fyra hörn**: där berget står fast behövs ingen mur, bara en ren bergskärning.','**Stödmurarna** staplas utan betong, 600 breda i botten. Avsatsen är smal, så den övre trycker på den nedre. Därför läggs **geonät** i tre lager packad morän eller bergkross, 1,6 m in, där murarna är dubbla. Alternativ: vinkelstöd i betong. Konstruktören väljer.','Dagvatten tas om hand på tomten: utkastare eller stenkista minst 5 m från huset. Läge väljs efter provgrävning.','Ledningar för vatten, avlopp, el och fiber beställs utsatta via Ledningskollen före schakt.','Upplag, kran och containrar: från vägen i norr. Infart och bärighet gås igenom på plats.'],2.25)
    a.text(x,y-3,'Planbestämmelser, detaljplan 377',2.8,'S'); y=a.tabell(x,y-4,[('',38,'l'),('Tillåtet',21,'l'),('Förslag',28,'l')],[('Byggnadsarea','160 m²',f'{nr(sum(h.BYA.values()))} m²'),('Våningar','II','II'),('Byggnadshöjd','6,0 m','5,8–6,1 m, kontrolleras'),('Till tomtgräns','minst 4,0 m',f'{nr(D[0])} m'),('Tak','sadeltak','sadeltak'),('Nock–takfot','högst ½ höjd','0,32'),('Fasad','trä eller puts','trä')],2.2,4.6,fet0=False)
    # section H-H through the retaining walls
    a.rubrik(318,y-9,'Sektion H–H','1:50, genom stödmurarna, sedd mot väster'); s=Vy(a,320,49,50,11.85,-1.02,'Sektion H-H stödmurar'); u0,u1=11.85,16.0
    from sekt import marklinje; f=lambda *q:B(q[0],q[2],q[1],q[3]); jord='#ece6da'
    uu=np.linspace(u0,u1,80); zz=mur.mz(np.full_like(uu,9.0),-uu); botten=-1.0
    ny=[(12.3,GS_),(13.6,GS_),(13.6,-.5),(14.1,-.5),(14.05,.70),(14.6,.70),(14.6,.50),(15.1,.50),(15.07,mur.T2),*[(float(q),min(float(z_),mur.T2+(q-15.07)/1.5)) for q,z_ in zip(uu,zz) if q>15.1]]
    s.poly([(12.3,botten),*ny,(u1,botten)],None,fill=jord,lay='MARK_NY')
    for e0,e1,z0,z1 in ((14.20,14.45,-.50,.55),(15.20,15.45,.50,1.55)): s.geom(f(e0,e1,z0,z1),None,INK,VIT,lay='DRANERING'); s.skraff(f(e0,e1,z0,z1),1.3,60,.12,GRA,dash='prick'); s.line((e1,z0),(e1,z1),(e0+.02,z1),w=.25,c=BLA,dash='kort',lay='DRANERING'); s.circ(e0+.16,z0+.10,.05,.3,BLA,VIT,lay='DRANERING')
    [s.line((14.02,q),(15.20,q),w=.35,c=GRON,dash='streck',lay='GEONAT') for q in (-.36,-.06,.24)]
    s.geom(f(12.55,12.95,-.95,-.45),None,INK,VIT,lay='DRANERING'); s.skraff(f(12.55,12.95,-.95,-.45),1.3,60,.12,GRA,dash='prick'); s.circ(12.75,-.82,.05,.3,BLA,VIT,lay='DRANERING')
    for x0_,z0_ in ((13.55,-.5),(14.55,.5)): s.geom(f(x0_,x0_+.70,z0_-.2,z0_),.13,INK,VIT,lay='DRANERING'); s.skraff(f(x0_,x0_+.62,z0_-.2,z0_),1.1,60,.12,GRA,dash='prick')
    mur.stenmur(s,13.6,-.5,.70); mur.stenmur(s,14.6,.5,mur.T2,frö=5)
    s.poly([(u0,-.44),(12.2,-.44),(12.2,-.04),(u0,-.04)],.25,INK,'#d9dcd9',lay='GRUND'); s.rect(12.2,12.3,-.55,-.05,w=.18,fill=VIT,lay='GRUND'); s.rect(12.0,12.3,-.05,1.55,w=.35,fill=NYF,lay='VAGG_NY'); s.text(12.15,.75,'Nya huset',2.1,'S',rot=90,dx=.8,c=VIT)
    marklinje(s,[[(12.3,GS_),(13.58,GS_)],[(14.05,.70),(14.6,.70)]],hatch=False); s.line(*ny[8:],w=.5,lay='MARK_NY'); s.line(*zip(uu[uu>12.32],zz[uu>12.32]),w=.25,c=ROD,dash='streck',lay='MARK_BEF')
    s.matt([12.3,13.6,14.6],2.28,av=2.0); s.matt([GS_,.70],13.42,'y'); s.matt([.70,mur.T2],14.42,'y')
    for q_,t_ in ((( 12.9,GS_),'−0,30'),((14.32,.70),'+0,70')): s.text(*q_,t_,2.0,'M',dy=1.0)
    s.pil((15.32,.72),'Makadam\noch duk',(15.52,.92),2.0,'l',fet=False); s.pil((15.12,-.06),'Geonät, tre lager,\n1,6 m in',(15.28,-.30),2.0,'l',c=MORK,fet=False); s.pil((15.75,float(mur.mz(9.0,-15.75)[0])),'Dagens mark',(15.35,2.45),2.0,'l',c=ROD,fet=False); s.pil((13.75,-.62),'Packad makadam 200',(14.15,-.88),2.0,'l',fet=False)
    return a
GS_=-.3
# ---------------------------------------------------------------- demolition
def a_riv():
    a=Ark('A-07','Rivningsplan','1:50, 1:100','Lilla huset, dagens planlösning'); a.rubrik(15,279,'Entréplan i dag','1:50. Rött rivs eller flyttas.'); v=Vy(a,42,86,50,0,0,'Rivningsplan')
    ops=[h.op('x',0,h.WT,h.H.OLD_S[0]),h.op('x',0,h.WT,(5.26,6.85))]+[h.op('x',5.5-h.WT,5.5,o) for o in (*h.H.OLD_N[:2],h.OLD_BF3)]+[h.op('y',8.9-h.WT,8.9,o) for o in h.H.OLD_E]; W=h.vagg(h.G_,h.GI,ops); bort=B(4.9,0,7.6,h.WT).union(B(h.H.OLD_N[2][0],5.5-h.WT,h.OLD_BF3[0],5.5)); v.geom(W.difference(bort),.35,INK,GAF,lay='VAGG_BEF'); v.geom(h.GA_I,.25,INK,GAF,lay='VAGG_BEF')
    R=dict(lay='RIVS'); 
    for g in [W.intersection(bort),B(5.70,3.23,5.80,5.33),B(5.80,3.23,7.68,3.33)]: v.geom(g,.35,ROD,'#f7e3dd',lay='RIVS',dash='riv',hatch=(1.3,45,.09,ROD))
    for t,_,w,ax,o in h.BEF: lo,hi={'S':(0,h.WT),'N':(5.5,5.5-h.WT),'Ö':(8.9,8.9-h.WT)}[w]; p.fon(v,ax,lo,hi,*(o[:2] if t!='BF3' else h.OLD_BF3))
    r=lambda *q,**k:v.rect(*q,w=.25,c=ROD,dash='riv',lay='RIVS',**k)
    p.dorr(v,(5.26,.05),(6.05,.05),(0,1),w=.18,c=ROD,lay='RIVS'); p.dorr(v,(6.85,.05),(6.06,.05),(0,1),w=.18,c=ROD,lay='RIVS')
    p.dorr(v,(4.13,5.47),(4.53,5.47),(0,1)); p.dorr(v,(4.93,5.47),(4.53,5.47),(0,1)); p.dorr(v,(2.88,2.242),(2.88,2.978),(-1,0)); p.dorr(v,(2.88,5.208),(2.88,4.472),(-1,0))
    r(6.69,7.46,5.5-h.WT,5.5); r(5.80,8.73,4.73,5.33); r(5.80,6.45,3.33,4.73); r(6.95,7.6,4.85,5.20); r(8.13,8.73,4.73,5.33); [v.circ(x,y,.09,.18,ROD,lay='RIVS') for x in (6.0,6.27) for y in (3.62,3.90)]
    r(2.98,3.62,3.42,4.36); [v.line((3.05,3.47+.12*k),(3.4,3.47+.12*k),w=.13,c=ROD,lay='RIVS') for k in range(8)]
    r(.20,1.05,3.47,4.35); r(.76,1.14,4.75,5.31); r(1.45,2.05,4.90,5.31)
    r(3.09,5.91,5.5,6.83); [v.line((3.09,5.5+.19*k),(5.91,5.5+.19*k),w=.09,c=ROD,dash='kort',lay='RIVS') for k in range(1,7)]; [r(x-.06,x+.06,6.68,6.8) for x in (3.16,5.84)]; [r(3.98,5.18,6.83+.24*k,7.07+.24*k) for k in range(4)]
    v.rect(4.2,4.72,2.95,3.47,w=.25,c=INK,dash='streck'); v.text(4.46,3.15,'Murstock?',2.0,'S',halo=True)
    for (x,y),n in (((6.25,.09),'1'),((5.75,4.2),'2'),((7.2,4.35),'3'),((3.35,3.9),'4'),((1.5,4.25),'5'),((4.5,6.2),'6'),((6.86,5.72),'11'),((1.0,2.0),'7')): v.tag(x,y,n,form='c',c=ROD,h=2.4) if n!='7' else None
    v.text(1.5,1.6,'Sovrum',2.8,'B',halo=True); v.text(1.5,1.6,'ytskikt och el',2.1,halo=True,dy=-3.4); v.text(4.3,2.2,'Allrum',2.8,'B',halo=True); v.text(7.0,3.85,'Kök',2.8,'B',halo=True); v.text(2.2,4.0,'Bad',2.8,'B',halo=True)
    v.matt([0,4.9,7.6,8.9],-.75,av=0,text=['4900','2700 ny öppning','1300']); v.matt([5.26,6.85],-.42,text=['1590* i dag']); v.matt([0,8.9],-1.1,stj=True); v.matt([0,5.5],-.6,'y',av=0,stj=True)
    a.rubrik(258,279,'Loft och tak','1:100'); w=Vy(a,268,196,100,0,0,'Rivning loft'); w.geom(h.vagg(h.G_,h.GI,[]),.25,INK,GAF,lay='VAGG_BEF')
    w.geom(B(3.7,-.6,9.45,-.02),.35,ROD,'#f7e3dd',lay='RIVS',dash='riv',hatch=(1.3,45,.09,ROD)); w.poly([(-.55,-.6),(9.45,-.6),(9.45,6.1),(-.55,6.1)],.13,GRA,None,'streck'); w.geom(B(2.98,3.02,3.68,4.34),.35,ROD,'#f7e3dd',lay='RIVS',dash='riv',hatch=(1.3,45,.09,ROD)); [w.geom(B(x0,2.33,x1,3.17),.35,ROD,'#f7e3dd',lay='RIVS',dash='riv') for x0,x1 in ((0,.17),(8.73,8.9))]; w.geom(B(2.66,5.5,6.34,6.1),.25,ROD,None,lay='RIVS',dash='riv')
    w.line((0,2.75),(8.9,2.75),w=.13,c=GRA,dash='punkt'); w.rect(4.2,4.72,2.95,3.47,w=.25)
    for (x,y),n in (((6.6,-.31),'7'),((4.1,4.0),'8'),((.7,3.5),'9'),((8.2,3.5),'9'),((4.5,5.45),'10')): w.tag(x,y,n,form='c',c=ROD,h=2.2)
    x=258; y=a.tabell(x,176,[('Nr',8,'l'),('Rivs eller öppnas',84,'l'),('Att tänka på',55,'l')],[('1','Yttervägg mot söder för öppning 2 700 × 2 050','Taket stämpas först. Ny balk 165 × 225 på två stolpar och nya plintar'),('2','Köksväggar','Kontrollera att de inte bär'),('3','Köksinredning, vitvaror, golv i kök','El och vatten kopplas bort av behörig'),('4','Stege till loftet',''),('5','Hela badrummet, till stommen','Kontrollera bjälklaget för fukt'),('6','Verandan: trappa, golv, räcken, tak','Gavelns snickerier sparas'),('7','Takutsprång mot gården, 5,75 m långt','Kapas i liv med väggen. Rännan byggs om'),('8','Bjälklag för lofttrappan, 700 × 1 320','Avväxlas. Bjälkarna är inte kända'),('9','Hål för två halvrunda fönster, radie 420','Vindstyvning och nockstöd kontrolleras'),('10','Taktegel där förhallens tak ansluter','Läggs tillbaka'),('11','Köksfönster BF3. Hålet breddas till 1 200 × 1 000','Väggen stämpas. Ny balk över öppningen')],2.3,5.0)
    y=noter(a,x,y-6,147,['**Materialinventering före rivning**: asbest i mattor, fix och skivor, PCB och annat farligt avfall. Kontrollplan och rivningsplan ingår i kommunens ärende.','Murstocken: läget är taget från taket. Det är okänt om den går ner i rummet, om den används och om den bär något. Avgörs på plats innan kök och loft beställs.','Dagens planlösning är tolkad från mäklarens planritning och bilder.','Tegel, panel, dörrar och bröstpanel som går att använda igen sparas.'],2.3)
    forklaring(a,42,57,[('Rivs, tas bort eller flyttas',lambda x,y:a.rect(x,y-.4,8.5,2.9,.35,ROD,'#f7e3dd','riv')),('Behålls',RUTA(GAF)(a))]); skalstock(a,150,48,50,[0,1,2,3,4]); norr(a,27,258,7,NV); return a
# ---------------------------------------------------------------- foundations and roofs
def a_gt():
    a=Ark('A-12','Grundplan och takplan','1:100','Principer. Dimensioner enligt konstruktören'); a.rubrik(15,279,'Grundplan','1:100. Plattor sedda uppifrån, utan golv.'); v=Vy(a,46,44,100,0,-12.3,'Grundplan')
    def pl(x0,x1,y0,y1,kant=.4,sidor='NSVO'):
        v.geom(B(x0,y0,x1,y1),.35,INK,'#eceeec',lay='GRUND'); a_,b_=x0+(kant if 'V' in sidor else 0),x1-(kant if 'O' in sidor else 0); c_,d_=y0+(kant if 'S' in sidor else 0),y1-(kant if 'N' in sidor else 0); v.rect(a_,b_,c_,d_,w=.18,dash='streck',lay='GRUND')
    pl(.84,9.36,-12.26,-5.54); pl(3.63,8.77,-5.48,-.02); pl(2.96,6.04,5.55,7.66,sidor='NVO')
    v.rect(5.75,6.25,-11.86,-5.94,w=.18,dash='streck',lay='GRUND'); v.text(6.0,-7.6,'Förstyvning under bärlinje',1.9,rot=90,halo=True,c=MORK)
    v.poly([(0,0),(8.9,0),(8.9,5.5),(0,5.5)],.25,INK,None,lay='GRUND')
    for x in (.3,3.0,5.9,8.6):
        for y in (.25,2.75,5.25): v.rect(x-.17,x+.17,y-.17,y+.17,w=.25,fill=GAF,lay='GRUND')
    v.text(4.45,1.5,'Befintliga plintar *',2.3,'S',halo=True); v.text(4.45,1.5,'antal, läge och djup okänt',2.0,halo=True,dy=-3.2,c=GRA)
    for x in h.SPX: v.rect(x-.3,x+.3,-.02,.55,w=.35,c=BLA,lay='GRUND')
    v.text(7.7,.75,'Nya plintar för SP1',2.0,'S',c=BLA,halo=True,dx=-2)
    [v.rect(xg-.045,xg+.045,y-.045,y+.045,w=.25,fill=INK,lay='GRUND') for xg,y in {*((xg,y) for xg in (3.7,8.7) for y in h.VYS),*((x,h.VYS[0]) for x in h.VSX)}]
    for x0,x1 in ((.84,1.64),(8.56,9.36)): v.rect(x0,x1,-9.4,-8.4,w=.35,c=BLA,lay='GRUND')
    v.text(1.35,-7.95,'Mer armering',1.9,'S',c=BLA,halo=True,a='l'); v.text(1.35,-7.95,'under nockstolparna',1.9,c=BLA,halo=True,a='l',dy=-2.6)
    for i,(x,y) in enumerate(((.05,-4.75),(10.15,-4.75),(10.15,-13.05),(.05,-13.05))): v.circ(x,y,.2,.35,ROD,VIT,lay='PROVGROP'); v.line((x-.14,y-.14),(x+.14,y+.14),w=.18,c=ROD,lay='PROVGROP'); v.line((x-.14,y+.14),(x+.14,y-.14),w=.18,c=ROD,lay='PROVGROP'); v.text(x,y,f'PG{i+1}',2.0,'S',c=ROD,dy=2.6)
    for x,y,t in ((7.45,-11.05,'GB'),(6.42,-11.30,'')): p.brunn(v,x,y) if t else None
    v.text(7.45,-11.05,'Golvbrunn',1.9,halo=True,dy=2); v.line((7.45,-11.05),(7.45,-11.55),(6.35,-11.55),(6.35,-12.9),w=.35,c=GRON,dash='streck',lay='VVS'); v.text(6.35,-12.95,'Avlopp ut *',1.9,c=GRON,dx=1.5,a='l',dy=.4); v.circ(6.35,-11.55,.08,.25,GRON,VIT,lay='VVS'); v.text(6.35,-11.55,'Stam från duschrum',1.9,c=GRON,halo=True,dx=1.6,dy=1.4,a='l') if False else None
    v.line((3.35,-5.1),(.4,-5.1),(.4,-12.7),(9.8,-12.7),(9.8,-5.1),(9.1,-5.1),(9.1,-.05),w=.25,c=BLA,dash='streck',lay='VVS')
    v.text(3.2,-9.0,'PL1',3,'S',halo=True); v.text(3.2,-9.0,'100 betong, 300 cellplast',2.1,halo=True,dy=-3.4); v.text(6.2,-2.9,'PL3',3,'S',halo=True); v.text(6.2,-2.9,'100 betong, 300 cellplast',2.1,halo=True,dy=-3.4); v.text(4.5,6.7,'PL2',3,'S',halo=True); v.text(4.5,6.7,'100 betong, 300 cellplast',2.1,halo=True,dy=-3.4)
    v.matt([.84,9.36],-13.35,av=-12.9); v.matt([-12.26,-5.54,-5.48,-.02],-.35,'y',av=.3,text=[None,'',None]); v.matt([5.55,7.66],2.2,'y',av=2.9); v.matt([2.96,6.04],8.1,av=7.7); v.matt([3.63,8.77],-1.0) if False else v.matt([3.63,8.77],-4.9)
    a.rubrik(160,279,'Takplan','1:100. Sett uppifrån.'); 
    u0,u1,v0,v1=-.9,10.1,-13.0,8.4; t=fas(a,170-9,44-7,100,'T',u0,u1,v0,v1,namn='Takplan',ton=lambda m:FARG.get(m,(.86,.66,.57) if 'tile' in m or 'tegel' in m or m in('tiles','roof') else (.93,.93,.91)),w=.09,c='#6b5a52',kontur=True)
    for q,r,s in (((5.1,-10.2),(5.1,-11.8),'32°'),((5.1,-7.6),(5.1,-6.0),'32°'),((6.2,-3.1),(6.2,-4.6),'15°'),((6.2,-2.4),(6.2,-.9),'15°'),((1.8,3.4),(1.8,5.0),'40°'),((1.8,2.1),(1.8,.5),'40°'),((4.9,6.9),(5.9,6.9),'35°'),((4.1,6.9),(3.1,6.9),'35°')): p.riktpil(t,q,r); t.text((q[0]+r[0])/2,(q[1]+r[1])/2,s,2.2,'S',halo=True,dx=0 if q[1]==r[1] else 4.2,dy=2.0 if q[1]==r[1] else -.7)
    for q in (((.5,-5.49),(9.7,-5.49)),((.5,-12.31),(9.7,-12.31))): t.line(*q,w=.5,c=BLA,dash='punkt',lay='TAKSAKERHET')
    t.line((3.4,5.95),(5.6,5.95),w=.01,c=BLA) if False else None
    for y0,y1,xx in ((-12.15,-9.0,((1.0,5.05),(5.15,9.2))),(-8.8,-5.65,((3.0,5.95),(6.75,9.2)))):
        for xa,xb in xx: t.line((xa,y0),(xb,y1),w=.3,c=GRON,dash='kort',lay='VINDKRYSS'); t.line((xa,y1),(xb,y0),w=.3,c=GRON,dash='kort',lay='VINDKRYSS')
    for xa,xb in ((3.745,4.655),(7.745,8.655)):
        for y0,y1 in ((-5.28,-2.82),(-2.68,-.22)): t.line((xa,y0),(xb,y1),w=.25,c=GRON,dash='kort',lay='DRAGSTAG'); t.line((xa,y1),(xb,y0),w=.25,c=GRON,dash='kort',lay='DRAGSTAG')
    for x,y in ((.62,-5.02),(9.58,-12.78),(3.82,-.08),(3.82,-5.42)): t.circ(x,y,.11,.35,BLA,VIT,lay='VVS')
    for x in (4.7,6.7): t.rect(x+.05,x+.95,-1.62,-.72,w=.35,c=BLA,lay='TAK'); t.text(x+.5,-1.2,'TL1',2.0,'S',c=BLA,halo=True,dy=-.7)
    for t_,_,(x0,x1),(y0,y1),_,_ in h.TAKF: t.tag((x0+x1)/2,(y0+y1)/2,t_,dx=9)
    x=290; y=noter(a,x,279,115,['**Grund:** plattorna gjuts var för sig med fog mellan. Hårdare cellplast (**S200**) under kanterna, S100 i övrigt. Kantbalk, armering och tjälskydd bestäms av konstruktören.','**Provgropar PG1–PG4**: gräv i alla fyra hörnen innan priset låses. Berg som sticker upp sprängs eller bilas till minst 200 under makadamen. Lika bädd av packad makadam under hela plattan, så att den inte sätter sig olika.','**Radon:** alla rörgenomföringar tätas och en slang läggs i makadamen för senare fläkt.','Golvvärme gjuts in i alla tre plattorna. Slingor och fördelare ritas av rörfirman.','Streckad blå linje är dränering: slang i makadam med fall, inspektionsbrunn i två hörn.','Inget byggs in under mark intill lilla huset utan att grävdjupet jämförts med plintarnas djup.','**Tak:** tvåkupigt lertegel på 25 bärläkt och 25 ströläkt, papp på råspont. Takfot och vindskivor smala, utan nedhängande kant.','Punktstreckad blå linje är **snörasskydd**: två rör på konsoler i hela längden på båda takfallen. De ska hålla 3,3 kN per meter: skruvas i takbjälkarna eller i kortlingar mellan dem, aldrig bara i läkten.','Gröna streckade kryss är stöd mot **vind**: stålband under råsponten och dragstag av stål under glaset.','Glastaket räknas för **snöficka** mot nya huset, se A-06. Lilla husets södra takfall lutar 40° mot glaset: konstruktören avgör om även det ska ha snörasskydd.','**TF1**: två takfönster 550 × 1 180 mellan sparrarna.','Glidskydd, takstege och nockräcke enligt gällande regler för taksäkerhet.','Små blå ringar är stuprör. Läge för utkastare eller stenkista bestäms med markfirman.','Imkanal, avluftning och ventilation samlas i högst två takhuvar på nya husets södra takfall.'],2.3)
    a.text(x,y-3,'Takytor',2.8,'S'); L=8.6+.8; s=lambda b,vin:b/math.cos(math.radians(vin)); y=a.tabell(x,y-4,[('Tak',62,'l'),('Lutning',18,'r'),('Yta m²',20,'r')],[('Nya huset','32°',nr(L*s(6.8+.9,32))),('Vinterträdgård, glas','15°',nr(5.08*s(5.46,15))),('Lilla huset, befintligt efter kapning','40°',nr(10.0*s(3.35,40)+4.25*s(3.35,40)+5.75*s(2.77,40))),('Förhall, till lilla husets takfot','35°',nr(2*s(1.84,35)*2.62))],2.3,4.7,fet0=False); skalstock(a,290,40,100,[0,1,2,3,4,5]); norr(a,27,258,7,NV); return a
ALLA=[a_ovr,a_sit,a_riv,a_gt]
if __name__=='__main__':
    import subprocess,sys; L=[f() for f in ALLA]; spara(L,'ut/ovr.pdf'); [print(k) for a in L for k in krockar(a)]; subprocess.run('rm -f ut/ov-*; pdftoppm -r 130 -png ut/ovr.pdf ut/ov',shell=True)
