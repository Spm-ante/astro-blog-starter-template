# Four A3 sheets for the engineer, same look as the A drawings. Numbers come from rakna.py.
import sys, os, math, subprocess
_d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); R_=next(p for p in (os.path.join(_d,'ritning'),os.path.join(_d,'ritningar','kod')) if os.path.isdir(p)); sys.path.insert(0,R_); HIT=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(1,HIT); os.chdir(R_)
import rit; from sekt import *; import tomt, mur; import rakna, stenmur
L_,R,I=rakna.allt(); IX={}
for i in I: IX.setdefault((i['namn'],i['dim'] if 'dim' in i else ''),i)
def hit(n,d=None): return next(i for i in I if i['namn'].startswith(n) and (d is None or i.get('dim')==d))
GUL='#b87a00'; GR='#4f7a4a'; ROD_='#b23c22'; BL='#2f5d7c'; SNO='#cfe0ea'; TR='#d9a441'
pc=lambda u:f'{round(100*u)} %'
STATUS='Förgranskning – ej bygghandling'
def stamp(a,n):
    a.rect(10,10,400,277,.35); a.line((10,28),(410,28),w=.35)
    for x in (92,232,316,352,381): a.line((x,10),(x,28),w=.18)
    a.text(13,21.4,rit.PROJ[0],3.6,'B'); a.text(13,16.8,rit.PROJ[1],2.6); a.text(13,12.6,'Tillbyggnad och ombyggnad av enbostadshus',2.2,c=GRA)
    a.text(95,21.4,a.titel,3.9,'B'); a.text(95,16.6,a.r2,2.5,c=GRA); a.text(95,12.4,'Hör ihop med ritningarna A-00 till A-19, daterade 2027-01-02.',2.2,c=GRA)
    a.text(235,23.4,STATUS,2.4,'S',c=ROD); a.text(235,19.6,'Överslag gjort med AI. En konstruktör räknar om och ansvarar.',2.2); a.text(235,16.0,'Beställ inget limträ, glas eller betong på detta.',2.2); a.text(235,12.4,'1 kN motsvarar tyngden av ca 100 kg.',2.2,c=GRA)
    for x,r,v in ((319,'Skala (A3)',a.skala),(355,'Datum','2027-01-02')): a.text(x,23.4,r,2.1,c=GRA); a.text(x,17.2,v,3.2 if len(v)<9 else 2.9,'S')
    a.text(384,23.4,'Ritning',2.1,c=GRA); a.text(384,14.6,a.nr,6.2,'B'); a.text(355,12.4,f'Blad {n[0]} av {n[1]}',2.2,c=GRA)
