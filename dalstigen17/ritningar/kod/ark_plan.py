from rit import *; import hus as h, plan as p; from hus import H
NV=-29.5
def mm(*v): return v
def forklaring(a,x,y,rader):
    a.text(x,y,'Förklaringar',2.8,'S'); y-=5.2
    for t,rita in rader: rita(x,y); a.text(x+12,y+.2,t,2.3); y-=4.9
    return y
RUTA=lambda f,c=INK,w=.35,dash=None:(lambda a:(lambda x,y:a.rect(x,y-.4,8.5,2.9,w,c,f,dash)))
def std_fork(a,x,y,riv=False,extra=()):
    R=[('Ny vägg',RUTA(p.NYF)(a)),('Befintlig vägg, behålls',RUTA(p.GAF)(a))]
    if riv: R.append(('Rivs',lambda x,y:(a.rect(x,y-.4,8.5,2.9,.3,ROD,None,'riv'))))
    R+= [('Ovanför snittet eller dolt',lambda x,y:a.line((x,y+1),(x+8.5,y+1),w=.18,dash='streck')),('Golvbrunn',lambda x,y:(a.circ(x+4.2,y+1,1.2,.18),a.line((x+3,y+1),(x+5.4,y+1),w=.09),a.line((x+4.2,y-.2),(x+4.2,y+2.2),w=.09))),('Fönster- och dörrnummer, se A-15',lambda x,y:(a.rect(x,y-.7,8.5,3.5,.18),a.text(x+4.25,y+.25,'F01',2.1,'S','c')))]+list(extra)
    return forklaring(a,x,y,R)
def rumstabell(a,x,y,nrs,b=128):
    from saker import RUMSFINISH
    return a.tabell(x,y,[('Nr',9,'l'),('Rum',30,'l'),('m²',11,'r'),('Golv',25,'l'),('Tak',b-75,'l')],[(n,h.RUM[n][0],nr(h.area(n)),RUMSFINISH[n][0],RUMSFINISH[n][3]) for n in nrs],2.3,5.0)
def noter(a,x,y,b,L,h_=2.35,rub='Anmärkningar'):
    a.text(x,y,rub,2.8,'S'); y-=5.2
    for i,t in enumerate(L): y=a.para(x,y,t,b,h_,punkt=f'{i+1}.')-1.0
    return y
def snittpil(v,p0,p1,namn,d,langd=6):
    """Section mark at both ends of the line p0-p1; d = viewing direction."""
    for q,o in ((p0,p1),(p1,p0)):
        q,o=np.array(q,float),np.array(o,float); u=(o-q)/np.linalg.norm(o-q); X,Y=v.X(q[0]),v.Y(q[1]); v.a.line((X,Y),(X+u[0]*langd,Y+u[1]*langd),w=.5); X0,Y0=X-u[0]*3.4,Y-u[1]*3.4; v.a.circ(X0,Y0,3,.25,fill=VIT); v.a.text(X0,Y0-1,namn,2.8,'B','c')
        e=np.array(d,float); n=np.array([-e[1],e[0]]); c=np.array([X0,Y0])+e*3.2; v.a.poly([tuple(c+e*2),tuple(c+n*1.6),tuple(c-n*1.6)],None,fill=INK)
