# oversikt_bygg.py : four A4 pages for a first talk with a builder. No prices. Everything comes from the drawings and the quantity list.
import os, sys; S='/tmp/claude-0/s/708776666246/scratchpad'; os.chdir(S+'/ritning'); sys.path.insert(0,S+'/ritning'); sys.argv=['x']
import rit; from rit import *; import hus as h, plan as p, mur, sekt as sk, ark_ovr, ark_plan
from sekt import *; from ark_ovr import namn; from PIL import Image
GR='#3f6b52'; X0,X1=15,195; B_=X1-X0; DAT='2 januari 2027'
class A4(Ark): pass
def fot(a,n,N):
    a.line((X0,13.5),(X1,13.5),w=.13,c=LJUS); a.text(X0,9.2,'Dalstigen 17, Resarö. Översikt för byggare, '+DAT,2.3,c=GRA); a.text(X1,9.2,f'Sida {n} av {N}',2.3,a='r',c=GRA)
def rub(a,y,t,under=None):
    a.text(X0,y,t,6.2,'B')
    return a.para(X0,y-7.2,under,B_,3.05,c=MORK,lh=1.45) if under else y-7
def s1():
    a=A4('1','Översikt','–'); I=Image.open('../slut9/oversikt.jpg').convert('RGB'); w,hh=I.size; ht=104; H_=int(w*ht/210); t=int((hh-H_)*.30)
    a.img(0,297-ht,210,ht,I.crop((0,t,w,t+H_)))
    y=297-ht-13; a.text(X0,y,'Dalstigen 17, Resarö',8.6,'B'); a.text(X0,y-7.4,'Översikt för byggare',4.2,c=MORK)
    y=a.para(X0,y-16,'**Lilla huset** som står där i dag behålls och får nytt kök. Söder om det byggs **ett nytt hus i två plan**. Mellan husen byggs **en uppvärmd vinterträdgård** av limträ och glas. Mot norr ersätts dagens veranda av **en förhall**.',B_,3.5,lh=1.5)-2
    y=a.para(X0,y,'Det här är underlag för ett första samtal. Bärande delar är inte räknade av en konstruktör än, och ingenting är färdigt att beställa efter.',B_,3.1,lh=1.45,c=MORK)-5
    R=[('Fastighet','Överby 6:21, Vaxholm, 2 326 m². Tomten sluttar, och berget ligger troligen nära ytan.'),
       ('Nytt',f'Nytt hus {nr(h.BYA["nya"])} m² i två plan (8,6 × 6,8 m), vinterträdgård {nr(h.BYA["vinter"])} m² och förhall {nr(h.BYA["forhall"])} m², räknat som byggnadsarea.'),
       ('Byggs om',f'Lilla huset, {nr(h.BYA["gamla"])} m²: kök, öppning mot vinterträdgården, lofttrappa och loft.'),
       ('Sammanlagt',f'{nr(sum(h.BYA.values()))} m² byggnadsarea. Detaljplanen tillåter 160 m².'),
       ('Höjd','Nocken 7,45 m över golvet. Byggnadshöjden blir 5,8–6,1 m och planen tillåter 6,0, så marknivån avgör.'),
       ('Byggsätt','Platta på mark med golvvärme. Trästomme som reses på plats, tegeltak och träfasad. Öppet till nock i sovrummen.'),
       ('Läge nu','Ritningar finns, 20 blad i A3 och en CAD-fil. Konstruktör, nybyggnadskarta och bygglov återstår.')]
    a.line((X0,y),(X1,y),w=.35)
    for k,v in R: yt=y-5.3; a.text(X0,yt,k,3.0,'S'); y=a.para(X0+32,yt,v,B_-32,3.0,lh=1.42)+1.9; a.line((X0,y),(X1,y),w=.09,c=LJUS)
    bb=(B_-8)/3; bh=min(bb/1.5,y-6-18)
    for i,n in enumerate(('vintertradgarden','koket','sovrummet-2')):
        I=Image.open(f'../v2/web/bilder/{n}.jpg').convert('RGB'); w,hh=I.size; H_=min(hh,int(w*bh/bb)); t=(hh-H_)//2; a.img(X0+i*(bb+4),y-6-bh,bb,bh,I.crop((0,t,w,t+H_)).resize((900,int(900*bh/bb)),Image.LANCZOS))
    return a
