from se import *; import plan as p; from ark_plan import noter; from sekt import sekt, marklinje, G, BET, CEL
TRA='#ead9bd'; ISO='#f7f3e6'; SKI='#dcdfdc'; STEG='#d9a08a'; LUF='#ffffff'; SPA='#efe3cf'
def lager(a,x,y,b,L,sk=10,cc=.6,bryt=True):
    """Layers stacked downwards from y (paper mm). L = [(thickness mm, kind, text)]. Returns bottom y. Numbers to the left refer to the list below."""
    k=1000/sk/1000; yy=y; n=0; B_=b
    for t,s,txt in L:
        h_=t*k; y1=yy-h_
        if s in ('folie','duk'): a.line((x,yy),(x+B_,yy),w=.5,c=BLA if s=='folie' else INK,dash=None if s=='folie' else 'streck')
        elif s=='tra': a.rect(x,y1,B_,h_,.25,INK,TRA); [a.line((x+q,y1),(x+min(q+h_*1.5,B_),y1+min(h_,(B_-q)/1.5)),w=.07,c='#a98d62') for q in np.arange(1.5,B_-.5,4.2)]
        elif s=='bradv': a.rect(x,y1,B_,h_,.25,INK,TRA); [a.line((x+q,y1),(x+q,yy),w=.13) for q in np.arange(9.5,B_,12)]
        elif s=='luftb': a.rect(x,y1,B_,h_,.13,INK,LUF); topp=yy     # air above the wool, joists drawn with the next layer
        elif s in ('regel','regelh','regelb'):     # studs across, insulation between
            a.rect(x,y1,B_,h_,.25,INK,ISO); w45=45*k; cb=.4 if s=='regelb' else cc; pos=[q for q in np.arange(10,B_,cb*1000*k)] ; 
            u=[0]+sorted(sum([[q,q+w45] for q in pos],[]))+[B_]
            for q0,q1 in zip(u[::2],u[1::2]):
                m=max(2,int(round((q1-q0)/max(3.2,h_*.42)))); pts=[(x+q0+(q1-q0)*i/m,(y1+.15 if i%2 else yy-.15)) for i in range(m+1)]; a.line(*pts,w=.09,c='#b39c5f')
            for q in pos: yo=topp if s=='regelb' else yy; a.rect(x+q,y1,w45,yo-y1,.35,INK,TRA); a.line((x+q,y1),(x+q+w45,yo),w=.09); a.line((x+q+w45,y1),(x+q,yo),w=.09)
        elif s in ('lakt','laktv'):
            a.rect(x,y1,B_,h_,.13,INK,LUF)
            if s=='laktv':
                for q in np.arange(10,B_-6,cc*1000*k): a.rect(x+q-1,y1,7,h_,.25,INK,TRA); a.line((x+q-1,y1),(x+q+6,yy),w=.09)
            else: a.rect(x,y1,B_,h_,.18,INK,SPA)
        elif s=='skiva': a.rect(x,y1,B_,h_,.25,INK,SKI)
        elif s=='betong': a.rect(x,y1,B_,h_,.35,INK,BET); [a.circ(x+q,y1+h_*(.25+.5*((i*7)%5)/4),.22+.12*(i%3),.07,GRA) for i,q in enumerate(np.arange(2,B_,3.1))]; [a.circ(x+q,y1+h_*.62,.95,.25,ROD,VIT) for q in np.arange(9,B_,15)]
        elif s=='cell': a.rect(x,y1,B_,h_,.25,INK,CEL); [a.line((x,y1+h_*i/3),(x+B_,y1+h_*i/3),w=.13,c=GRA) for i in (1,2)]; [a.line((x+q,y1),(x+min(q+h_,B_),y1+min(h_,B_-q)),w=.07,c=LJUS) for q in np.arange(0,B_,2.6)]
        elif s=='makadam': a.rect(x,y1,B_,h_,.13,INK,VIT); [a.circ(x+1.4+q,y1+1.6+3.6*j+(q*7%3)*.35,.75+.2*((q*3+j)%2),.09,GRA) for j in range(int(h_/3.7)) for q in np.arange(0,B_-2,2.6)]
        elif s=='tegel':
            a.rect(x,y1,B_,h_,None,fill=LUF)
            for q in np.arange(0,B_-1,33.5): a.poly([(x+q,y1+.6),(x+min(q+36,B_),y1+h_*.45),(x+min(q+36,B_),y1+h_*.45+1.6),(x+q,y1+2.6)],.25,INK,STEG)
        elif s=='luft': a.rect(x,y1,B_,h_,.13,INK,LUF)
        if txt and not txt.startswith('·'): n+=1; ym=(yy+y1)/2 if s not in ('folie','duk') else yy; nummer.append((ym,n))
        yy=y1
    a.line((x,y+2),(x,yy-2),w=.13,dash='punkt'); a.line((x+B_,y+2),(x+B_,yy-2),w=.13,dash='punkt')
    # numbers: spread so they never overlap
    q=sorted(nummer,key=lambda r:-r[0]); ys=[r[0] for r in q]
    for i in range(1,len(ys)): ys[i]=min(ys[i],ys[i-1]-2.7)
    sk_=(sum(ys)-sum(r[0] for r in q))/len(q); ys=[v-sk_ for v in ys]
    for (ym,m),yt in zip(q,ys): a.line((x-.4,ym),(x-3.2,yt),(x-4.4,yt),w=.11,c=GRA); a.text(x-5,yt-.75,str(m),2.1,'S','r')
    nummer.clear(); return yy
