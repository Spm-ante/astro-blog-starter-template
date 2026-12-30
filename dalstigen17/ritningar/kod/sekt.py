from se import *; import plan as p; from ark_plan import noter, std_fork, snittpil, NV
NYF,GAF=p.NYF,p.GAF; BET='#b9bdb9'; CEL='#eef0ee'; MAK='#ffffff'
def klass(l,m,g,ax):
    b=g.bounds
    if m=='concrete': return None if l!='S_old' else ('bef' if ax=='x' and b[2]<5.5 else None)
    if m in ('terracotta','oak') or (m in ('floor','mosaic') and b[3]<=.01) or (m=='floor' and l=='S_old'): return 'golv'
    if m in ('granite',): return 'sten'
    if l in ('G_new','U_new','R_new'): return 'ny' if m in ('ochre','lime','soffit','ceil','floor','mosaic','lime') else 'fin'
    if l in ('S_old','R_old'):
        if m in ('poche','extold','soffit','ceil','lime','brick'):
            f=(b[2]>7.2 if ax=='x' else False) or (ax=='x' and b[0]>=5.49 and m!='soffit')
            return None if (f and m=='poche') else 'ny' if f else 'bef'
        return 'fin'
    return 'fin'
def sekt(a,x,y,sk,ax,c,u0,u1,v0,v1,far=9,mat=None,namn='',v=None,fin=.18,w=.5,beyond=True,klipp_=None):
    rikt='W' if ax=='x' else 'S'; inne=lambda l,m:(mat is None or mat(l,m)) and m not in ('concrete','granite')
    s=fas(a,x,y,sk,rikt,u0,u1,v0,v1,mat=inne,djup=(c+.0005,c+far),namn=namn,kontur=False,w=.11,c='#5b635f',lay='VY_BAKOM',ton=lambda m:(.93,.93,.91) if m=='ochre' else farg(m)) if beyond else Vy(a,x,y,sk,u0,v0,namn)
    K={}; ram=B(u0,v0,u1,v1); fl=(lambda q:Pg([(-r[0],r[1]) for r in q.exterior.coords],[[(-r[0],r[1]) for r in i.coords] for i in q.interiors])) if ax=='x' else (lambda q:q)
    for l,m,g in geo.snitt(ax,c):
        if mat and not mat(l,m): continue
        k=klass(l,m,g,ax)
        if k is None: continue
        for q in (g.geoms if hasattr(g,'geoms') else [g]):
            if q.geom_type!='Polygon': continue
            q=fl(q).buffer(0).intersection(ram)
            if not q.is_empty: K.setdefault(k,[]).append((m,q))
    if mat is None or mat('R_new','soffit'):      # insulated roof build-up under the rafters follows the sloped ceiling
        for t0,t1 in ((h.NYA+.03,h.RY),(h.RY,h.NYB-.03)):
            if ax=='x' and h.IX0<c<h.IX1: K.setdefault('ny',[]).append(('tak',Pg([(-t0,h.ru(t0)),(-t1,h.ru(t1)),(-t1,h.ru(t1)+.4),(-t0,h.ru(t0)+.4)]).intersection(ram)))
        if ax=='y' and h.IYA<c<h.IYB: K.setdefault('ny',[]).append(('tak',B(h.IX0,h.ru(c),h.IX1,h.ru(c)+.4).intersection(ram)))
    ny=U([q.buffer(.004,join_style=2) for m,q in K.get('ny',[])]).buffer(-.004,join_style=2) if 'ny' in K else None; bef=U([q.buffer(.004,join_style=2) for m,q in K.get('bef',[])]).buffer(-.004,join_style=2) if 'bef' in K else None
    for m,q in K.get('golv',[]): s.geom(q,.13,INK,VIT,lay='GOLV')
    for m,q in K.get('sten',[]): s.geom(q,.25,INK,BET,lay='GRUND')
    if bef is not None: s.geom(bef,.35 if sk<=50 else .25,INK,GAF,lay='SNITT_BEF')
    if ny is not None: s.geom(ny,w if sk<=50 else .3,INK,NYF,lay='SNITT_NY')
    for m,q in K.get('fin',[]):
        if q.area>2e-5: s.geom(q,fin if sk<=50 else .11,INK,'#dfe9ec' if m.startswith('glass') else VIT,lay='SNITT_FIN')
    return s