def ring(a,x,y,n,c,r=2.7): a.circ(x,y,r,None,fill=c); a.text(x,y-.98,str(n),2.7,'B','c',c=VIT)
def ringv(v,x,y,n,c,dx=0,dy=0): ring(v.a,v.X(x)+dx,v.Y(y)+dy,n,c)
_para=rit.Ark.para
def para(s,x,y,t,*q,**k): return _para(s,x,y,t.replace(' × ','\u00a0×\u00a0').replace(' kr','\u00a0kr').replace(' 000','\u00a0000'),*q,**k)   # keep sizes and sums on one line
rit.Ark.para=para
# --------------------------------------------------------------- findings: nr, colour, part, what I found, proposal, extra cost
UTAN=os.environ.get('UTANPRIS')=='1'; K_='ku' if UTAN else 'k'
gn=R['gn']; sm=stenmur.ALLT; sp=hit('Balk över SP1, glastaket på väggen','115 × 225'); se_=hit('Balk över SP1, glastaket på egna','165 × 225'); ny=hit('Under glastakets nock: ny balk','90 × 225'); gav=hit('Under glastakets nock: gavelns')
MURH=(1.9,2.2)
P_=dict(l=16950,tim=720)     # glulam per m3 from the shop price for 115 x 315, joiner per hour: both from the budget
V=lambda b,h_,m:b*h_*m*P_['l']
KOST={1:2*1.3*358+8*90+6*720, 2:V(.05,.225,3.1)+V(.115,.18,5.1)+4*2.1*240+4*250+1000+10*720-6834/2, 4:V(.115,.165,6.3)+V(.165,.165,6.6)-3427+V(.09,.165,4*5.9)+4*720, 5:40*25+8*80+300+4*720, 6:4*700+4*720, 8:500+4*720, 9:4.6*400+800}
rund=lambda x:int(round(x/1000)*1000)
KR=lambda n:f'ca {rund(KOST[n]):,} kr'.replace(',',' ')
KOST={1:6017,2:8425,3:64827,4:9939,5:4870,6:5680,8:3393,9:2724}     # difference between the budget rows before and after this review (index/budget)
SUM=sum(KOST.values()); SUM=int(round(SUM/1000)*1000); FORE,EFTER='6,81','6,94'
FYND=[
 (1,ROD_,'Nockbalken i vinterträdgården',f'Balken lägger {nr(gn["Rk"]/10)} ton på varje gavel, mitt över pardörren. Där fanns ingen stolpe. Gavelns tunna takbalk hade belastats till {pc(gav["u"])}.',f'Ny balk 90 × 225 över mittfacket i båda gavlarna, på två stolpar 90 × 90. Balken belastas till {pc(ny["u"])}.',KR(1)),
 (2,ROD_,'Öppningen i lilla huset, 2,7 m',f'Balken 115 × 225 bar tak, loft och halva glastaket. Den hade belastats till {pc(sp["u"])} och böjt {round(sp["w"])} mm. Ett skjutparti tål bara några få.',f'Glastaket har en egen balk och fyra stolpar längs lilla huset. Balken över öppningen är 165 × 225 på två nya plintar: {pc(se_["u"])} och {round(se_["w"])} mm.',KR(2)),
 (3,ROD_,'Stödmuren i sydost','Ritningen sa 0,3–1,5 m. Höjddata ger upp till 2 m i hörnet. En staplad stenmur räcker till ungefär 1 m.',f'Två stenmurar, högst 1,0 m var. Den övre trycker på den nedre, som inte klarar det ensam. Därför binds jorden bakom ihop med geonät. Behövs inte där berget står fast.',KR(3)),
 (4,GUL,'Väggen vid trappan','Väggen går 5,9 m från platta till tak utan stöd av bjälklaget. Vanliga reglar 45 × 170 böjer 37 mm i hård vind.','Hela limträstolpar: tre 90 × 165 vid fönstret och en 165 × 165 under nockbalken.',KR(4)),
 (5,GUL,'Vind i nya huset',f'Sovrummen saknar innertak som håller ihop huset. Gavlarnas skivor hade belastats till ca {round(R["vind_gavel_d"]/R["kap_vast"]*100)} % med vanlig spikning.','Korsade stålband under råsponten. Tätare spik, 75 mm, i gavlarnas OSB.',KR(5)),
 (6,GUL,'Vind i vinterträdgården','Glas kan inte räknas som stomme. Inget höll emot när vinden trycker på glasgavlarna.','Dragstag av stål i de två yttersta takfacken, på båda takfallen.',KR(6)),
 (7,GUL,'Takglaset',f'Snön driver ihop mot nya huset: {nr(R["topp"])} kN/m² vid väggen, mot {nr(R["bas"])} på ett vanligt tak. Ett standardglas för uterum är sällan räknat för det.',('Snölasten står på ritning A-06, så att den kommer med i offerten. Leverantören räknar glaset.' if UTAN else 'Snölasten står nu på ritning A-06 och i budgeten, så att den kommer med i offertförfrågan. Leverantören räknar glaset.'),'Högsta priset höjt'),
 (8,GUL,'Snörasskydden','De ska hålla emot ca 3,3 kN per meter tak. Det klarar inte bärläkten ensam.','De skruvas i takbjälkarna eller i kortlingar mellan dem.',KR(8)),
 (9,GUL,'Plattornas kanter',f'Trycket blir {R["grund"]["norr"]["tryck"]} kPa under norra väggen och ca {R["punkt"]["summa"]} under nockstolparna. Mjuk cellplast trycks ihop.','Hårdare cellplast (S200) under kanterna och mer armering under stolparna.',KR(9)),
 (10,BL,'Berg och jord under nya huset','Marken faller 1,9 m under huset. Ena hörnet hamnar i schakt, det andra på fyllning. Delvis berg och delvis jord ger sprickor.','Provgropar i alla fyra hörn, utsatta på A-12. Lika bädd av packad makadam under hela plattan.','Provgropar finns i budgeten'),
 (11,BL,'Loftets golv i lilla huset','Bjälkarna är okända. 45 × 145 som går fritt 5,2 m klarar inte ett loft. Köksväggarna som ska rivas kan bära dem i dag.','Öppna och mät. Troligen en bärlina 90 × 225 med en stolpe i mitten.','ca 16 000 kr om det behövs, inte i budgeten'),
 (12,BL,'Lilla husets tak, vägg och plintar',f'Snö samlas i dalen mellan taken. Glastakets egna stolpar gör att lasten på södra väggen stannar på {round(R["vagg_eget"])} kN per meter, mot {round(R["vagg_ritat"])} annars. I dag är den {round(R["vagg_nu"])}.','Mät takbjälkar och plintar. En glidande skarv mot glastaket är ritad, så att husen kan röra sig.','Avgörs på plats')]