nummer=[]
DELAR=[('YV1','Yttervägg, nya huset','ca 300 mm, U ca 0,19',[(22,'laktv','Locklist 22 × 45, utanför måttet'),(22,'bradv','Bottenbräda 22 × 145, gran'),(28,'lakt','Ventilerad spikläkt 28 × 70, cc 600'),(9,'skiva','Vindskyddsskiva 9'),(170,'regel','Regel 45 × 170 cc 600, mineralull klass 35'),(0,'folie','Ångspärr, tejpade skarvar'),(45,'regel','Installationsskikt: regel 45 × 45, mineralull'),(11,'skiva','OSB 11'),(13,'skiva','Gips 13, kalkfärg. Bröstpanel utanpå')]),
('YT1','Yttertak, nya huset','ca 450 mm, U ca 0,16',[(45,'tegel','Tvåkupigt lertegel'),(25,'laktv','Bärläkt 25 × 38 på ströläkt 25 × 38'),(25,'lakt',''),(0,'duk','Underlagspapp'),(20,'tra','Råspont 20, stålband i kryss under'),(25,'luft','Luftspalt minst 25, luftad i takfot och nock'),(195,'regel','Sparre 45 × 220 cc 600, mineralull 195'),(0,'folie','Ångspärr, tejpade skarvar'),(70,'regel','Korsregel 45 × 70, mineralull'),(28,'lakt','Glespanel 28 × 70'),(15,'tra','Slätspont 15. I våtrum målad panel')]),
('BJ1','Mellanbjälklag','380 mm',[(22,'tra','Furugolv 22'),(22,'skiva','Golvspånskiva 22, limmad och skruvad'),(100,'luftb','Bjälke 45 × 245 cc 400, enligt konstruktören'),(145,'regelb','Mineralull 145 mot ljud'),(48,'luft','Installationsutrymme, underreglat'),(28,'lakt','Glespanel 28'),(15,'tra','Slätspont 15. I tvätten målad panel')]),
('PL1','Platta på mark, även PL2 och PL3','ca 590 mm, U ca 0,10',[(20,'skiva','Golv 20: klinker, terrakotta eller furu'),(20,'skiva','Avjämning eller fix 20'),(100,'betong','Betong 100, armering och golvvärme'),(300,'cell','Cellplast 3 × 100. Hårdare S200 vid kanterna'),(150,'makadam','Tvättad makadam 150, radonslang'),(0,'duk','Geotextil på schaktbotten')]),
('YV2','Yttervägg, förhall','200 mm, U ca 0,30',[(22,'laktv','Locklist, lika lilla husets panel'),(22,'bradv','Bottenbräda 22'),(25,'lakt','Ventilerad spikläkt 25'),(9,'skiva','Vindskyddsskiva 9'),(120,'regel','Regel 45 × 120 cc 600, mineralull'),(0,'folie','Ångspärr'),(11,'skiva','OSB 11'),(13,'skiva','Gips 13')]),
('IV1','Innervägg','100 mm',[(15,'skiva','Hård gips 15'),(70,'regel','Regel 45 × 70 cc 600, mineralull'),(15,'skiva','Hård gips 15')]),
('IV2','Innervägg mot våtrum (08 och 15)','100 mm + kakel',[(15,'skiva','Hård gips 15'),(70,'regel','Regel 45 × 70 cc 450, mineralull'),(15,'skiva','Våtrumsskiva'),(0,'folie','Tätskikt enligt branschreglerna'),(12,'skiva','Fix och kakel 12, utanför måttet')])]
def a_del():
    a=Ark('A-13','Byggdelar','1:10','Uppbyggnad av golv, väggar och tak'); a.rubrik(15,279,'Byggdelar','1:10. Skikten räknas utifrån och in, eller uppifrån och ner.')
    pos=[(22,262),(120,262),(218,262),(316,262),(22,138),(120,138),(120,84)]; pos=[(24,258),(122,258),(220,258),(318,258),(24,124),(122,124),(220,124)]
    for (t,n,s,L),(x,y) in zip(DELAR,pos):
        a.tag=None; a.rect(x-6,y+4.4,10.5,5,.25,INK,VIT); a.text(x-.75,y+5.8,t,3,'B','c'); a.text(x+7,y+7.2,n,2.6,'S'); a.text(x+7,y+3.7,s,2.2,c=GRA); yb=lager(a,x,y,76,L); yb-=6; i=0
        for th,_,txt in L:
            if not txt: continue
            i+=1; a.text(x-5,yb,str(i),2.1,'S'); a.text(x-1.2,yb,txt,2.2); a.text(x+76,yb,f'{th}' if th else '',2.1,'M','r',c=GRA); yb-=3.75
    x=318; y=noter(a,x-5,124,82,['Tjocklekar är valda så att husets mått stämmer med planerna. **Stomme, bjälkar och sparrar räknas av konstruktören**, som kan ändra dimensionerna.','**BJ1**: 245 höga bjälkar cc 400 ger ett golv som inte sviktar. Bärlinan mot hallen läggs delvis uppe i bjälklaget.','**Väggen vid trappan** är hög utan stöd. Där byts reglarna mot limträ i ett stycke från platta till tak: 165 × 165 under nockbalken och tre 90 × 165 intill fönstret F03.','**Vind**: OSB i gavlarna spikas var 75 mm runt kanterna. Korsade stålband under råsponten, spända och skruvade i takbjälkarna.','YV1 har 215 mm isolering. U-värdena är överslag: energiberäkningen före startbesked avgör om väggen måste bli tjockare. Då växer den utåt.','Ångspärren tejpas obruten mellan golv, vägg och tak. Tryckprova innan gipsen sätts.','Duschrummet: bjälklaget sänks så att färdigt golv hamnar i nivå med passagen.'],2.2); return a
# ---------------------------------------------------------------- details
def yta(v,pts,f,w=.25,h_=None,c=INK): v.poly(pts,w,c,f,lay='DETALJ'); (v.skraff(Pg(pts),*h_) if h_ else None)
def bit(v,x0,x1,y0,y1,f=TRA,kryss=True,w=.35):
    v.rect(x0,x1,y0,y1,w=w,fill=f,lay='DETALJ')
    if kryss: v.line((x0,y0),(x1,y1),w=.09,lay='DETALJ'); v.line((x0,y1),(x1,y0),w=.09,lay='DETALJ')
def zick(v,a_,b_,c_,d_,n): # insulation between two edges a-b and d-c
    a_,b_,c_,d_=[np.array(q,float) for q in (a_,b_,c_,d_)]; v.line(*[tuple(a_+(b_-a_)*i/n) if i%2==0 else tuple(d_+(c_-d_)*i/n) for i in range(n+1)],w=.09,c='#b39c5f',lay='ISOL')
def vagg_v(v,z0,z1,s=1,x=0.0,nedre=True):
    """YV1 as vertical section: inner face at x, outside towards +x (s=1)."""
    X=lambda q:x+s*q; R=lambda a_,b_,f,w=.25:v.rect(min(X(a_),X(b_)),max(X(a_),X(b_)),z0,z1,w=w,fill=f,lay='DETALJ')
    R(0,.013,SKI); R(.013,.024,SKI); R(.024,.069,ISO); R(.069,.239,ISO); R(.239,.248,SKI); R(.248,.276,VIT,.13); R(.276,.298,TRA)
    zick(v,(X(.024),z0),(X(.024),z1),(X(.069),z1),(X(.069),z0),max(4,int((z1-z0)/.03))); zick(v,(X(.069),z0),(X(.069),z1),(X(.239),z1),(X(.239),z0),max(4,int((z1-z0)/.07))); v.line((X(.069),z0),(X(.069),z1),w=.5,c=BLA,lay='DETALJ')