def platta(v,u0,u1,k0=True,k1=True,top=-.04,isol=.30,sk=None,mak=True):
    """Slab on ground: 100 concrete with thickened edge, 300 insulation, 150 crushed rock."""
    b=.10; kb=.40; kd=.30; bot=top-b-isol; f=lambda *q:B(q[0],q[2],q[1],q[3])
    bet=[f(u0+.0,u1-.0,top-b,top)]; 
    if k0: bet+= [f(u0,u0+kb,top-kd,top),Pg([(u0+kb,top-b),(u0+kb+.2,top-b),(u0+kb,top-kd)])]
    if k1: bet+= [f(u1-kb,u1,top-kd,top),Pg([(u1-kb,top-b),(u1-kb-.2,top-b),(u1-kb,top-kd)])]
    bet=U(bet); cel=f(u0,u1,bot,top).difference(bet)
    if mak:
        m=f(u0-.35,u1+.35,bot-.15,bot); v.geom(m,.13,INK,MAK,lay='GRUND'); v.skraff(m,1.1 if v.sk<=50 else .8,60,.09,GRA,dash='prick',lay='GRUND')
    v.geom(cel,.13,INK,CEL,lay='GRUND',hatch=(1.6 if v.sk<=50 else 1.1,45,.07,LJUS)); v.geom(bet,.35 if v.sk<=50 else .25,INK,BET,lay='GRUND')
    return bot
def sockel(v,u,sida,top=-.05,bot=-.55):  # 100 mm insulated plinth element outside the slab edge
    a,b=(u-.10,u) if sida<0 else (u,u+.10); v.rect(a,b,bot,top,w=.18,fill=VIT,lay='GRUND')
def marklinje(v,seg,lay='MARK_NY',hatch=True):
    for s in seg:
        v.line(*s,w=.5,lay=lay)
        if hatch:
            L=LineString(s); n=int(L.length*v.k/2.6)
            for i in range(n): q=L.interpolate((i+.5)/n,normalized=True); v.line((q.x,q.y),(q.x-1.3/v.k,q.y-1.3/v.k),w=.11,lay=lay)
def bef_mark(v,ax,c,u):
    import tomt; uu=np.linspace(*u,80); xy=(np.full_like(uu,c),-uu) if ax=='x' else (uu,np.full_like(uu,c)); z=tomt.z(*xy)-tomt.FG; v.line(*zip(uu,z),w=.25,c=ROD,dash='streck',lay='MARK_BEF'); return uu,z
G=-.5; GS=-.3     # new ground: north and west of the new house, south and east of it
import mur
def snitt_fork(a,x,y):
    from ark_plan import forklaring, RUTA
    def H(f,hh): return lambda x,y:(a.rect(x,y-.4,8.5,2.9,None,fill=f),hh(x,y),a.rect(x,y-.4,8.5,2.9,.18))
    def sk(x,y): [a.line((x+q,y-.4),(x+q+2.5,y+2.1),w=.07,c=GRA) for q in (0,1.5,3,4.5,6)]
    def pr(x,y): [a.circ(x+.8+1.15*i,y+.35+(1.2 if i%2 else 0),.12,None,fill=GRA) for i in range(7)]
    return forklaring(a,x,y,[('Ny konstruktion',RUTA(p.NYF)(a)),('Befintlig, behålls',RUTA(p.GAF)(a)),('Betong',RUTA(BET,w=.25)(a)),('Cellplast',H(CEL,sk)),('Tvättad makadam',H(VIT,pr)),('Dagens mark',lambda x,y:a.line((x,y+1),(x+8.5,y+1),w=.25,c=ROD,dash='streck'))])
def under(v,u0,u1,djup=-2.0): v.rect(u0,u1,djup,G,w=None,fill=VIT)
def nockbalk(v,u):
    b,h_=h.NOCK; z=float(h.ru(h.RY))-.15; v.rect(u-b/2,u+b/2,z,z+h_,w=.35,fill='#e9d9b6',lay='SNITT_NY'); v.line((u-b/2,z),(u+b/2,z+h_),w=.09,lay='SNITT_NY'); v.line((u-b/2,z+h_),(u+b/2,z),w=.09,lay='SNITT_NY')