def a_res():
    a=Ark('K-01','Resultat','–','Förgranskning av bärningen, från tak till grund')
    a.text(15,276,'Huset går att bygga, och förstärkningarna är nu inritade',6,'B')
    if UTAN: y=a.para(15,268.5,'Granskningen gav tolv punkter. Nio är införda i ritningarna och 3D-modellen. Tre går inte att bedöma förrän någon har mätt på plats. Konstruktören räknar om allt innan något beställs.',300,2.9,lh=1.5)
    else: y=a.para(15,268.5,f'Granskningen gav tolv punkter. Nio är införda i ritningarna, 3D-modellen och budgeten. Tre går inte att bedöma förrän någon har mätt på plats. De införda punkterna kostar ca {SUM:,} kr, och stödmurarna är den stora delen. Med påslag för småsaker och oförutsett går budgeten från {FORE} till {EFTER} miljoner kronor. Konstruktören räknar om allt innan något beställs.'.replace(f'{SUM:,}',f'{SUM:,}'.replace(',',' ')),300,2.9,lh=1.5)
    X=(15,78,188,315) if UTAN else (15,78,180,277); y=246; [a.text(x,y,t,2.5,'S',c=GRA) for x,t in zip((X[0]+7.5,X[1],X[2],X[3]+30),('Del','Vad granskningen visade','Så är det ritat nu',''))]; UTAN or a.text(X[3],y,'Mer i budgeten',2.5,'S',c=GRA); y-=2; a.line((15,y),(315,y),w=.35)
    namn_={ROD_:'Ändrat',GUL:'Förstärkt',BL:'Går inte att bedöma än'}; sist=None
    for n,c,d,f,s,k in FYND:
        if c!=sist: y-=7.4; a.text(15,y+.4,namn_[c],3.3,'B',c=c); y-=1.8; sist=c
        k='' if UTAN else k
        yt=y-4.6; ring(a,17.9,yt+.7,n,c); y0=a.para(X[0]+7.5,yt,d,X[1]-X[0]-11,2.8,'S',lh=1.32); y1=a.para(X[1],yt,f,X[2]-X[1]-5,2.65,lh=1.38); y2=a.para(X[2],yt,s,X[3]-X[2]-5,2.65,lh=1.38); y3=a.para(X[3],yt,k,37,2.65,'S',lh=1.38); y=min(y0,y1,y2,y3,yt-5.2)+1.6; a.line((15,y),(315,y),w=.09,c=LJUS)
    # right column: what holds, as bars
    x=325; a.text(x,246,'Det här håller',3.3,'B',c=GR); yy=241; yy=a.para(x,yy,'Hur stor del av styrkan som används. Under 100 % håller.',80,2.4,c=GRA)-1.5
    G_=[('Nockbalk, 165 × 495',hit('Nockbalk')),('Takbjälkar, 45 × 220',hit('Takbjälkar')),('Golvbjälkar, 45 × 245',hit('Golvbjälke, spann 4.95')),('Bärlina mot hallen, 115 × 315',hit('Bärlina i 06')),('Runt trapphålet, två 45 × 245',hit('Avväxling')),('Över stora fönstret, två 45 × 220',hit('Balk över F01')),('Stolpe i västra gaveln',hit('Stolpe i västra')),('Glastakets balkar, 78 × 180',hit('Glastakets balkar')),('Glastakets nockbalk, 115 × 360',gn),('Balkar i glasgavlarna, 90 × 225',ny),('Glastakets egen balk, 115 × 180',R['egen']),('Över öppningen till köket, 165 × 225',se_),('Över köksfönstret, två 45 × 195',hit('Balk över köksf')),('Förhallens tak, 45 × 170',hit('Förhallens'))]
    for t,i in G_:
        a.text(x,yy,t,2.6); a.text(x+79,yy,pc(i['u']),2.6,'S','r'); a.rect(x,yy-3.3,79,1.7,None,fill=SVAG); a.rect(x,yy-3.3,79*i['u'],1.7,None,fill=GR); yy-=7.9
    yy-=1.6; a.text(x,yy,'Så känns det',3.3,'B',c=GR); yy-=5.4
    yy=a.para(x,yy,f'**Golvet** i sovrummen sviktar {nr(R["svikt"])} mm när en person på 100 kg kliver på det. Gränsen brukar sättas vid 1,5.',80,2.6)-1.2; yy=a.para(x,yy,f'**Nockbalken** böjer ned {round(hit("Nockbalk")["w"])} mm på 8 m vid full snö. Beställ den med ca 10 mm överhöjning. Den väger ca 300 kg, så kranen behövs.',80,2.6)-3
    a.text(x,yy,'Förutsättning',3.3,'B'); yy-=5.4; yy=a.para(x,yy,f'Snö på mark {nr(L_["S"])} kN/m². Det är värdet i den äldre kartan. Boverkets nya karta är inte kontrollerad. Ändringarna behövs även med 1,5. Med 2,5 håller allt i listan ovan.',80,2.6)-1.2
    yy=a.para(x,yy,('Ritningen visar väggreglar 45 × 170. Konstruktören avgör om det blir 170 eller 195.' if UTAN else 'Budgeten räknar med väggreglar 45 × 195, ritningen med 45 × 170. Konstruktören väljer.'),80,2.6)
    return a
def snoprofil(v,P,f,s=.32,c=SNO):
    """P = [(u,z)] roof line, f(u) = snow load; drawn as a layer on the roof, s metres per kN/m2."""
    uu=np.linspace(P[0][0],P[-1][0],60); z=np.interp(uu,[p_[0] for p_ in P],[p_[1] for p_ in P]); top=[(u,zz+f(u)*s) for u,zz in zip(uu,z)]; v.poly([(u,zz) for u,zz in zip(uu,z)]+top[::-1],.13,BL,c,lay='SNOLAST',alpha=.75)
def last(v,u,z0,z1,t,c=TR,w=1.1,text=True,dx=1.6,a='l',dy=0):
    X,Y0,Y1=v.X(u),v.Y(z0),v.Y(z1); v.a.line((X,Y0),(X,Y1+2.2),w=w,c=c); v.a.poly([(X,Y1),(X-1.5,Y1+2.8),(X+1.5,Y1+2.8)],None,fill=c)
    if t: v.a.text(X+(dx if a=='l' else -dx),Y1+.6+dy,t,2.3,'S',a,c=INK,halo=True)