def a_det():
    a=Ark('A-16','Detaljer','1:10','Takfot, sockel, fönster och glastakets anslutningar'); kol=[(18,150),(150,150),(282,150),(18,34),(150,34),(282,34)]
    t=h.T32; pz=1/math.cos(math.radians(32)); w_=.13
    # D1 eaves
    a.rubrik(15,279,'D1  Takfot, nya huset','1:10. Smal takfot utan nedhängande kant.'); v=Vy(a,18,158,10,-.12,4.42,'D1 Takfot'); z=lambda s,d:4.988-s*t+d*pz; band=lambda d0,d1,s0,s1,f,w=.25:v.poly([(s0,z(s0,d0)),(s1,z(s1,d0)),(s1,z(s1,d1)),(s0,z(s0,d1))],w,INK,f,lay='DETALJ')
    vagg_v(v,4.42,4.80)
    v.poly([(.069,4.80),(.239,4.80),(.239,z(.239,.113)),(.069,z(.069,.113))],.25,INK,ISO,lay='DETALJ'); bit(v,.069,.239,4.80,4.845); bit(v,.069,.239,4.845,4.89) if False else None
    v.rect(.239,.248,4.80,z(.248,.33),w=.25,fill=SKI,lay='DETALJ')
    band(0,.015,-.12,.0,TRA); band(.015,.043,-.12,.0,SPA); band(.043,.113,-.12,.03,ISO); zick(v,(-.12,z(-.12,.043)),(.03,z(.03,.043)),(.03,z(.03,.113)),(-.12,z(-.12,.113)),5); band(.113,.308,-.12,.239,ISO); zick(v,(-.12,z(-.12,.113)),(.239,z(.239,.113)),(.239,z(.239,.308)),(-.12,z(-.12,.308)),5); band(.308,.333,-.12,.75,VIT,.13)
    v.poly([(-.12,z(-.12,.113)),(.0,z(0,.113))],.5,BLA,None,close=False,lay='DETALJ')
    v.poly([(.15,z(.15,.333)),(.75,z(.75,.333)),(.75,z(.75,.238)),(.15,z(.15,.238))],.35,INK,TRA,lay='DETALJ'); v.line((.15,z(.15,.238)),(.75,z(.75,.333)),w=.09)
    band(.333,.353,-.12,.76,TRA); v.line((-.12,z(-.12,.355)),(.78,z(.78,.355)),w=.5,lay='DETALJ'); band(.355,.378,-.12,.76,VIT,.13); 
    for s in (.0,.335,.67): v.poly([(s,z(s,.378)),(s+.032,z(s+.032,.378)),(s+.032,z(s+.032,.403)),(s,z(s,.403))],.25,INK,TRA,lay='DETALJ')
    for s in (-.12,.16,.445): e=min(s+.36,.80); v.poly([(s,z(s,.41)),(e,z(e,.425)),(e,z(e,.447)),(s,z(s,.428))],.25,INK,STEG,lay='DETALJ')
    v.rect(.75,.772,4.79,5.0,w=.35,fill=VIT,lay='DETALJ'); v.rect(.30,.75,4.785,4.80,w=.25,fill=TRA,lay='DETALJ'); v.rect(.50,.52,4.785,4.80,w=.18,fill=VIT); v.arc(.845,4.90,.065,180,360,w=.5,c=INK,lay='DETALJ'); v.line((.772,4.93),(.80,4.93),(.91,4.905),w=.25)
    for q,s_,y_ in (((.40,z(.40,.43)),'Tegel på bär- och ströläkt',5.36),((.45,z(.45,.345)),'Papp på råspont 20',5.29),((.55,z(.55,.32)),'Luftspalt 25',5.22),((.62,z(.62,.28)),'Tass 45 × 95',5.15),((.76,4.97),'Takfotsbräda 22 × 220',5.08),((.89,4.88),'Hängränna 125, zink',4.93)): v.pil(q,s_,(.97,y_),2.1,fet=False)
    for q,s_,y_ in (((.51,4.79),'Luftspalt med insektsnät',4.70),((.40,4.79),'Takfotspanel 15',4.63),((.069,4.55),'Ångspärr, tejpas\nmot takets',4.50)): v.pil(q,s_,(.97,y_),2.1,fet=False)
    v.matt([.3,.75],4.52,av=4.78,text=['450']); v.niva(-.02,5.33,'') if False else None
    # D2 plinth
    a.rubrik(160,279,'D2  Sockel, nya huset','1:10. YV1 mot PL1.'); v=Vy(a,163,154,10,-.42,-.78,'D2 Sockel')
    v.rect(-.42,.20,-.14,-.04,w=.35,fill=BET,lay='DETALJ') if False else yta(v,[(-.42,-.04),(.20,-.04),(.20,-.34),(-.20,-.34),(-.40,-.14),(-.42,-.14)],BET,.35); [v.circ(x,-.09,.0085,.25,ROD,VIT) for x in (-.35,-.2,-.05)]; [v.circ(x,yy,.006,None,INK,INK) for x in (-.15,.0,.15) for yy in (-.30,-.09)]
    yta(v,[(-.42,-.14),(-.40,-.14),(-.20,-.34),(.20,-.34),(.20,-.44),(-.42,-.44)],CEL,.25,(2.4,45,.07,LJUS)); yta(v,[(.20,-.04),(.25,-.04),(.25,-.55),(.20,-.55)],CEL,.25,(1.6,45,.07,LJUS)); v.rect(.25,.26,-.62,-.04,w=.35,fill='#cfd3cf',lay='DETALJ')
    m=Pg([(-.42,-.44),(.20,-.44),(.20,-.55),(.55,-.55),(.55,-.62),(-.42,-.62)]); v.geom(m,.13,INK,VIT,lay='DETALJ'); v.skraff(m,1.8,60,.18,GRA,dash='prick'); v.line((-.42,-.62),(.55,-.62),w=.35,dash='streck',lay='DETALJ'); yta(v,[(.26,-.55),(.56,-.57),(.56,-.62),(.26,-.60)],CEL,.18,(1.4,45,.07,LJUS))
    v.circ(.44,-.70,.05,.35,BLA,VIT,lay='DETALJ'); v.line((.26,-.50),(.56,-.515),w=.5,lay='MARK_NY'); [v.line((q,-.50-.055*(q-.26)),(q-.02,-.52-.055*(q-.26)),w=.11) for q in (.32,.38,.44,.50,.55)]
    v.rect(-.42,.0,-.04,-.02,w=.13,fill=SKI,lay='DETALJ'); v.rect(-.42,-.004,-.02,0,w=.25,fill=TRA,lay='DETALJ'); v.rect(-.016,0,0,.12,w=.25,fill=VIT,lay='DETALJ')
    vagg_v(v,.005,.36); bit(v,.069,.239,-.04,.005); v.line((.069,-.043),(.239,-.043),w=.7,c=BLA,lay='DETALJ'); v.rect(.024,.069,-.04,.005,w=.25,fill=TRA); v.rect(0,.024,-.02,.005,w=.18,fill=SKI); v.rect(.276,.298,-.05,.36,w=.25,fill=TRA,lay='DETALJ'); v.line((.248,-.01),(.285,-.06),(.31,-.075),w=.35,lay='DETALJ')
    for q,s_,y_ in (((.262,.30),'Luftspalt, öppen nertill\nmed musnät',.30),((.29,-.063),'Droppbleck',.10),((.15,-.043),'Syllpapp och\ntätningslist',-.02),((.255,-.30),'Sockelisolering 50\noch cementskiva 10',-.18),((.225,-.40),'',-.3) if False else ((.45,-.505),'Mark faller 1:20',-.36),((.50,-.585),'Tjälisolering, bredd\nenligt konstruktören',-.45),((.44,-.70),'Dränering',-.60)): v.pil(q,s_,(.58,y_),2.1,fet=False)
    v.niva(-.36,0,'±0,00',lang=9); v.matt([-.5,0],-.75,'y',text=['500']) if False else None; v.text(-.275,-.10,'PL1',2.6,'B',halo=True); v.text(.155,.22,'YV1',2.6,'B',halo=True); v.matt([0,.3],.41,text=['300'])
    # D3 glass roof to new house
    a.rubrik(289,279,'D3  Glastak mot nya huset','1:10. Uppvärmt på insidan, ute ovanför rännan.'); v=Vy(a,292,156,10,-.02,1.86,'D3 Glastak mot vägg'); vagg_v(v,1.86,2.72,x=-.0)
    X=.298; bit(v,X,X+.09,2.06,2.29); v.text(X+.045,2.0,'',2); T=h.T15; zg=lambda s:2.42+(s-.30-.05)*T
    v.poly([(X+.09,2.104),(X+.09,2.29),(X+.13,2.30),(X+.50,zg(X+.50)-.05),(X+.50,zg(X+.50)-.236)],.35,INK,TRA,lay='DETALJ'); [v.poly([(s0,zg(s0)+d0),(X+.50,zg(X+.50)+d0),(X+.50,zg(X+.50)+d1),(s0,zg(s0)+d1)],.25,INK,'#d7e5ea',lay='DETALJ') for s0,d0,d1 in ((X+.20,-.045,-.037),(X+.20,-.020,-.008))]; v.poly([(X+.20,zg(X+.20)-.045),(X+.22,zg(X+.22)-.045),(X+.22,zg(X+.22)-.008),(X+.20,zg(X+.20)-.008)],.18,INK,'#555b58',lay='DETALJ')
    v.rect(X,X+.20,2.29,2.33,w=.25,fill=CEL,lay='DETALJ'); v.poly([(X+.004,2.62),(X+.004,2.335),(X+.19,2.335),(X+.19,2.40),(X+.24,2.415)],.6,INK,None,close=False,lay='DETALJ'); v.circ(X+.07,2.345,.007,.25,ROD,ROD); v.circ(X+.12,2.345,.007,.25,ROD,ROD); v.rect(X-.022,X+.0,2.50,2.72,w=.25,fill=TRA,lay='DETALJ'); v.rect(X-.05,X,2.33,2.50,w=.18,fill=SKI,lay='DETALJ')
    for q,s_,y_ in (((X+.004,2.58),'Plåt 150–300 upp\nbakom panelen',2.68),((X+.02,2.50),'Panelen slutar 100\növer rännan',2.56) ,((X+.40,zg(X+.40)-.012),'Isolerglas, härdat och\nlaminerat undertill',2.44),((X+.42,zg(X+.42)-.14),'Takbalk 78 × 180 cc 1 000,\nräknas för snöficka',2.32),((X+.095,2.345),'Värmekabel',2.20),((X+.15,2.31),'Isolering 40\nunder rännan',2.12),((X+.045,2.08),'Bärlina 90 × 225 *,\nskruvad i stommen',1.99)): v.pil(q,s_,(.83,y_),2.1,fet=False)
    v.text(.15,2.05,'YV1',2.6,'B',halo=True); v.text(X+.30,1.96,'Inne',2.4,'I',c=GRA); v.text(X+.36,2.66,'Ute',2.4,'I',c=GRA); v.matt([X,X+.20],2.80,text=['200'])
    # D4 window
    a.rubrik(15,142,'D4  Fönster i YV1','1:10. Överkant och underkant.'); v=Vy(a,44,38,10,-.06,0,'D4 Fönster')
    vagg_v(v,0,.30); vagg_v(v,.68,.94)
    U=.298; 
    bit(v,.069,.239,.255,.30); bit(v,.069,.239,.68,.725); bit(v,.069,.239,.725,.77) if False else None
    for z0,z1,ov in ((.312,.355,0),(.625,.668,1)): v.rect(U-.145,U-.03,z0,z1,w=.35,fill=TRA,lay='DETALJ')
    for z0,z1 in ((.357,.405),(.575,.623)): v.rect(U-.095,U-.035,z0,z1,w=.35,fill=TRA,lay='DETALJ')
    for q in (U-.080,U-.064,U-.048): v.rect(q-.002,q+.002,.40,.58,w=.18,fill='#d7e5ea',lay='DETALJ')
    v.rect(.0-.03,U-.145,.300,.320,w=.25,fill=TRA,lay='DETALJ'); v.rect(0,U-.145,.655,.668,w=.18,fill=SKI,lay='DETALJ'); v.line((U-.035,.350),(U+.04,.318),(U+.04,.305),w=.5,lay='DETALJ'); v.line((U-.035,.70),(U-.0,.70),(U+.045,.675),(U+.045,.665),w=.5,lay='DETALJ')
    v.rect(U,U+.022,.18,.303,w=.25,fill=VIT,lay='DETALJ'); v.rect(U,U+.022,.655,.665,w=.1,fill=VIT); v.rect(U,U+.022,.68,.80,w=.25,fill=VIT,lay='DETALJ'); v.rect(-.02,0,.655,.75,w=.25,fill=VIT,lay='DETALJ')
    for q,s_,y_ in (((U+.01,.75),'Foder 22 × 120, vitt',.88),((U+.02,.69),'Droppbleck över foder',.80),((U-.09,.645),'Karm 115, drevmån 12\nfogas ute och inne',.70),((U-.064,.49),'Treglas, U ≤ 1,1 för\nhela fönstret',.52),((U+.02,.327),'Fönsterbleck, fall 1:4,\nuppvikt i sidorna',.38),((.05,.31),'Fönsterbänk 20, furu',.24)): v.pil(q,s_,(.52,y_),2.1,fet=False)
    v.matt([U-.145,U-.03],1.0,text=['115']); v.text(.15,.10,'YV1',2.6,'B',halo=True)
    # D5 winter garden foot
    a.rubrik(147,142,'D5  Vinterträdgårdens fot','1:10. Mot gården.'); v=Vy(a,150,38,10,-.62,-.62,'D5 Fot')
    yta(v,[(-.62,-.04),(-.05,-.04),(-.05,-.34),(-.35,-.34),(-.50,-.14),(-.62,-.14)],BET,.35); yta(v,[(-.62,-.14),(-.50,-.14),(-.35,-.34),(-.05,-.34),(-.05,-.44),(-.62,-.44)],CEL,.25,(2.4,45,.07,LJUS)); yta(v,[(-.05,-.04),(.0,-.04),(.0,-.50),(-.05,-.50)],CEL,.25,(1.6,45,.07,LJUS)); yta(v,[(0,.03),(.11,.03),(.11,-.60),(0,-.60)],'#c9ccc9',.35); [v.circ(x,-.09,.0085,.25,ROD,VIT) for x in (-.56,-.42,-.28,-.14)]
    v.rect(-.62,-.02,-.04,-.02,w=.13,fill=SKI); v.rect(-.62,-.02,-.02,0,w=.25,fill=STEG,lay='DETALJ'); bit(v,-.03,.06,.05,.12); v.rect(-.03,.06,.12,.36,w=.13,fill='#f4eee2',lay='DETALJ'); v.rect(-.012,.030,.12,.36,w=.18,fill='#d7e5ea',lay='DETALJ'); v.line((.009,.12),(.009,.36),w=.13); v.line((-.03,.035),(.06,.035),w=.7,c=BLA); v.line((.05,.055),(.09,.045),(.12,.025),w=.5); v.line((.0,-.2),(.0,.03),w=.13); v.line((.015,.05),(.015,-.03),(-.10,-.03),(-.10,-.20),w=.5,c=GRON,lay='DETALJ')
    v.line((.11,-.10),(.32,-.115),w=.5,lay='MARK_NY'); [v.line((q,-.10-.07*(q-.11)),(q-.02,-.12-.07*(q-.11)),w=.11) for q in (.15,.20,.25,.30)]
    for q,s_,y_ in (((.02,.30),'Isolerglas i limträstomme',.32),((.055,.09),'Bottenlist i ek eller lärk',.22),((.02,.035),'EPDM och tätband',.13),((-.05,-.03),'Stolpsko, förankras i\nkantbalken, inte i graniten',.02),((.06,-.30),'Granitkant 110, 700 hög',-.22),((-.025,-.42),'Köldbrytande isolering 50',-.36)): v.pil(q,s_,(.36,y_),2.1,fet=False)
    v.text(-.50,-.095,'PL3',2.6,'B',halo=True); v.niva(-.58,0,'±0,00',lang=9)
    # D6 new opening SP1
    a.rubrik(289,142,'D6  Ny öppning SP1 i lilla huset','1:10. Överkant, med glastaket utanför.'); v=Vy(a,291,38,10,-.22,1.86,'D6 Ny öppning')
    yta(v,[(-.22,2.30),(.0,2.30),(.0,2.42),(-.22,2.42)],GAF_,.25); v.text(-.11,2.345,'bjälklag',2.0,c=MORK); zt=lambda s:2.55-(s-.17)*h.T40; yta(v,[(-.12,zt(-.12)),(.17,zt(.17)),(.17,zt(.17)-.20),(.10,zt(.10)-.26),(-.12,zt(-.12)-.26)],GAF_,.25)
    bit(v,.0025,.1675,2.06,2.285,SPA); v.rect(-.013,.0,2.05,2.30,w=.18,fill=SKI); v.rect(.17,.188,2.03,2.30,w=.18,fill=TRA); v.rect(.0,.17,2.03,2.05,w=.25,fill=TRA); v.rect(.02,.075,1.86,2.03,w=.35,fill='#8fa38c'); v.rect(.085,.14,1.86,2.03,w=.35,fill='#8fa38c')
    X=.17; zs=lambda d:2.42+d*T; P0,P1=X+.0325,X+.1475     # own beam on own posts, 35 mm from the wall
    v.rect(X+.045,X+.135,1.86,2.21,w=.18,c=GRA,dash='streck',lay='DETALJ'); bit(v,P0,P1,2.21,2.39,SPA); v.rect(X+.018,P0,2.05,2.39,w=.09,fill=ISO,lay='DETALJ'); zick(v,(X+.018,2.05),(X+.018,2.39),(P0,2.39),(P0,2.05),12)
    v.rect(X+.004,X+.205,2.39,2.418,w=.25,fill=CEL,lay='DETALJ'); v.poly([(X+.008,2.525),(X+.008,2.422),(X+.196,2.422),(X+.196,2.468)],.6,INK,None,close=False,lay='DETALJ'); [v.circ(X+q,2.434,.007,.25,ROD,ROD) for q in (.07,.12)]
    v.line((-.06,zt(-.06)-.012),(X+.012,zt(X+.012)-.012),(X+.034,2.475),w=.6,c=BLA,lay='DETALJ')
    v.poly([(P1,zs(.1475)-.196),(P1,2.39),(X+.21,2.39),(X+.21,zs(.21)-.01),(X+.42,zs(.42)-.01),(X+.42,zs(.42)-.196)],.35,INK,TRA,lay='DETALJ'); [v.poly([(X+.19,zs(.19)+d0),(X+.42,zs(.42)+d0),(X+.42,zs(.42)+d1),(X+.19,zs(.19)+d1)],.25,INK,'#d7e5ea',lay='DETALJ') for d0,d1 in ((0,.008),(.025,.037))]
    for q,s_,y_ in (((.05,zt(.05)),'Takutsprånget kapas\ni liv med väggen',2.74),((X+.026,2.50),'Plåt ner i rännan, inte fäst:\nhusen får röra sig',2.65),((X+.34,zs(.34)+.03),'Glastak, se D3',2.555),((X+.19,2.404),'Isolering 30 under rännan',2.50),((X+.09,2.30),'Glastakets egen balk\n115 × 180 * på egna stolpar',2.44),((X+.025,2.16),'Glipa 35, mjuk isolering',2.33),((X+.09,2.0),'Stolpe 90 × 90 bredvid\nöppningen',2.25),((.085,2.17),'Balk 165 × 225 *, bredden\nefter väggens mått',2.12),((.11,1.92),'Skjutdörr SP1',1.97)): v.pil(q,s_,(.62,y_),2.1,fet=False)
    v.text(-.13,2.0,'Kök',2.4,'I',c=GRA); v.text(X+.26,1.92,'Vinterträdgård',2.4,'I',c=GRA); return a