def a_aa():
    a=Ark('A-10','Sektion A–A, E–E och G–G','1:100','Längdsektion genom allt, tvärsektioner genom husen'); a.rubrik(15,279,'Sektion A–A','1:100, sedd mot öster. Snittet går genom hall, öppningen Ö1, vinterträdgård, SP1 och kök, och förskjuts till entrédörren i förhallen.')
    X0,Y0=82,172; v=sekt(a,X0+5.49,Y0,100,'x',6.6,-4.95,13.2,-1.2,7.9,namn='Sektion A-A'); X1=v.X(-9.9)
    v2=sekt(a,X1,Y0,100,'x',4.5,-9.9,-4.951,-1.2,7.9,namn='Sektion A-A förhall')
    v.rect(-9.9,13.2,-1.19,G,w=None,fill=VIT)
    platta(v,5.54,12.26); platta(v,.02,5.48,True,True); platta(v,-7.66,-5.55,False,True)
    for x in (.25,2.75,5.25): v.rect(-x-.17,-x+.17,-1.1,-.25,w=.18,fill=GAF,lay='GRUND')
    ML,_=mur.snitt(v,6.6); marklinje(v,[[(12.36,GS),(13.6,GS)],[(-9.9,G),(-7.8,G)]]+ML); uu,z=bef_mark(v,'x',6.6,(-9.9,15.9)); v.pil((13.78,-.35),'Två låga stödmurar,\nse A-02',(14.05,-1.15),2.2,'l')
    for u,z_,t in ((13.4,7.45,'+7,45 nock'),(13.4,5.05,'+5,05 takfot'),(13.4,2.88,'+2,88 golv'),(13.4,2.5,'+2,50 tak')): v.niva(u,z_,t)
    v.text(12.98,GS,'−0,30',2.1,'M',dy=-3.0)
    for u,z_,t in ((-10.1,4.86,'+4,86 nock'),(-10.1,2.44,'+2,44 loft'),(-10.1,0,'±0,00 golv'),(-10.1,3.68,'+3,68')): v.niva(u,z_,t,'l')
    v.matt([-7.7,-5.5,0,5.5,12.3],-1.75); v.matt([-7.7,12.3],-2.15)
    v.text(8.0,1.2,'06 Hall',2.4,'S',halo=True); v.text(10.9,1.2,'08 Tvätt',2.4,'S',halo=True); v.text(2.75,1.2,'05 Vinterträdgård',2.4,'S',halo=True); v.text(-2.2,1.55,'02 Kök',2.4,'S',halo=True); v.text(-6.55,1.55,'01 Förhall',2.4,'S',halo=True); v.text(-2.75,2.95,'21 Loft',2.4,'S',halo=True); v.text(7.4,4.1,'13 Sovrum 2',2.4,'S',halo=True); v.text(9.82,4.1,'11',2.4,'S',halo=True); v.text(11.2,4.1,'15 Dusch',2.4,'S',halo=True)
    v.pil((3.4,3.02),'Takglas 15°, snörasskydd\npå nya husets tak',(2.4,4.6),2.2,'c' and 'r') if False else v.pil((2.0,2.95),'Glastak 15°',(1.6,4.2),2.2,'r'); v.pil((5.45,5.05),'Snörasskydd, hela\ntakets längd',(4.2,6.3),2.2,'r')
    nockbalk(v,8.9); v.pil((8.96,7.02),'Nockbalk, limträ ca 165 × 495,\n8 m fri spännvidd',(10.6,8.35),2.2); v.pil((7.35,6.22),'Takfönster TF1',(5.9,7.3),2.2,'r')
    # cross section through the new house
    a.rubrik(15,136,'Sektion E–E','1:100, sedd mot norr. Genom vardagsrum, hall och trappa.'); w=sekt(a,48,43,100,'y',-7.6,-.4,10.6,-1.2,7.9,far=2.1,namn='Sektion E-E'); w.rect(-.4,10.6,-1.19,G,w=None,fill=VIT); platta(w,.84,9.36); ML,_=mur.snitt(w,-7.6,oster=True); marklinje(w,[[(-.4,G),(.74,G)],[(9.46,GS),(10.7,GS)]]+ML); bef_mark(w,'y',-7.6,(-.4,11.5))
    w.niva(10.75,6.11,'+6,11 innertak'); w.niva(10.75,2.88,'+2,88'); w.niva(-.55,0,'±0,00','l'); w.matt([.8,1.1,5.95,9.1,9.4],-1.55); w.text(3.5,1.2,'07 Vardagsrum',2.4,'S',halo=True); w.text(7.0,1.2,'06',2.4,'S',halo=True); w.text(3.0,4.1,'12 Sovrum 1',2.4,'S',halo=True); w.text(6.4,4.1,'13 Sovrum 2',2.4,'S',halo=True)
    g=sekt(a,196,43,100,'y',2.2,-.7,9.7,-1.2,5.75,far=3.2,mat=lambda l,m:l in ('S_old','R_old'),namn='Sektion G-G'); a.rubrik(182,136,'Sektion G–G','1:100, sedd mot norr. Lilla huset.'); g.rect(-.7,9.7,-1.19,G,w=None,fill=VIT); [g.rect(x-.17,x+.17,-1.1,-.25,w=.18,fill=GAF,lay='GRUND') for x in (.3,3.0,5.9,8.6)]; marklinje(g,[[(-.7,G),(.1,G)],[(.5,G),(2.8,G)],[(3.2,G),(5.7,G)],[(6.1,G),(8.4,G)],[(8.8,G),(9.7,G)]],hatch=False); g.matt([0,2.88,2.98,8.9],-1.55,text=['2880*','','5920*']); g.niva(9.85,4.86,'+4,86 *'); g.niva(9.85,2.44,'+2,44 *'); g.niva(9.85,0,'±0,00'); g.text(1.5,1.3,'03 Sovrum',2.4,'S',halo=True); g.text(6.0,1.3,'02 Kök och allrum',2.4,'S',halo=True); g.text(4.5,3.4,'21 Loft',2.4,'S',halo=True)
    x=322; y=noter(a,x,279,84,['Golven i förhallen, lilla huset, vinterträdgården och nya huset ligger alla på **±0,00**.','Lilla husets golvnivå och bjälklag är antagna. Mät innan grunden gjuts: nya huset följer lilla huset, inte tvärtom.','Nya husets takfot ligger 2,6 m över glastaket. **Snörasskydd** i hela längden. Glastaket räknas för snöficka och nedfallande snö, se A-06. Det bärs av egna stolpar vid lilla huset.','**Nockbalken** går fritt mellan gavlarna. Sparrarna fästs i dess sidor, så att bara de nedersta 15 cm syns i sovrummen.','Rännorna mellan glastak och husväggar är känsligast för läckage. Bred ränna med fall, värmekabel, bräddavlopp och plåt upp bakom panelen, se A-16.','Röd streckad linje är dagens mark enligt höjddata. Södra delen av nya huset hamnar i slänten och kräver schakt, delvis i berg. Slänten hålls av två låga murar, högst 1,0 m var.','Tak YT1, vägg YV1, bjälklag BJ1 och platta PL1 beskrivs på A-13.'],2.3)
    snitt_fork(a,x,y-3)
    skalstock(a,322,43,100,[0,1,2,3,4,5]); return a