def s2():
    a=A4('2','Planer','–'); rub(a,279,'Planer och snitt','Gamla väggar är ljusgrå och nya är mörka. Mått i millimeter. Mått med * tas på plats.')
    s_=150; yb=102; v=Vy(a,36,yb,s_,.0,-12.3,'entré'); a.text(X0+9,256,'Entréplan',3.6,'B'); a.text(118,256,'Övre plan',3.6,'B')
    p.vinter(v,False); p.ny_entre(v,False); p.gamla(v,False); p.forhall(v,False)
    def nm(v,L,hh=2.15):
        for x,y,t,n in L: v.text(x,y,t,hh,'S',halo=True,dy=.6); v.text(x,y,nr(h.area(n))+' m²',hh*.88,halo=True,dy=-2.2)
    nm(v,[(3.33,-9.3,'Vardagsrum','07'),(6.95,-8.35,'Hall','06'),(7.55,-10.55,'Tvätt, wc','08'),(6.2,-1.9,'Vinterträdgård','05'),(4.5,6.6,'Förhall','01'),(1.5,1.35,'Sovrum','03'),(1.72,4.05,'Bad','04'),(4.15,1.3,'Kök','02')])
    v.matt([.8,9.4],-13.2,av=-12.3); v.matt([-12.3,-5.5,0,5.5,7.7],-1.0,'y',av=0,stj=(2,)); v.matt([-12.3,7.7],-1.8,'y')
    w=Vy(a,118,yb,s_,.0,-12.3,'övre'); p.ny_over(w,False); p.loft(w,False); w.rect(3.66,8.74,-5.48,-.02,w=.18); [w.line((x,-5.48),(x,-.02),w=.09,c=GRA) for x in h.VXS]; w.line((3.66,-2.75),(8.74,-2.75),w=.13); w.text(6.2,-3.9,'Glastak',2.15,'S',halo=True)
    w.poly([(2.66,5.5),(2.66,8.12),(6.34,8.12),(6.34,5.5)],.18); w.line((4.5,5.5),(4.5,8.12),w=.13); w.text(4.5,6.9,'Förhallens tak',2.0,c=GRA,halo=True)
    nm(w,[(2.6,-6.9,'Sovrum 1','12'),(6.3,-7.5,'Sovrum 2','13'),(2.3,-11.1,'Sovrum 3','14'),(7.75,-11.35,'Dusch','15'),(6.6,-9.72,'Passage','11'),(6.4,1.9,'Loft','21')]); w.matt([.8,9.4],-13.2,av=-12.3)
    norr(a,187,256,5,ark_plan.NV)
    # long section
    a.text(X0+9,80.5,'Snitt genom alla husen, sett mot öster',3.6,'B')
    q=sekt(a,0,32,s_,'x',6.6,-4.95,13.2,-1.2,7.9,namn='A') if False else None
    k=1000/s_; U=-7.95; xx=lambda u:35+(u-U)*k
    v1=sekt(a,xx(-4.95),30,s_,'x',6.6,-4.95,13.2,-1.2,7.6,namn='A'); sekt(a,xx(-9.3),30,s_,'x',4.5,-9.3,-4.951,-1.2,7.6,namn='B')
    v=v1; v.rect(-9.3,13.2,-1.19,G,w=None,fill=VIT); platta(v,5.54,12.26); platta(v,.02,5.48,True,True); platta(v,-7.66,-5.55,False,True)
    for x in (.25,2.75,5.25): v.rect(-x-.17,-x+.17,-1.1,-.25,w=.18,fill=GAF)
    ML,_=mur.snitt(v,6.6); marklinje(v,[[(12.36,GS),(13.6,GS)],[(-9.3,G),(-7.8,G)]]+ML); bef_mark(v,'x',6.6,(-9.3,15.9)); nockbalk(v,8.9)
    for u,z,t in ((8.0,1.1,'Hall'),(11.1,.55,'Tvätt'),(2.75,1.1,'Vinterträdgård'),(-2.2,1.55,'Kök'),(-6.55,1.55,'Förhall'),(-2.75,2.95,'Loft'),(7.4,4.0,'Sovrum'),(11.1,3.35,'Dusch')): v.text(u,z,t,2.15,'S',halo=True)
    for u,z,t in ((-9.5,7.45,'+7,45 nya husets nock'),(-9.5,4.86,'+4,86 lilla husets nock'),(-9.5,0,'±0,00 golv')): pass
    v.niva(13.5,7.45,'+7,45'); v.niva(13.5,2.88,'+2,88'); v.niva(-9.1,4.86,'+4,86','l'); v.niva(-9.1,0,'±0,00','l')
    a.text(X1,23.6,'Två låga stenmurar',2.15,a='r'); a.line((X0+9,19.6),(X0+17,19.6),w=.25,c=ROD,dash='streck'); a.text(X0+19,18.8,'Dagens mark',2.15,c=MORK)
    return a