GAF_='#d3d6d4'
# ---------------------------------------------------------------- stairs
def a_tr():
    a=Ark('A-14','Trappor','1:25','T1 i nya huset och T2 till loftet'); a.rubrik(15,279,'T1, plan','1:25'); v=Vy(a,26,122,25,7.0,-9.35,'T1 plan'); v.geom(h.NY_E.intersection(B(7.0,-9.35,9.25,-5.65)),.5,INK,p.NYF,lay='VAGG_NY'); T=dict(lay='TRAPPA'); tn=lambda m:(.96,.96,.95) if m not in FARG else FARG[m]
    for k in range(4): v.line((7.2+.25*k,-6.7),(7.2+.25*k,-5.8),w=.25,**T); v.line((7.2+.25*k-.03,-6.7),(7.2+.25*k-.03,-5.8),w=.09,dash='kort',c=GRA,**T)
    v.line((8.2,-6.7),(8.2,-5.8),w=.25,**T); [v.line((8.2,-6.7-.25*k),(9.1,-6.7-.25*k),w=.25,**T) for k in range(11)]; v.rect(8.18,8.22,-9.2,-6.7,w=.25,fill=VIT,**T); v.rect(7.2,8.2,-6.72,-6.68,w=.25,fill=VIT,**T); [v.rect(x-.045,x+.045,y-.045,y+.045,w=.35,fill=VIT,**T) for x,y in ((7.18,-6.7),(8.209,-6.7),(8.2,-9.2))]
    for k in range(4): v.text(7.325+.25*k,-5.95,str(k+1),2.2,c=GRA)
    v.text(8.45,-5.95,'5',2.2,c=GRA); v.text(8.68,-6.18,'vilplan +0,90',2.1,halo=True); [v.text(8.95,-6.825-.25*k,str(k+6),2.2,c=GRA,dy=-.8) for k in range(10)]; p.riktpil(v,(7.28,-6.42),(8.62,-6.42),(8.62,-9.1)); v.text(8.62,-9.3,'+2,88',2.4,'M'); v.text(7.14,-6.98,'±0,00',2.4,'M')
    v.matt([7.2,8.2,9.1],-9.62,text=['4 × 250 = 1000','900']); v.matt([-9.2,-6.7],7.8,'y',text=['10 × 250 = 2500']); v.matt([-6.7,-5.8],6.86,'y',text=['900'])
    a.rubrik(124,279,'T1, sektion','1:25. Sedd mot öster.'); s=sekt(a,128,146,25,'x',8.66,5.78,9.45,-.1,3.1,mat=lambda l,m:l in('G_new','U_new'),far=.5,namn='T1 sektion'); s.matt([5.8,6.7,9.2],-.22,text=['900','10 × 250 = 2500']); s.matt([0,.90,2.88],9.58,'y',text=['5 × 180 = 900','11 × 180 = 1980'])
    s.line((6.05,.90),(6.05,3.0),w=.25,c=BLA,lay='MATT'); s.text(6.05,2.0,'2100 fri höjd',2.3,'M',rot=90,c=BLA,halo=True,dx=-.8)
    a.rubrik(124,130,'T1, vy från hallen','1:25. Sedd mot öster.'); w=fas(a,128,32,25,'W',5.8,8.42,-.03,2.28,mat=lambda l,m:l=='G_new',djup=(7.05,9.2),namn='T1 vy',ton=tn,kontur=False); w.line((5.8,0),(8.42,0),w=.5); w.matt([0,.9],8.55,'y'); w.text(7.2,1.5,'Räcke 900',2.1,halo=True,rot=36)
    a.rubrik(303,279,'T2, vy','1:25. Sedd mot väster.'); w=fas(a,306,158,25,'E',2.8,4.78,-.05,2.72,mat=lambda l,m:l=='S_old' and m!='concrete',djup=(-3.80,-2.99),namn='T2 vy',ton=tn,kontur=False); w.line((2.8,0),(4.78,0),w=.5); w.line((2.8,2.44),(4.78,2.44),w=.18,dash='streck',c=GRA); w.matt([0,2.44],4.9,'y',text=['11 × 222 = 2440']); w.niva(5.04,2.44,'+2,44*'); w.niva(5.04,0,'±0,00')
    a.rubrik(303,142,'T2, plan','1:25'); v=Vy(a,318,44,25,2.88,2.85,'T2 plan'); v.rect(2.88,2.98,2.85,4.62,w=.35,fill=p.GAF); v.rect(3.022,3.654,2.96,4.42,w=.25,**T)
    for k in range(10):   # alternating treads: right and left half
        y1=4.42-.14*k; x0,x1=((3.022,3.345) if k%2==0 else (3.331,3.654)); v.rect(x0,x1,y1-.225,y1,w=.25,fill=VIT if k%2 else '#f1efe9',**T); v.text((x0+x1)/2,y1-.06,str(k+1),2.0,c=GRA,dy=-.8)
    v.rect(2.98,3.68,3.02,4.34,w=.25,dash='streck',c=GRA); v.matt([2.98,3.68],4.72); v.matt([3.02,4.42],3.82,'y',text=['10 × 140 = 1400']); v.pil((3.68,3.3),'Hål 700 × 1 320',(3.98,3.2),2.0)
    noter(a,15,104,104,['**T1**: 16 steghöjder à 180, 15 steg med djup 250. 2 × 180 + 250 = 610. Vangstycken och räcke vitmålade, steg i oljad furu, handledare i ek.','Räcke minst 900 högt. Fritt mått mellan spjälor högst 100. Inget att klättra på.','Fri höjd minst 2 000 över stegens framkant.','Skåp under T1: golvvärmefördelare och städ.','**T2**: brant sambatrappa i furu, 58 grader, vänster och höger steg växlar. Räcke 900 på fria sidan och runt hålet. I modellen sjunker det till 600 vid norra änden: **höjs till 900 hela vägen**.','T2 uppfyller inte måtten för en vanlig trappa. Loftet räknas som förråd och extra sovplats. Ska det bli sovrum prövas trappa och utrymning i bygglovet.','Beställs efter mätning på plats, när stomme och bjälklag är färdiga.'],2.1); return a