def a_ny_entre():
    a=Ark('A-03','Nya huset, entréplan','1:50','Plan, golv ±0,00'); v=Vy(a,50,74,50,.8,-12.3,'Nya huset entréplan'); a.rubrik(15,279,'Entréplan','Nya huset, 1:50. Snitt 1,2 m över golvet.')
    v.rect(3.63,8.77,-5.5,-4.62,w=None,fill='#f3f5f3'); [v.line((x,-5.5),(x,-4.62),w=.18,lay='LINJE') for x in (3.63,8.77)]; [v.rect(xg-.045,xg+.045,-5.455,-5.365,w=.25,fill=p.NYF,lay='VAGG_NY') for xg in (3.7,8.7)]
    p.ny_entre(v); [v.rect(*q,w=.25,fill=VIT,lay='STOLPE') for q in h.TRP+h.NST]; v.text(6.2,-4.95,'05 Vinterträdgård, se A-06',2.4,c=GRA)
    v.rum(2.75,-8.05,'07','Vardagsrum',h.area('07')); v.rum(7.02,-8.35,'06','Hall',h.area('06'),'med trappa'); v.rum(7.6,-10.33,'08','Tvätt och wc',h.area('08'))
    # dimensions
    O=h.H; v.matt([.8]+[u for o in (O.OPS[0],O.OPS[1]) for u in o[:2]]+[9.4],-12.3-.62,av=-12.3); v.matt([.8,9.4],-12.3-1.0,av=None)
    v.matt([.8,6.0,7.0,9.4],-4.30,av=-5.5); 
    v.matt(sorted([-12.3,-5.5]+[u for o in O.OPW[:2] for u in o[:2]]),.8-.62,'y',av=.8); v.matt([-12.3,-5.5],.8-1.0,'y')
    v.matt(sorted([-12.3,-5.5]+[u for o in (O.OPE[0],O.OPE[2]) for u in o[:2]]),9.4+.62,'y',av=9.4); v.matt([-12.3,-5.5],9.4+1.0,'y')
    v.matt([1.1,5.95],-8.62); v.matt([5.95,8.2,9.1],-9.05); v.matt([-12,-6.4,-5.8],1.32,'y'); v.matt([6.05,7.1,8.0,9.1],-10.02,text=None); v.matt([-12,-9.75],6.95,'y'); v.matt([-9.65,-6.7],6.2,'y'); v.matt([1.1,2.9,4.0,5.8],-5.98,text=["3 × 600 = 1800",None,"3 × 600 = 1800"]); v.matt([7.2,8.2,9.1],-5.93)
    for (t,_,w,ax,o),d in zip(h.FON[:6],((0,-4.0),(-5.5,0),(-5.5,0),(5.5,0),(5.5,0),(0,-4.0))):
        m=(o[0]+o[1])/2; q=(m,-12.3) if w=='S' else (.8,m) if w=='V' else (9.4,m); v.tag(*q,t,dx=d[0],dy=d[1])
    v.tag(7.5,-9.65,'D01',dy=-9.5,dx=0) if False else v.tag(7.35,-9.2,'D01'); v.tag(6.5,-5.65,'Ö1',dy=0)
    v.pil((3.95,-6.15),'Skåpvägg 600 djup,\nsex höga skåp och skrivplats','' and (0,0) or (2.05,-7.25),2.2) if False else v.text(1.95,-6.62,'Skåpvägg, 600 djup',2.2,c=MORK,halo=True)
    v.text(8.66,-8.55,'Skåp under',2.0,c=MORK,rot=90,halo=True,krock=True); v.text(4.62,-10.9,'Synlig balk i taket',2.0,c=GRA,rot=90,halo=True); v.text(7.05,-6.5,'16 steg',2.1,'S',a='r',halo=True)
    snittpil(v,(8.62,-13.95),(8.62,-4.35),'B',(-1,0)) if False else None
    norr(a,30,262,7,NV); skalstock(a,50,38,50,[0,1,2,3,4,5])
    x=272; y=noter(a,x,279,134,['Yttermått gäller till panelens underbräda. Lockbrädan ligger 22 mm utanför. Innermått gäller till färdig yta.','Ytterväggar typ **YV1**, 300 mm. Innerväggar typ **IV1**, 100 mm. Se A-13.','Mått på fönster och dörrar är **modulmått**, alltså hålet i väggen. Karmen är ca 20 mm mindre. Alla är standardmått, se A-15.','Golv ±0,00 i hela entréplanet, i nivå med vinterträdgården och lilla huset. Inga trösklar högre än 5 mm mellan rummen.','**Ö1** är en öppning utan dörr mot vinterträdgården, klädd med furu. Vinterträdgården räknas därför som uppvärmd.','Tak: gips, 2 500 över golv. Balkarna i taket visar läge. Dimension och upplag bestäms av konstruktören.','Vita rutor i ytterväggarna är **limträstolpar** från platta till tak: under nockbalken och i väggen vid trappan. Se A-13.','Rum 08: tätskikt på golv och 1 000 mm upp på vägg, golvbrunn, fall minst 1:150 mot brunnen. Tvättmaskin och torktumlare under ekskiva.','Trappa T1, se A-14. Fri höjd över trappan minst 2 000 mm.'])
    y=rumstabell(a,x,y-3,['06','07','08']); std_fork(a,x,y-7); return a