def a_bc():
    a=Ark('A-11','Sektion B–B och C–C','1:50','Tvärsektioner genom trapporna')
    a.rubrik(15,279,'Sektion B–B','Nya huset genom trappan T1, 1:50, sedd mot öster'); v=sekt(a,16,68,50,'x',8.66,4.98,12.85,-1.0,7.65,mat=lambda l,m:l in('G_new','U_new','R_new'),namn='Sektion B-B'); v.rect(4.98,12.85,-.99,G,w=None,fill=VIT); platta(v,5.54,12.26); sockel(v,5.54,-1); sockel(v,12.26,1); marklinje(v,[[(12.36,GS),(12.85,GS)],[(4.98,G),(5.44,G)]])
    v.matt([5.5,5.8,9.65,9.75,12.0,12.3],-1.2,text=['300',None,'','2250','300']); v.matt([5.5,12.3],-1.55); v.matt([0,2.5,2.88,4.99],5.98+.0,'y',av=None,text=[None,'380',None]) if False else None
    v.matt([0,2.5,2.88,5.28],11.7,'y',text=[None,'380','2400']); v.matt([2.88,5.28],7.35,'y') if False else None
    for z,t in ((7.45,'+7,45 nock'),(6.93,'+6,93'),(5.05,'+5,05 takfot'),(2.88,'+2,88 golv'),(2.5,'+2,50 tak'),(0,'±0,00 golv'),(GS,'−0,30 mark')): v.niva(12.98,z,t)
    nockbalk(v,8.9); v.text(6.3,3.6,'Skåp över trappan',2.2,rot=0,halo=True,dy=2); v.text(8.0,1.0,'T1',3,'S',halo=True,dy=8); v.text(10.9,1.2,'08 Tvätt och wc',2.4,'S',halo=True); v.text(10.9,4.35,'15 Duschrum',2.4,'S',halo=True); v.text(9.85,3.55,'11 Passage',2.4,'S',halo=True,dx=0)
    for (q,t,s) in (((9.6,6.95),'YT1',(9.3,7.6)),((12.15,3.2),'YV1',(12.6,3.45)),((11.3,2.7),'BJ1',(11.3,2.7)),((8.9,-.2),'PL1',(8.9,-.2))): v.tag(*q,t,dx=(9 if t=='YV1' else 0),dy=(6 if t=='YT1' else 0)) if t not in ('YV1',) else v.tag(12.15,3.5,t)
    a.rubrik(208,279,'Sektion C–C','Lilla huset och förhallen genom lofttrappan T2, 1:50, sedd mot öster'); w=sekt(a,204,146,50,'x',3.34,-8.3,.62,-1.0,5.75,mat=lambda l,m:l in('S_old','R_old'),namn='Sektion C-C'); w.rect(-8.3,.62,-.99,G,w=None,fill=VIT)
    for x in (.25,2.75,5.25): w.rect(-x-.17,-x+.17,-.99,-.25,w=.25,fill=GAF,lay='GRUND')
    platta(w,-7.66,-5.55,True,False); sockel(w,-7.66,-1); marklinje(w,[[(-8.3,G),(-7.78,G)],[(-5.0,G),(-3.0,G)],[(-2.5,G),(-.5,G)]],hatch=False)
    w.matt([-7.7,-5.5,0],-1.25,stj=(1,)); w.matt([-7.5,-5.52],.35) if False else None; w.matt([0,2.3],-1.3,'y',text=['2300*']); w.matt([2.44,4.57],-2.75,'y',text=['2130*']); w.matt([0,2.3],-6.95,'y')
    for z,t in ((4.86,'+4,86 nock *'),(2.44,'+2,44 loft *'),(0,'±0,00')): w.niva(.72,z,t)
    w.text(-6.0,1.35,'01 Förhall',2.4,'S',halo=True); w.text(-1.62,2.72,'21 Loft',2.4,'S',halo=True) if False else w.text(-1.55,2.72,'21 Loft',2.4,'S',halo=True); w.text(-3.35,.35,'T2',3,'S',halo=True) ; w.tag(-7.6,1.6,'YV2',dx=0); w.tag(-6.5,-.2,'PL2')
    x=232; y=noter(a,x,120,170,['**T1**: 15 plansteg och 16 stigningar, 180 × 250. Lutning 36°. Vilplan på +0,90 mot hörnet. Fri höjd under bjälklagskanten och skåpet minst 2 000 mm: kontrolleras av trappleverantören.','Väggen vid trappan går 5,9 m från platta till tak utan stöd av bjälklaget. Den får hela **limträstolpar**: 165 × 165 under nockbalken och tre 90 × 165 på båda sidor om fönstret F03.','**T2**: 11 stigningar om 222, steg förskjutna (sambatrappa), 58°. Räcke på båda sidor och runt hålet uppe.','Vindsbjälklaget i lilla huset: dimension, skick och bärförmåga är okända. Öppna upp och låt konstruktören bedöma innan loftet inreds.','Förhallens tak ansluter mot lilla husets takfall. Underlagspapp dras minst 300 mm upp under befintligt tegel.','Förhallens platta gjuts fri från lilla husets plintar, med mjukfog mellan.','Isolering i lilla husets golv, vägg och tak är okänd och ingår inte i ritningarna.'],2.3)
    snitt_fork(a,232,y-3); skalstock(a,320,44,50,[0,1,2,3]); return a