# ---------------------------------------------------------------- windows and doors
def a_fd():
    a=Ark('A-15','Fönster och dörrar','1:50','Uppställning och förteckning'); a.rubrik(15,279,'Fönster och dörrar','1:50, sedda utifrån. Mått är modulmått, alltså hålet i väggen.'); GR,GL='#8fa38c','#cfdde2'
    F=[('F01','S',h.H.OPS[0]),('F02','W',h.H.OPW[0]),('F03','E',h.H.OPE[2]),('F04','E',h.H.OPE[0]),('F05','S',h.H.OPS[1]),('F06','W',h.H.OPW[2]),('F07','N',h.H.OPN[2]),('F08','N',h.H.OPN[1]),('F09','S',h.H.OPS[2]),('F10','E',h.H.OPE[1]),('F11','E',(5.95,7.05,1.0,2.0)),('BF3','N',h.H.OLD_N[2]),('F12','W',(2.33,3.17,2.95,3.37))]
    x=26; y0=227
    for t,r,(a0,b0,z0,z1) in F:
        if t=='F10': x,y0=26,165
        if t=='BF3': xs,ys=x,y0; x,y0=xb,227
        if t=='F12': x,y0=xs,ys
        s=-1 if r in 'WN' else 1; u0,u1=sorted((s*a0,s*b0)); w=u1-u0; m=.16; d=dict(S=(-12.6,-11.9),W=(.3,1.2),E=(-9.9,-9.0),N=(5.2,6.0))[r]
        if t=='F11': d=(-6.4,-5.8)
        if t=='BF3': d=(-5.85,-5.3)
        if t=='F12': d=(-.3,.3)
        lay=(lambda l,mm:l in('G_new','U_new')) if t not in('F11','F12','BF3') else (lambda l,mm:l=='S_old')
        v=fas(a,x-m*20,y0-m*20,50,r,u0-m,u1+m,z0-m,z1+m,mat=lay,djup=d,namn=t,kontur=False,px=.002); v.matt([u0,u1],z0-m-.16,h=2.1); v.matt([z0,z1],u0-m-.08,'y',h=2.1); a.text(x+w*10,y0+(z1-z0)*20+5,t,3,'B','c'); x+=w*20+16
        if t=='F09': xb=x
    y0=165; x+=4
    def dorr(t,w_,h_,hh=None):
        nonlocal x
        v=Vy(a,x,y0,50,0,0,t); a.text(x+w_*10,y0+h_*20+5,t,3,'B','c'); v.matt([0,w_],-.20,h=2.1); v.matt([0,h_],-.12,'y',h=2.1); x+=w_*20+16; return v
    u0,u1,z0,z1=-5.0,-4.0,0,2.10; m=.12; v=fas(a,x-m*20,y0,50,'N',u0-m,u1+m,0,z1+m,mat=lambda l,mm:l=='S_old' and mm!='granite',djup=(-7.79,-7.4),namn='YD1',kontur=False,px=.002); v.matt([u0,u1],-.20,h=2.1); v.matt([z0,z1],u0-m-.08,'y',h=2.1); a.text(x+10,y0+z1*20+5,'YD1',3,'B','c'); x+=1.0*20+18
    v=dorr('YD2',1.01,2.10); v.rect(0,1.01,0,2.10,w=.35,fill=GR,lay='DORR')
    for a0 in (.004,.507): v.rect(a0,a0+.499,.01,2.09,w=.18,fill=GR,lay='DORR'); v.rect(a0+.075,a0+.424,.15,2.015,w=.18,fill=GL,lay='DORR')
    v.line((.08,.15),(.43,1.05),(.08,2.01),w=.09,dash='kort'); v.line((.93,.15),(.58,1.05),(.93,2.01),w=.09,dash='kort')
    v=dorr('SP1',2.70,2.05); v.rect(0,2.70,0,2.05,w=.35,fill=GR,lay='DORR'); [(v.rect(a0,a0+1.32,.03,1.99,w=.25,fill=GR,lay='DORR'),v.rect(a0+.09,a0+1.23,.14,1.90,w=.18,fill=GL,lay='DORR')) for a0 in (.05,1.33)]; p.riktpil(v,(2.35,1.0),(1.75,1.0)); v.text(2.0,.72,'skjuts',2.0,c=MORK); v.text(.71,.72,'fast',2.0,c=MORK)
    v=dorr('D01–D04',.80,2.10); v.rect(0,.80,0,2.10,w=.35,fill=VIT,lay='DORR'); v.rect(.04,.76,.01,2.06,w=.18,lay='DORR'); [v.rect(q0,q1,z0,z1,w=.18,lay='DORR') for q0,q1 in ((.14,.37),(.43,.66)) for z0,z1 in ((.14,.88),(1.02,1.93))]; v.circ(.71,1.0,.02,.25)
    v=dorr('D05',.80,2.10); v.rect(-.02,.84,0,2.14,w=.35,fill=VIT,lay='DORR'); [v.rect(q0,q1,z0,z1,w=.18,lay='DORR') for q0,q1 in ((.10,.37),(.45,.72)) for z0,z1 in ((.14,.88),(1.02,1.93))]; v.line((-.10,2.19),(1.65,2.19),w=.5,lay='DORR'); x+=12
    v=dorr('TF1',.55,1.18); v.rect(0,.55,0,1.18,w=.35,fill='#8d9392',lay='FONSTER'); v.rect(.085,.465,.09,1.05,w=.18,fill=GL,lay='FONSTER'); v.line((.0,1.10),(.55,1.10),w=.13,lay='FONSTER')
    W=[('F01',1,'2 000 × 1 700','+0,50','07','Två bågar utan spröjs','Säkerhetsglas'),('F02',2,'1 200 × 1 500','+0,70','07','Två bågar, spröjs',''),('F03',1,'1 000 × 1 900','+1,60','06, 11','Två bågar, spröjs. Trapphus','Säkerhetsglas'),('F04',1,'600 × 1 000','+1,10','08','En båge, spröjs',''),('F05',1,'600 × 1 000','+1,10','08','En båge, spröjs',''),('F06',2,'1 100 × 1 300','+3,63','12, 14','Två bågar, spröjs','Utrymning, spärr'),('F07',1,'1 500 × 1 100','+3,63','13','Två bågar, spröjs','Utrymning, spärr'),('F08',1,'1 200 × 1 100','+3,63','12','Två bågar, spröjs','Spärr'),('F09',1,'1 200 × 1 100','+3,63','14','Två bågar, spröjs','Spärr'),('F10',1,'600 × 1 000','+3,98','15','En båge, spröjs, frostat glas','Tål fukt'),('F11',1,'1 100 × 1 000','+1,00','01','Två bågar, spröjs. Vit',''),('F12',2,'840 × 420 *','+2,95','21','Halvrund. Vit','Mäts på plats'),('TF1',2,'550 × 1 180','+5,63','12, 13','Takfönster, treglas, mörkgrå plåt','Fjärrstyrt, mörkläggning'),('BF3',1,'1 200 × 1 000','+1,00','02','Nytt köksfönster, två bågar, spröjs. Vit','Bredare hål, ny balk över')]
    a.text(15,150,'Fönster',2.8,'S'); y=a.tabell(15,149,[('Nr',10,'l'),('Antal',11,'r'),('Mått',27,'l'),('Underkant',18,'l'),('Rum',15,'l'),('Utförande',52,'l'),('Krav',34,'l')],W,2.2,4.55)
    noter(a,15,y-6,166,['Trä med utvändig alubeklädnad, treglas, U högst 1,1. Nya huset: grön båge, vitt foder. Förhall och loft: vit båge som i lilla huset.','Utrymning: öppningsbar utan fast mittpost, fri bredd minst 500, fri höjd minst 600, tillsammans minst 1 500.','**Barnsäkerhet**: fönster på övervåningen får spärr.','Tolv fönster i nya huset i sju storlekar, alla i hela decimeter. Karmen är ca 20 mindre än måttet.','**TF1** sitter mellan sparrarna (cc 600), så inget behöver växlas av. Underkanten är 2,7 m över golvet. Barnspärr i rum 13, där lofthyllan når upp.','**BF3** byts mot ett bredare, mitt för diskhon. Övriga fönster i lilla huset, BF1, BF2, BF4 och BF5, behålls: ses över, kittas och målas.'],2.2)
    D=[('YD1',1,'1 000 × 2 100','01','Ytterdörr i trä, glas upptill, grön','U högst 1,2'),('YD2',1,'1 010 × 2 100','05','Pardörr i glas mot gården, grön','Ingår i glaspartiet'),('YD3',1,'1 010 × 2 100','05','Pardörr mot öster','**Tillval, inte ritad**'),('SP1',1,'2 700 × 2 050','02–05','Skjutparti, ett fast och ett rörligt blad','Låg tröskel, säkerhetsglas'),('BD1',1,'900 × 2 050 *','01–02','Dagens ytterdörr, pardörr','Behålls, renoveras'),('BD2',2,'780 × 2 000 *','02–03, 02–04','Dagens innerdörrar','Behålls eller byts lika'),('D01',1,'900 × 2 100','06–08','Spegeldörr, vit, 9×21','Luftspalt nertill'),('D02',1,'800 × 2 100','11–12','Spegeldörr, vit, 8×21','Ingen tröskel'),('D03',1,'800 × 2 100','11–13','Spegeldörr, vit, 8×21','Ingen tröskel'),('D04',1,'800 × 2 100','11–14','Spegeldörr, vit, 8×21','Ingen tröskel'),('D05',1,'800 × 2 100','11–15','Skjutdörr utanpå vägg, vit','Lås och tätningsborst')]
    D=[tuple(q.replace('**','') if isinstance(q,str) else q for q in r) for r in D]
    a.text(196,150,'Dörrar och glaspartier',2.8,'S'); y=a.tabell(196,149,[('Nr',11,'l'),('Antal',11,'r'),('Mått',30,'l'),('Rum',24,'l'),('Utförande',72,'l'),('Krav och anmärkning',60,'l')],D,2.2,4.55); noter(a,196,y-6,206,['Fri bredd i en innerdörr blir ca 100 mindre än måttet. D01 till wc är därför 900 bred, i övrigt som på bilden. Kravet på tillgänglighet **stäms av i bygglovet**.','Trycken och beslag i obehandlad mässing, samma serie i hela huset.','Glas lägre än 600 över golv och glas i dörrar är säkerhetsglas.','Beställ när stommen är rest och hålen är mätta.'],2.2); return a