def a_vag():
    a=Ark('K-02','Lasternas väg','1:75','Längdsektion med snö och laster ner till marken'); a.rubrik(15,279,'Så går lasterna från tak till grund','1:75, samma snitt som sektion A–A. Pilarna visar last per meter vägg, snö och egentyngd, utan säkerhetsfaktorer. Förhallens snö är inte ritad.')
    k=1000/75; x0=26; u0=-7.95; X=lambda u:x0+(u-u0)*k; Y0=128
    v=sekt(a,X(-4.95),Y0,75,'x',6.6,-4.95,13.0,-1.2,7.9,namn='Lastväg'); v2=sekt(a,X(u0),Y0,75,'x',4.5,u0,-4.951,-1.2,7.9,namn='Lastväg förhall'); v.rect(u0,13.2,-1.19,G,w=None,fill=VIT)
    platta(v,5.54,12.26); platta(v,.02,5.48,True,True); platta(v,-7.66,-5.55,False,True); [v.rect(-x-.17,-x+.17,-1.1,-.25,w=.18,fill=GAF,lay='GRUND') for x in (.25,2.75,5.25)]
    ML,_=mur.snitt(v,6.6); marklinje(v,[[(12.36,GS),(13.6,GS)],[(u0,G),(-7.8,G)]]+ML); bef_mark(v,'x',6.6,(u0,16.6)); nockbalk(v,8.9)
    T32,T40,T15=(math.tan(math.radians(q)) for q in (32,40,15)); S=L_['S']; ls,topp,bas=R['ls'],R['topp'],R['bas']; mv=R['mv']*S; m40=R['gamla']['mu40']*S
    dr=lambda d:max(bas,topp-(topp-bas)*d/ls); da=lambda d:max(bas,mv-(mv-bas)*(5.5-d)/2.75) if d>2.75 else bas
    snoprofil(v,[(5.12,5.05),(8.9,7.43),(12.68,5.05)],lambda u:1.6); snoprofil(v,[(0.0,2.47),(2.75,3.21),(5.5,2.47)],lambda u:max(dr(5.5-u),da(5.5-u))); snoprofil(v,[(-2.75,4.86),(0.0,2.55)],lambda u:m40+(mv-m40)*(u+2.75)/2.75); snoprofil(v,[(-5.5,2.55),(-2.75,4.86)],lambda u:m40)
    for u,z,t,al,dx,dy in ((8.9,8.02,'1,6 kN/m²','c',0,2.0),(5.36,4.12,nr(topp),'r',0,1),(2.9,4.28,nr(dr(2.75)),'c',0,1.0),(.25,3.62,nr(mv),'c',2,1.5),(-4.5,3.95,nr(m40),'r',-1,1.5)): v.a.text(v.X(u)+dx,v.Y(z)+dy,t,2.5,'S',al,c=BL,halo=True)
    gr=R['grund']; tot=lambda n:round(gr[n]['g']+gr[n]['q'])
    zt=-.42; last(v,5.65,2.3,zt,None); last(v,12.15,4.6,zt,None); last(v,.085,2.3,-.95,None); last(v,-5.415,2.3,-.95,None); last(v,8.9,6.7,-.42,None,c=ROD_,w=1.5)
    for u,t,c,al,dx in ((5.65,f'{tot("norr")} kN/m',INK,'c',4),(12.15,f'{tot("soder")} kN/m',INK,'c',0),(.085,f'{round(R["vagg_eget"])} kN/m',INK,'c',-2),(-5.415,f'{round(4.46+m40*3.3)} kN/m',INK,'c',0),(8.9,f'{round(hit("Nockbalk")["Rk"])} kN i var gavel',ROD_,'c',2)): v.a.text(v.X(u)+dx,v.Y(-1.62),t,2.7,'B',al,c=c)
    v.a.text(v.X(8.9)+2,v.Y(-1.62)-3.6,'står i gavlarna, inte i rummet',2.1,'R','c',c=GRA); v.a.text(v.X(.085)-2,v.Y(-1.62)-3.6,f'i dag {round(R["vagg_nu"])}',2.1,'R','c',c=GRA)
    ringv(v,2.75,2.42,1,ROD_); ringv(v,-.55,2.1,2,ROD_); ringv(v,14.05,-.95,3,ROD_,dx=1); v.text(15.4,-1.0,'Två stenmurar',2.3,'S',c=ROD_); ringv(v,9.75,6.05,5,GUL); ringv(v,3.75,2.62,6,GUL); ringv(v,4.45,4.55,7,GUL); ringv(v,5.05,5.75,8,GUL); ringv(v,6.35,-.95,9,GUL,dy=1); ringv(v,10.6,-.95,10,BL,dy=1); ringv(v,-3.6,2.12,11,BL); ringv(v,-1.55,3.55,12,BL)
    for u,z,t in ((-6.6,1.2,'Förhall'),(-2.9,1.2,'Lilla huset'),(2.75,1.2,'Vinterträdgård'),(7.5,1.2,'Nya huset')): v.text(u,z,t,2.7,'B',halo=True)
    for u,z,t in ((13.2,7.45,'+7,45'),(13.2,5.05,'+5,05'),(13.2,2.88,'+2,88')): v.niva(u,z,t)
    # explanations in columns
    K=[('Nya huset','Takets snö går till hälften ner i långväggarna och till hälften upp i nockbalken. Nockbalken lämnar 38 kN, nästan fyra ton, i varje gavel. Golvet uppe bärs av gavlarna och bärlinan mot hallen. Inget av detta trycker ut väggarna.'),
       ('Vinterträdgården','Nya huset är 2,6 m högre, så vinden lägger snö på glastaket. Lasten är störst vid väggen och avtar bortåt. Hälften av taket hänger på husen, resten på nockbalken. Den lämnar 26 kN i varje glasgavel, där en egen balk och två stolpar tar emot.'),
       ('Lilla huset',f'Mellan taken bildas en dal som samlar snö. Om glastaket fästes i den gamla väggen skulle lasten där öka från {round(R["vagg_nu"])} till {round(R["vagg_ritat"])} kN per meter. Nu har glastaket egna stolpar, och då stannar den på {round(R["vagg_eget"])}. Plintarna under är okända.'),
       ('Marken',f'Trycket under plattans kanter blir 33–{R["grund"]["norr"]["tryck"]} kPa, och ca {R["punkt"]["summa"]} under nockstolparna. Packad makadam på berg eller fast jord klarar det. Problemet är inte tyngden utan att marken kan ge efter olika mycket.')]
    for i,(r,t) in enumerate(K): x=15+i*98.5; a.text(x,95,r,3.4,'B'); a.para(x,89,t,90,2.8,lh=1.46)
    fx=15; fy=38; a.rect(fx,fy-.4,8.5,2.9,.13,BL,SNO); a.text(fx+10.5,fy,'Snölast, ritad i skala: 1 kN/m² är 0,32 m hög',2.3); a.line((fx+92,fy+2.6),(fx+92,fy+.6),w=1.1,c=TR); a.poly([(fx+92,fy-1),(fx+90.6,fy+1.4),(fx+93.4,fy+1.4)],None,fill=TR); a.text(fx+95.5,fy,'Last i väggen',2.3); a.line((fx+126,fy+2.6),(fx+126,fy+.6),w=1.5,c=ROD_); a.poly([(fx+126,fy-1),(fx+124.5,fy+1.6),(fx+127.5,fy+1.6)],None,fill=ROD_); a.text(fx+129.5,fy,'Punktlast',2.3); a.line((fx+152,fy+1),(fx+161,fy+1),w=.25,c=ROD,dash='streck'); a.text(fx+163.5,fy,'Dagens mark',2.3); ring(a,fx+192,fy+.9,1,INK,2.4); a.text(fx+196.5,fy,'Punkt i listan på K-01',2.3); skalstock(a,300,36,75,[0,1,2,3,4,5]); return a