def s3():
    a=A4('3','Omfattning','–'); y=rub(a,279,'Det som ska byggas','Mängderna är mätta i 3D-modellen. Ritningarna A-00 till A-19 visar varje del i detalj.')-1
    K=[('Del',33,'l'),('Omfattning',121,'l'),('Ritning',26,'l')]
    R=['Mark och grund',
     ('Schakt','Ca 61 m³ under golven. Hälften är antaget berg. Bakom stödmurarna upp till 84 m³ om allt är jord. Dränering 38 m.','A-02, A-12'),
     ('Stödmurar','Två murar i natursten, 17 och 10,5 m långa och högst 1,0 m höga. 31 m² mur. Nät i jorden där de står bakom varandra.','A-02'),
     ('Plattor','Tre plattor: 58,5 m², 28,3 m² och 7,0 m². 300 mm cellplast, 100 mm betong, golvvärme i alla.','A-12, A-13'),
     ('Ledningar','Vatten, avlopp, el och värme mellan husen, under vinterträdgården.','A-12'),
     'Nya huset',
     ('Väggar','149 m² yttervägg av reglar, med isolering och stående träpanel med locklist. 88 m² innervägg.','A-08, A-13'),
     ('Bjälklag','50 m². Bjälkar 45 × 245 och en bärlina av limträ.','A-13'),
     ('Tak','85 m² lertegel i 32 grader, isolerat och öppet till nock. Nockbalk av limträ, 165 × 495, som går fritt 8 m. Smal takfot utan nedhängande kant. Två takfönster och snörasskydd.','A-12, A-16'),
     ('Fönster, dörrar','12 träfönster med spröjs och treglas, 5 innerdörrar.','A-15'),
     ('Invändigt','71 m² furugolv, 12 m² terrakotta, 114 m² innertak av panel, 50 m² bröstpanel och svängd trappa med 16 steg.','A-14, A-19'),
     ('Våtrum','Duschrum uppe, 4,7 m². Tvätt och wc nere, 6,9 m².','A-18'),
     ('Installationer','Ca 75 elpunkter, golvvärme nere och radiatorer uppe, luftvattenvärmepump och ventilation med värmeåtervinning.','A-19'),
     'Vinterträdgård',
     ('Stomme och glas','Limträ på egna stolpar. 28,9 m² glastak i 15 grader och 27,4 m² glasväggar med en pardörr. Takglaset ska klara snölasten 4,7 kN/m² närmast nya huset.','A-06, A-16'),
     ('Golv och rännor','26,5 m² terrakotta. Plåtrännor med värmekabel mot båda husen, 11 m.','A-06, A-16'),
     'Förhall',
     ('Hela förhallen','Verandan rivs. 5,5 m² med egen grund, 21 m² vägg, 16 m² tegeltak, ytterdörr, fönster och tre steg utanför.','A-05'),
     'Lilla huset',
     ('Ny öppning','2,7 m bred i bärande yttervägg. Limträbalk på två stolpar med nya plintar. Skjutparti i glas.','A-05, A-07'),
     ('Kök','Köksväggarna rivs. 9,1 m skåp med köksö. Bredare fönster mot norr med ny balk.','A-07, A-17'),
     ('Loft och trappa','Fast lofttrappa med 11 steg. Loftet isoleras och panelas, 55 m², och får två halvrunda fönster.','A-05, A-14')]
    y=a.tabell(X0,y,K,R,2.85,5.9)
    y-=8.5; a.text(X0,y,'Pris för sig, så att det går att välja bort eller göra senare',3.6,'B')
    a.para(X0,y-6,'Nytt duschrum i lilla huset. Utvändig målning av lilla huset. Skåpvägg i vardagsrummet, 4,7 m. Garderober och sängar uppe. Stenlagd gård, 29 m². Pardörr mot öster i vinterträdgården. Solskydd och öppningsbara luckor i glastaket.',B_,2.95,lh=1.5)
    return a