# ---------------------------------------------------------------- fitted interiors
MOB=('sage','oak','porcelain','zellige','brass','steel','white','mirror','glass','black','bathtile','lime','limeocc','trimw','green','sage_parl','white_parl','pine','ceil','ceilp','extold','mosaic','floor','zincd','poche','iron','ochreint','ochreint_parl')
TON=dict(sage=(.76,.83,.76),sage_parl=(.80,.86,.80),oak=(.90,.80,.65),zellige=(.93,.95,.95),bathtile=(.90,.93,.94),porcelain=(1,1,1),black=(.35,.35,.35),mirror=(.86,.91,.93),glass=(.87,.92,.94),brass=(.85,.72,.42),white=(1,1,1),white_parl=(1,1,1),ochreint=(.93,.80,.56),ochreint_parl=(.94,.83,.62),lime=(.97,.97,.96))
def E(a,x,y,r,u0,u1,z0,z1,d,nm,lay): return fas(a,x,y,25,r,u0,u1,z0,z1,mat=lambda l,m:m in MOB and l in lay,djup=d,namn=nm,kontur=False,px=.002,ton=lambda m:TON.get(m,FARG.get(m,(.96,.96,.95)) if m not in('extold','ochre') else (.96,.96,.95)),w=.11)
def med_inredning(f):
    def g():
        import mobler; n0=len(geo.TRI); mobler.bygg(); a=f(); del geo.TRI[n0:]; return a
    g.__name__=f.__name__; return g