def a_plan():
    a=Ark('K-03','Stomplan','1:100','Bärande väggar, balkar och stolpar'); a.rubrik(15,279,'Entréplan och grund','1:100. Fyllda väggar bär. Siffror i kN är punktlaster, utan säkerhetsfaktorer.')
    v=Vy(a,50,60,100,0,-12.3,'Stomplan entréplan')
    v.rect(.84,9.36,-12.26,-5.54,w=.18,fill='#f3f4f2',dash='streck',lay='GRUND'); v.rect(3.63,8.77,-5.48,-.02,w=.18,fill='#f3f4f2',dash='streck',lay='GRUND'); v.rect(2.96,6.04,5.55,7.66,w=.18,fill='#f3f4f2',dash='streck',lay='GRUND')
    v.geom(h.NY_E,.3,INK,NYF); v.geom(h.FO_E,.25,INK,NYF); v.geom(h.GA_E,.25,INK,GAF,lay='VAGG_BEF'); v.geom(h.GA_I,.18,GRA,'#e8eae8',lay='VAGG_BEF'); bar=B(5.95,-12,6.05,-9.65); v.geom(bar,.3,INK,NYF); v.geom(h.IV_E.difference(bar),.18,GRA,'#e8eae8')
    for q in (B(6.42,4.45,6.52,5.33),) : pass
    [v.geom(q,.18,ROD,None,dash='riv',lay='RIVS') for q in (B(5.70,3.25,5.80,5.33),B(5.80,3.25,7.68,3.35))]
    bk=dict(w=1.0,lay='BALK'); v.line((6.0,-9.65),(6.0,-5.8),c=GR,**bk); v.line((8.15,-9.3),(8.15,-6.7),c=GR,**bk)
    st=lambda x,y,c,b=.17:v.rect(x-b/2,x+b/2,y-b/2,y+b/2,w=.18,c=c,fill=c,lay='STOLPE')
    for x in (.95,9.25): st(x,-8.9,GUL if x>5 else GR,.2)
    for y in (-9.7,-5.72): st(6.0,y,GR)
    st(8.15,-6.7,GR,.13)
    for x in (3.7,8.7):
        for y in h.VYS: st(x,y,ROD_ if -3.4<y<-2.1 else GRA,.13)
        v.line((x,-3.291),(x,-2.209),c=ROD_,**bk)
    for x in (3.7,4.72,7.78,8.7): st(x,-.09,ROD_,.13)
    v.line((3.7,-.09),(8.7,-.09),c=ROD_,**bk); v.line((4.8,.085),(7.7,.085),c=ROD_,w=1.4,lay='BALK'); st(4.8,.085,ROD_,.15); st(7.7,.085,ROD_,.15)
    [st(9.25,y,GUL,.13) for y in (-8.62,-7.38,-6.6,-9.6) if y not in (-8.62,)]
    v.line((6.2,5.415),(7.52,5.415),c=GR,**bk); v.line((2.25,-12.15),(4.35,-12.15),c=GR,**bk)
    [v.line(*l_,w=1.4,c=ROD_,lay='STODMUR') for l_ in (mur.NEDRE,mur.OVRE)]; v.text(1.6,-14.35,'Två stenmurar, 1,0 m var',2.2,'S',c=ROD_,halo=True)
    for x0,x1,y,t in ((1.25,5.8,-10.9,'45 × 245 cc 400'),(6.2,8.0,-9.15,'')): v.line((x0,y),(x1,y),w=.25,c=GRA,lay='BJALKAR'); [v.line((x+s*.16,y+.09),(x,y),(x+s*.16,y-.09),w=.25,c=GRA,lay='BJALKAR') for x,s in ((x0,1),(x1,-1))]; v.text((x0+x1)/2,y,t,2.1,c=GRA,dy=1.1) if t else None
    v.text(3.5,-10.9,'golvbjälkar uppe',2.1,c=GRA,dy=-3.2)
    g=R['grund']; tot=lambda n:round(g[n]['g']+g[n]['q'])
    v.text(2.2,-6.15,f'{tot("norr")} kN/m',2.3,'S'); v.text(5.0,-11.75,f'{tot("soder")} kN/m',2.3,'S'); v.a.text(v.X(1.3),v.Y(-7.9),f'{tot("gavel")} kN/m',2.3,'S','l'); 
    nk=round(hit('Nockbalk')['Rk']); v.pil((.95,-8.9),f'{nk} kN\nNockstolpe',(-.55,-8.9),2.3,'r'); v.pil((9.25,-8.9),f'{nk} kN\nNockstolpe 165 × 165',(11.1,-9.3),2.3); v.pil((9.25,-6.6),'Limträstolpar 90 × 165,\nfrån platta till tak',(11.1,-5.4),2.3)
    v.pil((3.7,-2.21),f'{round(gn["Rk"]/2)} kN i varje\nmittstolpe',(2.3,-2.0),2.3,'r'); v.pil((6.0,-7.4),'Bärlina\n115 × 315',(4.9,-7.2),2.3,'r'); v.pil((3.7,-.09),'Egna stolpar\nför glastaket',(2.3,-.55),2.3,'r'); v.pil((7.7,.085),f'{round(se_["Rk"])} kN på ny plint\nBalk 165 × 225',(9.9,.75),2.3); v.pil((6.9,3.3),'Bär köksväggarna\nloftet?',(9.9,3.6),2.3)
    for x,y,n,c in ((3.15,-2.95,1,ROD_),(6.25,.62,2,ROD_),(9.9,-12.95,3,ROD_),(9.75,-7.75,4,GUL),(1.45,-11.55,9,GUL),(7.6,-11.1,10,BL),(4.4,2.6,11,BL),(8.2,1.3,12,BL)): ringv(v,x,y,n,c)
    a.rubrik(214,279,'Övre plan och tak','1:100. Nockbalkar, takbjälkar och vindkryss.'); w=Vy(a,222,49,100,0,-12.3,'Stomplan tak')
    w.geom(h.NY_O,.3,INK,NYF); w.geom(h.IV_O,.13,GRA,'#e8eae8'); w.geom(h.GA_L,.25,INK,GAF,lay='VAGG_BEF'); w.geom(h.FO_E,.25,INK,NYF)
    for x in np.arange(1.25,9.2,.6): w.line((x,-12.55),(x,-5.25),w=.13,c=GRA,lay='TAKBJALKE')
    for x in (.95,9.25): w.rect(x-.1,x+.1,-9.0,-8.8,w=.18,c=GR,fill=GR,lay='STOLPE')
    w.line((.9,-8.9),(9.3,-8.9),w=1.8,c=GR,lay='BALK')
    [w.rect(*q0,*q1,w=.25,c=BL,fill=SNO,lay='TAKFONSTER') for _,_,q0,q1,_,_ in h.TAKF]
    for y0,y1,xx in ((-12.15,-9.0,((1.0,5.05),(5.15,9.2))),(-8.8,-5.65,((3.0,5.95),(6.75,9.2)))):
        for xa,xb in xx: w.line((xa,y0),(xb,y1),w=.5,c=GUL,lay='VINDKRYSS'); w.line((xa,y1),(xb,y0),w=.5,c=GUL,lay='VINDKRYSS')
    w.rect(3.66,8.74,-5.48,-.02,w=.18,lay='TAK'); [w.line((x,-5.48),(x,-.02),w=.25,c=GR,lay='BALK') for x in h.VXS]; w.line((3.66,-2.75),(8.74,-2.75),w=1.4,c=GR,lay='BALK')
    for xa,xb in ((3.7,4.7),(7.7,8.7)):
        for y0,y1 in ((-5.4,-2.8),(-2.7,-.1)): w.line((xa,y0),(xb,y1),w=.5,c=GUL,lay='DRAGSTAG'); w.line((xa,y1),(xb,y0),w=.5,c=GUL,lay='DRAGSTAG')
    [w.rect(x-.09,x+.09,-2.84,-2.66,w=.18,c=ROD_,fill=ROD_,lay='STOLPE') for x in (3.7,8.7)]; w.line((3.7,-.09),(8.7,-.09),w=1.0,c=ROD_,lay='BALK')
    w.line((0,2.75),(8.9,2.75),w=.25,c=GRA,dash='punkt',lay='NOCK'); w.line((4.5,5.5),(4.5,7.7),w=.25,c=GRA,dash='punkt',lay='NOCK')
    w.text(4.45,1.45,'Tak och loft: okänd stomme',2.4,'S',halo=True); w.text(4.45,1.45,'mät innan något bestäms',2.1,c=GRA,halo=True,dy=-3.3)
    w.pil((2.2,-8.9),'Nockbalk 165 × 495,\n8 m fri spännvidd',(-.35,-7.0),2.3,'r'); w.pil((1.25,-10.7),'Takbjälkar 45 × 220\ncc 600',(-.35,-11.0),2.3,'r'); w.pil((9.0,-11.99),'Korsade stålband\nunder råsponten',(10.0,-11.2),2.3); w.pil((8.7,-2.75),f'{round(gn["Rk"])} kN\nNy balk 90 × 225',(10.0,-2.5),2.3); w.pil((4.2,-1.4),'Dragstag\ni två fack',(2.6,-1.3),2.3,'r')
    for x,y,n,c in ((9.25,-3.35,1,ROD_),(9.4,-.09,2,ROD_),(7.2,-10.9,5,GUL),(6.7,-1.35,6,GUL),(5.7,-4.3,7,GUL),(1.6,-5.05,8,GUL),(1.5,4.2,12,BL)): ringv(w,x,y,n,c)
    fx=345; fy=262; a.text(fx,fy+4.5,'Förklaringar',2.8,'S')
    for i,(c,t,k_) in enumerate(((GR,'Håller, oförändrad','b'),(GUL,'Förstärkt','b'),(ROD_,'Ny eller ändrad','b'),(GRA,'Stolpe enligt A-06','s'),(ROD,'Vägg som ska rivas','r'))):
        yy=fy-1.5-i*5; (a.line((fx,yy+.8),(fx+8.5,yy+.8),w=1.2,c=c) if k_=='b' else a.rect(fx+3,yy-.4,2.4,2.4,.18,c,c) if k_=='s' else a.rect(fx,yy-.4,8.5,2.4,.18,c,None,'riv')); a.text(fx+11,yy,t,2.35)
    a.para(fx,fy-29,'Ringarna är punkterna på K-01.',60,2.2,c=GRA)
    skalstock(a,350,42,100,[0,1,2,3,4,5]); norr(a,25,258,6,NV); return a