def s4():
    a=A4('4','Frågor','–'); rub(a,279,'Att gå igenom tillsammans'); b=86; xh=X0+94; FR=2.9
    def lista(x,y,r,L,n0=None):
        a.text(x,y,r,3.5,'B',c=GR); y-=5.6
        for i,t in enumerate(L): y=a.para(x,y,t,b,FR,punkt=(f'{n0+i}.' if n0 else '–'),lh=1.42)-1.5
        return y
    y1=lista(X0,267,'Det vi inte vet än',['**Berget.** Fyra provgropar, en i varje hörn, visar hur djupt det ligger. Det styr grunden, murarna och priset.','**Lilla husets bärning.** Loftets bjälkar, takbjälkarna och plintarna måste mätas. Köksväggarna kan bära något i dag.','**Lilla husets golvhöjd.** Den styr alla andra höjder.','**Vatten, avlopp och el.** Var de kommer in, och om de räcker.','**Material som kan vara farliga.** Inventera före rivning.','**Byggnadshöjden.** Kontrolleras när marken är inmätt.'])
    y2=lista(xh,267,'Frågor till byggaren',['Vill du ta hela bygget, eller delar av det?','I vilken ordning bygger du, och kan lilla huset vara bebott?','Hur lång tid tar det, och när kan du börja?','Vad i ritningarna är onödigt svårt eller dyrt? Vad hade du gjort i stället?','Hur kommer grävmaskin, betongbil och kranbil fram?','Vilka delar gör ditt eget folk, och vilka gör andra firmor?','Vem ansvarar för tätheten mellan glastaket och husen?','Vad kan vi göra själva utan att det stör garantin eller tidplanen?','Kan vi se två liknande byggen och prata med kunderna?','Har du F-skatt, försäkring och behörighet för våtrum?','Hur skriver vi avtalet, och kan vi betala i takt med att delarna blir klara?'],1)
    y=min(y1,y2)-4; a.line((X0,y+3),(X1,y+3),w=.13,c=LJUS)
    a.text(X0,y-4,'Så vill vi ha priset',3.5,'B',c=GR)
    y=a.para(X0,y-9.6,'Fast pris där det går, med **material och arbete var för sig** och med moms. Skriv också timpris för arbete som tillkommer, och vad som inte ingår. Glaspartiet kan komma från en egen leverantör.',B_,2.8,lh=1.45)-1
    W_=[46,30,30,24,50]; T=['Del','Material, kr','Arbete, kr','Tid, veckor','Ingår inte, eller kommentar']; xs=[X0]
    for w in W_: xs.append(xs[-1]+w)
    for t,x in zip(T,xs): a.text(x+1,y-3.6,t,2.5,'S',c=GRA)
    y-=5.4; yt=y; a.line((X0,y),(X1,y),w=.35); rh=9.6
    for t in ['Mark, schakt och stödmurar','Plattor och dränering','Nya huset, stomme till tak','Nya huset, invändigt','Vinterträdgård','Förhall','Lilla huset','El, vatten, värme, ventilation','Byggplats och samordning','Summa']:
        a.text(X0+1,y-6.0,t,2.85,'B' if t=='Summa' else 'R'); y-=rh; a.line((X0,y),(X1,y),w=.35 if t in('Byggplats och samordning','Summa') else .13,c=INK if t in('Byggplats och samordning','Summa') else LJUS)
    for x in xs[1:-1]: a.line((x,yt),(x,y),w=.09,c=LJUS)
    y-=9; a.text(X0,y,'Bilagor att skicka med',3.5,'B',c=GR)
    a.para(X0,y-5.4,'Ritningar A-00 till A-19 (PDF och CAD-fil). Konstruktörsunderlag K-01 till K-04, utan priser.',B_,2.8,lh=1.45); return a
L=[s1(),s2(),s3(),s4()]; [fot(a,i+1,len(L)) for i,a in enumerate(L)]
from shapely.strtree import STRtree
for a in L:
    g=[b for b,_ in a.bb]; T=STRtree(g)
    for i,q in enumerate(g):
        for j in T.query(q):
            if j>i and q.intersection(g[j]).area>.12: print('KROCK',a.nr,a.bb[i][1][:40],'|',a.bb[j][1][:40])
        x0,y0,x1,y1=q.bounds
        if x0<X0-.5 or x1>X1+.5 or y0<8 or y1>290: print('UTANFÖR',a.nr,a.bb[i][1][:50],[round(k) for k in q.bounds])
rit.W,rit.H=210,297; os.makedirs(S+'/bygg',exist_ok=True); f=S+'/bygg/Oversikt_till_byggare_Dalstigen_17.pdf'
c=canvas.Canvas(f,pageCompression=1); c.setTitle('Dalstigen 17 – översikt för byggare'); c.setAuthor(''); [a.pdf(c) for a in L]; c.save(); print(os.path.getsize(f))