@med_inredning
def a_kok():
    a=Ark('A-17','Kök och skåpvägg','1:25','Uppställningar'); O=('F_old','S_old')
    a.rubrik(15,279,'Kök, vägg mot norr','1:25'); v=E(a,26,172,'S',5.30,8.73,0,2.36,(3.99,5.6),'Kök norr',O); v.matt([5.4,5.97,6.57,7.17,7.53,8.13,8.73],-.17); v.matt([0,.90,1.50,2.285],5.17,'y')
    for u,z,t in ((5.685,.02,'Lådor'),(6.27,.02,'Diskmaskin'),(6.87,.02,'Diskho'),(7.35,.02,'Sopor'),(7.83,1.35,'Kyl'),(8.43,1.35,'Frys')): v.text(u,z,t,2.1,'S',halo=True,dy=1)
    a.rubrik(180,279,'Skänk mot öster, rum 02','1:25'); v=E(a,190,172,'W',-4.05,-.17,0,2.36,(8.1,8.95),'Skänk',O); v.matt([-3.95,-.35],-.17,text=['8 × 450 = 3600']); v.matt([0,.832],-4.18,'y')
    a.rubrik(15,155,'Köksö, mot diskbänken','1:25'); v=E(a,30,48,'N',-7.62,-5.18,0,1.0,(-3.75,-2.95),'Köksö',('F_old',)); v.matt([-7.50,-7.05,-6.60,-6.0,-5.65,-5.30],-.17); v.matt([0,.90],-7.80,'y'); [v.text(u,.42,t,2.1,'S',halo=True) for u,t in ((-7.275,'Lådor'),(-6.825,'Skåp'),(-6.3,'Ugn'),(-5.82,'Skåp'),(-5.47,'Skåp'))]
    a.text(30,96,'Bänkskiva 2 260 × 1 340 i ek. Tre barstolar mot söder.',2.2)
    a.rubrik(143,155,'Skåpvägg i vardagsrummet, rum 07','1:25'); v=E(a,152,44,'S',1.02,5.90,0,2.5,(-6.52,-5.75),'Skåpvägg',('F_new','G_new')); v.matt([1.10,2.90,4.00,5.80],-.17,text=['3 × 600 = 1800','1100','3 × 600 = 1800']); v.matt([0,.772,1.90,2.29,2.5],.90,'y',text=['772','1128','390','210']); [v.text(u,.45,t,2.1,'S',halo=True) for u,t in ((2.0,'Garderob, 600 djup'),(4.9,'Garderob, 600 djup'),(3.45,'Skrivplats'))]
    noter(a,356,279,48,['Beslag och blandare i mässing.','Skåpstommar 560 djupa, bänk 600. Skänk 360, skåpvägg 600.','Hällen har inbyggd fläkt. Kanal eller kolfilter bestäms med ventilationsfirman.','Läckageskydd under diskho, diskmaskin, kyl och frys.','Eluttag: tre dubbla över bänken, två i ön, ett i skänken, två i skrivplatsen.','Fönstret över diskhon är nytt, 1 200 × 1 000 (BF3).','Snickerier mäts på plats när väggarna är klädda.'],2.1); return a