def a_und():
    a=Ark('K-04','Underlag till konstruktören','–','Laster, frågor och det som ska mätas på plats'); x=15; a.text(x,277,'Laster i beräkningen',3.4,'B')
    q=lambda v,d=1:nr(v,d); s1=R['glas']
    y=a.tabell(x,274,[('Last',62,'l'),('Värde',37,'l'),('Bygger på',88,'l')],[('Snö på mark','2,0 kN/m²','Äldre kartan. Kontrollera mot figur 4:2 i BFS 2024:6'),('Snö på nya husets tak','1,6 kN/m²','32° med snörasskydd, formfaktor 0,8'),('Snö på glastaket, vid nya huset',q(R['topp'])+' kN/m²',f'Drivande snö, formfaktor {q(R["mw"],2)}, avtar på {q(R["ls"])} m'),('Snö på glastaket, medel',f'{q(s1["soder_medel"])} och {q(s1["norr_medel"])} kN/m²','Södra och norra halvan. Snödal mot lilla husets tak'),('Vind',q(L_['qp'],2)+' kN/m²','24 m/s, öppen terräng (typ II), 7,5 m höjd'),('Nyttig last, golv och loft','2,0 kN/m²','Bostadsrum. Vindsutrymme får räknas med 1,0'),('Tak nya huset',q(R['gt'],2)+' kN/m²','Tegel, råspont, bjälkar, isolering, gips'),('Bjälklag',q(.75,2)+' + 0,30 kN/m²','Golv, spånskiva, bjälkar, gips. 0,30 för innerväggar'),('Glastak','0,60 kN/m²','Isolerglas, profiler och balkar')],2.65,6.1)
    y-=1.5; y=a.para(x,y-3,'Regler: Boverkets föreskrifter BFS 2024:6, säkerhetsklass 2. Trä enligt Eurokod 5, klimatklass 1, lasttid medel för snö och kort för vind. Virke C24, limträ GL30c.',187,2.6)-6
    a.text(x,y,'Räknade delar',3.4,'B'); r=[]
    D=[('Takbjälkar cc 600',hit('Takbjälkar')),('Nockbalk',hit('Nockbalk')),('Golvbjälkar cc 400',hit('Golvbjälke, spann 4.95')),('Bärlina mot hallen',hit('Bärlina i 06')),('Avväxling vid trapphål',hit('Avväxling')),('Balk över F01',hit('Balk över F01')),('Glastakets balkar cc 1 000',hit('Glastakets balkar')),('Glastakets nockbalk',gn),('Balkar i glasgavlarna',ny),('Över SP1, 165 × 225',se_),('Glastakets egen balk',R['egen']),('Över köksfönstret BF3',hit('Balk över köksf')),('Loftbjälke, om 45 × 145 cc 600',hit('Loftbjälke 45 × 145 cc 600, spann 5,2 m, nyttig last 1.0')),('Förhallens takbjälkar',hit('Förhallens'))]
    y=a.tabell(x,y-1.5,[('Del',62,'l'),('Mått',23,'l'),('Spann m',17,'r'),('Last kN/m',19,'r'),('Moment kNm',22,'r'),('Böjning',16,'r'),('Skjuv',14,'r'),('Ned mm',14,'r')],[(t,i['dim'],q(i['L'],2) if 'L' in i else '1,10',q(i['qd'],1) if 'qd' in i else 'punkt',q(i['M']),pc(i['u']),pc(i['uv']),q(i['w'],0) if 'w' in i else '–') for t,i in D],2.6,5.9)
    y=a.para(x,y-4.2,'Last och moment är med säkerhetsfaktorer. Nedböjningen är för full last utan krypning. Loftets last i tabellen är 1,0 kN/m².',187,2.4,c=GRA)
    x=212; a.text(x,277,'Frågor till konstruktören',3.4,'B'); y=270.5
    for i,t in enumerate(['Stämmer snö- och vindlasten mot kartorna i BFS 2024:6?','Glastaket står på egna stolpar mot lilla huset och hänger i nya husets vägg. Räcker 35 mm glipa och en glidande skarv mot det gamla?','Räcker balken 90 × 225 och stolparna 90 × 90 under glastakets nock?','Räcker 165 × 225 i limträ över SP1, eller är en stålbalk bättre? Skjutpartiets leverantör anger hur mycket den får böja.','Räcker limträstolparna i väggen vid trappan, där bjälklaget inte ger stöd? Fönstret F03 sitter mitt i bjälklagets höjd.','Räcker stålband i taket och OSB i gavlarna mot vind, eller behövs skivor på taket?','Hur grundläggs plattan om den hamnar på både berg och fyllning? Hur djupt måste berget tas bort?',f'Håller två stenmurar med geonät i sydost, eller är vinkelstöd i betong bättre? Överslag för 1,6 m nät: glidning {nr(sm["armerad"]["glid"],2)}, vältning {nr(sm["armerad"]["valt"],2)}. Den nedre muren ensam: {nr(sm["nedre_ensam"]["glid"],2)}. Över 1 håller. Fyllningen är räknad som packad morän eller bergkross.','Behöver lilla husets takbjälkar förstärkas för snön i dalen mot glastaket?','Vad krävs för att loftet ska få användas som sovplats?']): y=a.para(x,y,t,96,2.8,punkt=f'{i+1}.',lh=1.42)-1.9
    x2=317; a.text(x2,277,'Mät och kolla på plats först',3.4,'B'); y2=270.5
    for r_,L in (('Lilla huset',['Loftets bjälkar: mått, avstånd, riktning och var de vilar','Köksväggarna: går det bjälkar över dem?','Takbjälkarna: mått, avstånd och hur de möts i nocken','Södra väggen: regelverk eller timmer, och vad som ligger över dagens dörr','Plintarna: antal, mått, djup och om de står på berg','Murstocken: bär den något, och går den ner till marken?','Röta och fukt i golv, syll och kring badrummet']),('Tomten',['Provgropar i nya husets fyra hörn, ner till berg eller minst 1,5 m','En grop vid lilla husets södra vägg, för att se plintens djup','En grop där stödmuren blir högst','Jordart, grundvatten och synligt berg']),('Mått',['Lilla husets golvhöjd mot marken på fyra ställen','Avståndet mellan husen, och takfotens höjd'])):
        a.text(x2,y2,r_,3.0,'S'); y2-=5.2
        for t in L: a.rect(x2,y2-.35,2.6,2.6,.18); y2=a.para(x2+5,y2,t,82,2.75,lh=1.38)-1.7
        y2-=3
    y=min(y,y2)-3 if False else y-4; a.text(x,y,'Det här ska konstruktören leverera',3.4,'B'); y-=5.4
    for i,t in enumerate(['Konstruktionsdokumentation enligt BFS 2024:6, 1 kap. 20 §. Kravet gäller åtgärder som behöver lov eller anmälan.','Stomritningar med mått, upplag och beslag, och en armeringsritning för plattorna.','Beskrivning av hur taken stämpas när väggarna öppnas i lilla huset.','Kontrollpunkter till kontrollplanen, och en genomgång av provgroparna på plats.']): y=a.para(x,y,t,96,2.8,punkt='–',lh=1.42)-1.7
    y-=3; a.text(x,y,'Så vill vi ha offerten' if UTAN else 'Be om fast pris från två eller tre',3.4,'B'); y-=5.4; y=a.para(x,y,'Lämna gärna pris i två steg: först platsbesök och grund, sedan resten. Underlaget är K-01 till K-04 och ritningarna A-00 till A-19.' if UTAN else 'Skicka K-01 till K-04 och ritningarna A-00 till A-19. Budgeten har 49 000 kr för konstruktören, med spannet 22 000–89 000 kr. Be om pris i två steg: först platsbesök och grund, sedan resten.',96,2.8,lh=1.45)
    return a
if __name__=='__main__':
    os.makedirs(HIT+'/ut',exist_ok=True); L=[a_res(),a_vag(),a_plan(),a_und()]; fil=HIT+'/ut/Konstruktorsunderlag_Dalstigen_17'+('_utan_priser' if UTAN else '')+'.pdf'
    c=canvas.Canvas(fil,pageCompression=1); c.setTitle('Dalstigen 17 – förgranskning av bärningen, underlag till konstruktör'); c.setAuthor(''); c.setSubject('Överby 6:21, Vaxholm')
    for i,a in enumerate(L): stamp(a,(i+1,len(L))); c.bookmarkPage(a.nr); c.addOutlineEntry(f'{a.nr}  {a.titel}',a.nr,0); a.pdf(c)
    c.save(); print('summa',SUM,{k:round(v) for k,v in KOST.items()}); [print(k) for a in L for k in krockar(a)]
    subprocess.run(f'rm -f {HIT}/ut/{K_}-*.png; pdftoppm -r 120 -png {fil} {HIT}/ut/{K_}',shell=True)