def a_ny_over():
    a=Ark('A-04','Nya huset, övervåning','1:50','Plan, golv +2,88'); v=Vy(a,50,74,50,.8,-12.3,'Nya huset övervåning'); a.rubrik(15,279,'Övervåning','Nya huset, 1:50. Snitt 1,2 m över golvet (+4,08).')
    p.ny_over(v); [v.rect(*q,w=.25,fill=VIT,lay='STOLPE') for q in h.TRP+h.NST]; O=h.H
    v.rum(3.45,-6.62,'12','Sovrum 1',h.area('12')); v.rum(5.70,-7.22,'13','Sovrum 2',h.area('13')) ; v.rum(2.2,-10.75,'14','Sovrum 3',h.area('14')); v.rum(7.75,-11.35,'15','Duschrum',h.area('15')); v.text(6.55,-9.72,'Passage',3.0,'B',halo=True,dx=0); v.text(6.55,-9.72,f'11   {nr(h.area("11"))} m²',2.4,halo=True,dy=-3.8)
    v.matt([.8,2.5,3.7,9.4],-12.92,av=-12.3); v.matt([.8,9.4],-13.3); v.matt(sorted([.8,9.4]+[u for o in O.OPN[1:] for u in o[:2]]),-4.88,av=-5.5); v.matt([.8,9.4],-4.50)
    v.matt(sorted([-12.3,-5.5]+[u for o in O.OPW[2:] for u in o[:2]]),.18,'y',av=.8); v.matt([-12.3,-5.5],-.2,'y'); v.matt(sorted([-12.3,-5.5]+[u for o in (O.OPE[1],O.OPE[2]) for u in o[:2]]),10.02,'y',av=9.4); v.matt([-12.3,-5.5],10.4,'y')
    v.matt([1.1,4.85],-7.98+.75-.10) if False else None
    v.matt([1.1,4.85],-6.08); v.matt([4.95,7.66],-5.62-.40) if False else None
    v.matt([4.95,8.1],-8.22) if False else None
    v.matt([1.1,3.8,5.85],-11.0) if False else None
    v.matt([1.1,3.75],-9.98); v.matt([3.85,5.95],-10.62); v.matt([5.95,9.1],-10.86+.0) if False else None
    v.matt([-9.2,-5.8],1.26,'y'); v.matt([-12,-9.3],1.42,'y'); v.matt([-9.2,-5.8],5.28,'y'); v.matt([-12,-10.45],7.25,'y'); v.matt([-10.35,-9.3],8.02,'y'); v.matt([4.95,7.65],-6.62); v.matt([6.05,6.95,9.1],-10.60)
    for (t,_,w,ax,o) in h.FON[6:12]+[h.FON[3]]:
        m=(o[0]+o[1])/2; q,d={'S':((m,-12.3),(0,-4)),'N':((m,-5.5),(0,4)),'V':((.8,m),(-5.5,0)),'Ö':((9.4,m),(5.5,0))}[w]; v.tag(*q,t,dx=d[0],dy=d[1])
    for q,t in (((4.22,-8.75),'D02'),((5.62,-8.78),'D03'),((3.42,-9.62),'D04'),((7.0,-10.14),'D05')): v.tag(*q,t)
    v.text(7.02,-8.18,'Lofthylla över',2.0,c=GRA,halo=True); v.text(8.42,-6.0,'Skåp',2.0,c=GRA,halo=True,dx=0); v.text(4.55,-7.1,'Garderob',2.0,c=MORK,rot=90,halo=True); v.text(2.03,-9.59,'Garderob',2.0,c=MORK,halo=True); v.text(8.9,-7.95,'T1',2.4,'S',halo=True,dx=-9); v.text(1.5,-8.9,'Nock',2.0,c=GRA,dx=0,dy=.6,halo=False) if False else None
    for t,_,(x0,x1),(y0,y1),_,_ in h.TAKF: v.rect(x0,x1,y0,y1,w=.25,c=BLA,dash='streck',lay='FONSTER'); v.tag((x0+x1)/2,(y0+y1)/2,t,c=BLA)
    norr(a,30,262,7,NV); skalstock(a,50,38,50,[0,1,2,3,4,5])
    x=272; y=noter(a,x,279,134,['Sovrummen är öppna till nock: +6,93 under nock och +4,99 vid yttervägg, alltså 2,1 m vid fasaden och 4,0 m mitt i. Passage: tak 2 320 över golv. Duschrum: 2 400.','Varje sovrum har ett fönster för **utrymning** (F06 eller F07): öppningsbart utan fast mittpost, minst 500 fri bredd, 600 fri höjd och tillsammans minst 1 500.','Fönstren har underkant 750 över golv och mer än 2 m ner till mark. De ska ha **spärr** så att barn inte kan falla ut.','Mellanväggar **IV1** går upp till taket. Väggen mellan rum 13 och 15 isoleras mot ljud, se A-13.','Duschrum **15**: tätskikt på golv och alla väggar enligt branschreglerna, fall 1:150 till 1:50 i duschen och inget bakfall i övrigt.','Hela planet ligger på bjälklag **BJ1**, bjälkar 45 × 245 cc 400. Trapphålet växlas av enligt konstruktören.','**Nockbalk** i limträ, ca 165 × 495, går fritt 8 m från gavel till gavel och bärs av stolpar i gavlarna. Ingen stolpe i rummen. Bara de nedersta 15 cm syns i rum 12, 13 och 14.','**TF1**: takfönster 550 × 1 180 i norra takfallet, mitt över F08 och F07. Sitter mellan sparrarna. Fjärrstyrt, med mörkläggningsgardin.','Lofthyllan i rum 13 ligger på +5,20 (underkant) till +5,34. Räcke 600, stege.','Skåpet över trappan öppnas från rum 13 med två luckor. Botten ligger på +3,00. Fri höjd över vilplanet blir 2 100.'])
    y=rumstabell(a,x,y-3,['11','12','13','14','15']); std_fork(a,x,y-7); return a