def a_vinter():
    a=Ark('A-06','Vinterträdgård','1:50','Plan och sektioner'); import hus as h
    a.rubrik(15,279,'Plan','1:50. Snitt 1,2 m över golvet.'); v=Vy(a,56,146,50,3.63,-5.5,'Vinterträdgård plan'); p.vinter(v)
    v.rect(3.0,9.3,-5.8,-5.5,w=None,fill=NYF); v.geom(h.NY_E.intersection(B(3.0,-5.8,9.3,-5.5)),.35,INK,NYF,lay='VAGG_NY'); v.rect(6.0,7.0,-5.8,-5.5,w=.13,fill=VIT); v.rect(3.0,9.3,-5.86,-5.795,w=None,fill=VIT) 
    v.geom(h.GA_E.intersection(B(3.0,0,8.9,.17)),.35,INK,GAF,lay='VAGG_BEF'); v.rect(4.9,7.6,.02,.15,w=.13); v.rect(4.96,6.25,.035,.075,w=.25); v.rect(4.99,6.28,.085,.125,w=.25)
    v.rum(6.0,-1.35,'05','Vinterträdgård',h.area('05')); v.tag(6.5,-5.65,'Ö1'); v.tag(7.0,.085,'SP1'); v.tag(3.70,-2.75,'YD2',dx=-14)
    ys=[q for q in h.VYS]; v.matt(sorted(ys),9.05,'y',av=8.75); v.matt([-5.5,0],9.45,'y',av=None); v.matt([3.7+k for k in range(6)],.62,av=.17); v.pil((4.72,-.09),'Egna stolpar\nför glastaket\n90 × 90',(4.86,-.55),2.1,'l'); v.pil((8.7,-2.2),'Mittstolpar\nbär nock-\nbalken',(8.55,-1.05),2.1,'r')
    v.matt([3.74,8.66],-4.05); v.matt([-3.80,-1.70],3.0,'y',text=['']) if False else None
    snittpil(v,(2.75,-3.35),(9.75,-3.35),'D',(0,1)); snittpil(v,(6.25,1.10),(6.25,-6.1),'F',(1,0),3.6)
    a.rubrik(210,279,'Glastak','1:50. Sett uppifrån.'); t=Vy(a,220,146,50,3.63,-5.5,'Glastak'); t.rect(3.66,8.74,-5.48,-.02,w=.35,lay='TAK'); [t.line((x+d,-5.48),(x+d,-.02),w=.13,lay='TAK') for x in h.VXS for d in (-.039,.039)]; t.line((3.66,-2.808),(8.74,-2.808),w=.18,lay='TAK'); t.line((3.66,-2.692),(8.74,-2.692),w=.18,lay='TAK')
    for xa,xb in ((3.745,4.655),(7.745,8.655)):
        for y0,y1 in ((-5.28,-2.82),(-2.68,-.22)): t.line((xa,y0),(xb,y1),w=.25,c=GRON,dash='kort',lay='DRAGSTAG'); t.line((xa,y1),(xb,y0),w=.25,c=GRON,dash='kort',lay='DRAGSTAG')
    t.text(8.2,-4.05,'Dragstag',2.0,'S',c=GRON,halo=True); t.text(4.2,-4.05,'Dragstag',2.0,'S',c=GRON,halo=True)
    for y0,y1 in ((-.14,-.02),(-5.48,-5.36)): t.rect(3.66,8.74,y0,y1,w=.18,fill='#e4e7e5',lay='TAK')
    for x in (4.7,6.7): t.rect(x+.05,x+.95,-1.62,-.72,w=.25,c=BLA,lay='TAK'); t.text(x+.5,-1.2,'TL1',2.2,'S',c=BLA,halo=True)
    for y0,y1 in ((-1.9,-2.5) if False else (-2.3,-1.85),(-3.2,-3.65)): p.riktpil(t,(6.2,y0),(6.2,y1),t='',c=GRA) ; t.text(6.2,y1,'15°',2.2,c=GRA,halo=True,dx=5,dy=0)
    for y in (-.08,-5.42): t.text(5.2,y,'Ränna, fall mot väster',1.9,c=MORK,krock=False,dy=-.7) if False else None
    t.pil((8.2,-.08),'Ränna med värmekabel,\nfall 1:100 mot väster',(8.95,.55),2.1) if False else t.text(6.2,.18,'Ränna mot lilla huset, fall 1:100 mot väster',2.1,c=MORK); t.text(6.2,-5.78,'Ränna mot nya huset, fall 1:100 mot väster',2.1,c=MORK); [t.circ(3.82,y,.05,.25,lay='VVS') for y in (-.08,-5.42)]; t.matt([3.63,8.77],-6.15); t.matt([-5.48,-2.75,-.02],9.05,'y')
    a.rubrik(15,125,'Sektion D–D','1:50, sedd mot norr och lilla huset'); s=sekt(a,34,31,50,'y',-3.35,3.0,9.4,-.75,3.35,far=3.9,namn='Sektion D-D'); s.rect(2.99,9.41,-.76,-.5,w=None,fill=VIT); platta(s,3.72,8.68,mak=False); marklinje(s,[[(3.0,G),(3.63,G)],[(8.77,G),(9.4,G)]],hatch=False); s.matt([3.63,8.77],-.98) if False else None; s.niva(9.5,3.16,'+3,16'); s.niva(9.5,0,'±0,00'); s.niva(9.5,2.42,'+2,42')
    a.rubrik(176,125,'Sektion F–F','1:50, sedd mot öster'); s=sekt(a,186,31,50,'x',6.25,-.62,6.15,-.75,3.35,far=2.7,mat=None,namn='Sektion F-F'); s.rect(-.63,6.16,-.76,-.5,w=None,fill=VIT); platta(s,.02,5.48,mak=False); s.niva(6.25,3.16,'+3,16'); s.niva(6.25,2.42,'+2,42'); s.niva(6.25,0,'±0,00')
    x=338; y=noter(a,x,279,68,['Stomme i **limträ**, grönmålad. Alla stolpar är 90 × 90. Takbalkar ca 78 × 180 cc 1 000, nockbalk ca 115 × 360. Fri höjd under nockbalken 2,80.','**Nockbalken** vilar på en balk 90 × 225 över mittfacket i båda glasgavlarna. Balken bärs av de två mittstolparna.','**Mot lilla huset** bärs taket av en egen balk 115 × 180 på fyra stolpar. 35 mm glipa och en glidande skarv gör att husen kan röra sig var för sig.','**Vind**: korsade dragstag av stål under glaset i de två yttersta facken, fästa i takbalkarna och nya huset.','Uppvärmt rum: isolerglas U ≤ 0,8 i väggar och U ≤ 1,0 i tak. Härdat och laminerat i tak och där någon kan gå emot glaset.','**TL1**: två öppningsbara takluckor med motor och regnvakt. Solskydd invändigt i taket, annars blir det för varmt på sommaren.','**YD2**: pardörr ut mot gården, 1 010 bred öppning, tröskel högst 25. Budgeten har också en pardörr mot öster (YD3, tillval), som inte är ritad.','Glas, stomme, rännor och beräkning köps helst av **en leverantör** som tar ansvar för tätheten.','**Takglaset ska klara 4,7 kN/m²** närmast nya huset och 3,1 i snitt. Snön driver ihop där. Räknat med 2,0 kN/m² på marken och snörasskydd på taket ovanför. Skriv in lasten i offertförfrågan. Konstruktören fastställer den.'],2.2); return a
if __name__=='__main__':
    import subprocess,sys; L=[f() for f in (a_vinter,a_aa,a_bc)]; spara(L,'ut/sekt.pdf'); [print(k) for a in L for k in krockar(a)]; subprocess.run('rm -f ut/sk-*; pdftoppm -r 130 -png ut/sekt.pdf ut/sk',shell=True)