@med_inredning
def a_vat():
    a=Ark('A-18','Våtrum, tvätt och förhall','1:25','Uppställningar'); U=('F_up','U_new')
    a.rubrik(15,279,'Duschrum 15, mot söder','1:25'); v=E(a,24,172,'N',-9.1,-6.05,2.88,5.30,(11.08,12.3),'Duschrum söder',U); v.matt([-9.1,-6.95,-6.05],2.71); v.matt([2.88,4.08,5.28],-9.23,'y')
    a.rubrik(155,279,'Duschrum 15, mot norr','1:25'); v=E(a,158,172,'S',6.05,9.1,2.88,5.30,(-11.02,-10.3),'Duschrum norr',U); v.matt([6.05,7.2,8.0,9.1],2.71)
    a.rubrik(287,279,'Tvätt och wc 08, mot söder','1:25'); v=E(a,290,172,'N',-9.1,-6.2,0,2.42,(10.95,12.3),'Tvätt söder',('F_new','G_new')); v.matt([-9.08,-8.13,-7.48,-6.86,-6.26],-.17,text=['950','650','620','600'])
    a.rubrik(15,155,'Förhall 01, mot väster','1:25'); v=E(a,30,48,'E',5.52,7.50,0,2.3,(-3.75,-3.05),'Förhall väster',('F_old','S_old')); v.matt([5.565,7.435],-.17,text=['4 × 467 = 1870']); v.matt([0,2.11],5.38,'y')
    a.rubrik(122,155,'Förhall 01, mot öster','1:25'); v=E(a,126,48,'W',-7.50,-5.52,0,2.3,(5.40,6.1),'Förhall öster',('F_old','S_old')); v.matt([-7.42,-5.60],-.17,text=['Bänk 1820']); v.matt([0,.465],-7.63,'y')
    a.rubrik(215,155,'Bad och dusch 04, mot norr','1:25'); v=E(a,220,48,'S',.17,2.88,0,2.3,(4.55,5.5),'Bad norr',('F_old','S_old')); v.matt([.17,2.88],-.17,stj=True); v.matt([0,1.2],3.0,'y')
    noter(a,340,155,64,['Tätskikt enligt branschreglerna, av behörig firma med intyg.','Vägghängd wc med inbyggd fixtur i rum 04, 08 och 15.','Rum 08: wc och handfat syns inte i vyn mot söder. Lägen på plan A-03.','Fall mot brunn i duschen 1:150 till 1:50. Inget bakfall i resten av rummet.','Rum 04: plats för dusch som i dag. Läget på avloppet styr.','Förhallens skåp 600 djupa. Ventilera bakom.','Duschglas härdat, 2 000 högt.'],2.1); return a
ALLA=[a_del,a_tr,a_fd,a_det,a_kok,a_vat]
if __name__=='__main__':
    import subprocess,sys; F={f.__name__:f for f in ALLA}; L=[F[n]() for n in (sys.argv[1:] or F)]; spara(L,'ut/det.pdf'); [print(k) for a in L for k in krockar(a)]; subprocess.run('rm -f ut/de-*; pdftoppm -r 130 -png ut/det.pdf ut/de',shell=True)