def a_gamla():
    a=Ark('A-05','Lilla huset och förhallen','1:50','Entréplan ±0,00 och loft +2,44'); v=Vy(a,48,74,50,0,0,'Lilla huset entréplan'); a.rubrik(15,279,'Entréplan','Lilla huset med ny förhall, 1:50')
    p.gamla(v); p.forhall(v)
    v.rect(3.63,8.77,-.62,0,w=None,fill='#f3f5f3'); [v.line((x,-.62),(x,0),w=.18) for x in (3.63,8.77)]; v.text(4.25,-.40,'05 Vinterträdgård',2.2,c=GRA)
    v.rum(4.62,6.62,'01','Förhall',h.area('01')); v.rum(7.95,4.35,'02','Kök',h.area('02'),None) if False else v.rum(4.62,4.42,'02','Kök och allrum',h.area('02')); v.rum(2.10,2.42,'03','Sovrum',h.area('03')) if False else v.rum(2.10,1.55,'03','Sovrum',h.area('03')); v.rum(1.7,4.05,'04','Bad',h.area('04'))
    O=h.H; v.matt([0,1.26,2.14,4.9,7.6,8.9],-1.0,av=0,stj=(0,1,4)); v.matt([0,8.9],-1.38,stj=True); v.matt([0,2.04,2.76],6.05,av=5.5,stj=(0,1)); v.matt([0,2.9],6.42,av=None,stj=True); v.matt([6.1,6.26,7.46,8.9],6.05,av=5.5,stj=(2,))
    v.matt([2.9,4.0,5.0,6.1],9.75,av=7.7); v.matt([2.9,6.1],10.12)
    v.matt([0,5.5],-.62,'y',av=0,stj=True); v.matt([0,1.61,2.61,2.72,3.78,5.5],9.52,'y',av=8.9,stj=True); v.matt([5.5,5.95,7.05,7.7],9.52,'y',av=6.1); v.matt([0,5.5,7.7],9.9,'y',stj=(0,)); v.matt([5.5,7.7,8.63,9.44],2.45,'y')
    v.matt([5.38,7.53,8.73],4.42) if False else v.matt([5.40,5.97,6.57,7.53,8.13,8.73],4.45); v.matt([5.27,7.53],2.38) if False else v.matt([3.654,5.27,7.53,8.325],3.78,text=['1615*',None,'795*']); v.matt([.17,2.25,3.59,4.68,5.33],7.72,'y',text=['','1340',None,'']) if False else v.matt([3.59,4.68],7.72,'y',stj=True); v.matt([2.25,3.59],5.43,'y') if False else None
    v.matt([.17,2.88],.10) if False else v.matt([.17,2.88],2.58,stj=True); v.matt([2.98,8.73],.27,stj=True) if False else None; v.matt([.17,3.34],2.68,'y',stj=True); v.matt([3.44,5.33],2.05,'y',stj=True); v.matt([3.10,3.70,5.52,5.90],7.30-.02) if False else v.matt([3.10,3.70,5.52,5.90],5.98); v.matt([5.52,7.50],3.86,'y')
    for (t,_,w,ax,o),d in zip(h.BEF,((0,-3.6),(0,3.6),(0,3.6),(5.2,0),(5.2,0))): m=(o[0]+o[1])/2; v.tag(*((m,0) if w=='S' else (m,5.5) if w=='N' else (8.9,m)),t,dx=d[0],dy=d[1])
    v.tag(6.1,6.5,'F11',dx=5.2); v.tag(4.75,8.15,'YD1',dx=1.5); v.tag(6.95,.085,'SP1',dy=0); v.tag(2.35,3.12,'BD1',dx=0,dy=-3) if False else None
    v.text(7.83,5.0,'Kyl',2.2,'S',halo=True,dy=-.6); v.text(8.43,5.0,'Frys',2.2,'S',halo=True,dy=-.6); v.text(6.27,5.0,'DM',2.0,halo=True); v.text(6.9,2.9,'Köksö, häll och ugn',2.2,halo=True,dy=-3.2) if False else v.text(6.4,2.76,'Köksö med häll och ugn',2.1,halo=True); v.text(8.54,2.3,'Skänk',2.0,rot=90,halo=True); v.text(3.40,6.5,'Garderober',2.0,rot=90,halo=True); v.text(5.71,6.5,'Sittbänk',2.0,rot=90,halo=True); v.text(3.04,2.72,'T2, 11 steg',2.2,'S',a='l',halo=True); v.text(1.0,3.04,'Garderob',2.0,halo=True)
    skalstock(a,48,36,50,[0,1,2,3,4,5]); norr(a,30,262,7,NV)
    # loft
    v2=Vy(a,266,186,100*.5*1.3333333 if False else 75,0,0,'Loft') if False else Vy(a,262,196,100,0,0,'Loft'); a.rubrik(262,279,'Loft','1:100, golv +2,44'); p.loft(v2,False); v2.text(1.6,4.15,'21 Loft',2.6,'B',halo=True); v2.text(1.6,4.15,f'golvyta {nr(h.area("21"))} m²',2.1,halo=True,dy=-3); v2.text(6.9,1.78,'1,0 m fri höjd',1.9,c=GRA,halo=True,dy=-1.2) if False else None
    v2.matt([0,2.98,3.68,8.9],-.55,av=0); v2.matt([0,2.33,3.17,5.5],-.55,'y',av=0); v2.tag(0,2.75,'F12',dx=-12.2,dy=0); v2.tag(8.9,2.75,'F12',dx=4.4); v2.matt([0,3.02,4.34,5.5],10.0,'y',av=8.9)
    v2.text(7.1,2.75,'Under nock 2,1 m',1.9,c=GRA,halo=True,dy=-.7); v2.text(7.1,1.31,'1,0 m',1.9,c=GRA,halo=True,dy=.45)
    x=262; y=noter(a,x,180,144,['Lilla husets mått kommer från mäklarens planritning. Allt med * **mäts på plats** innan något beställs. Väggarnas tjocklek (här 170) är antagen.','Förhallen byggs där verandan står, med ny platta. Väggar typ **YV2**, 200 mm. Golvet läggs i nivå med lilla husets golv.','Den gamla ytterdörren BD1 blir innerdörr. Dagens öppning behålls.','**SP1** kräver ny balk över öppningen, 2 700 bred. Konstruktören bestämmer balk och stolpar. Taket stämpas under arbetet. Glastaket bärs av egna stolpar och belastar inte väggen.','Hål för lofttrappan 700 × 1 320 växlas av i bjälklaget. Bjälkarnas läge är okänt.','Trappa **T2** är brant, 58 grader. Den ersätter dagens stege och är inte den enda utrymningsvägen: loftet har även F12 i gavlarna. Stäm av med bygglovet.','Köksfönstret **BF3** byts mot ett bredare, 1 200 × 1 000, mitt för diskhon. Ny balk över öppningen enligt konstruktören.','Kök: höga skåp 600 djupa. Häll med inbyggd fläkt i ön. Fuktsensor med avstängning under diskbänken.','Bad: allt rivs till stommen och byggs upp med nytt tätskikt.'])
    std_fork(a,x,y-3); return a
def a_vinter():
    import sekt; return sekt.a_vinter()
ALLA=[a_ny_entre,a_ny_over,a_gamla]
if __name__=='__main__':
    import sys,subprocess; L=[f() for f in ALLA]; spara(L,'ut/plan.pdf'); [print(k) for a in L for k in krockar(a)]; subprocess.run('rm -f ut/pl-*; pdftoppm -r 130 -png ut/plan.pdf ut/pl',shell=True)
