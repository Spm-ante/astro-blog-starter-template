from se import *; from ark_plan import noter
G=-.45
YTA=[('1','Locklistpanel, gran 22 × 145 + 22 × 45','Linoljefärg eller slamfärg, ockra'),('2','Befintlig panel','Målas ljust gråbeige'),('3','Tegeltak, tvåkupigt, rött','Lika på båda husen och förhallen'),('4','Fönster, trä med alubeklädnad','Nya huset gröna, förhall och loft vita. Vita foder'),('5','Ytterdörr, trä med glas','Grön, vita foder'),('6','Vindskivor, takfotsbräda, knutar','Vita, 260, 220 och 145 breda'),('7','Vinterträdgård, limträ och glas','Grönt, lika fönstren'),('8','Hängrännor, stuprör, plåt','Zink eller varmförzinkat'),('9','Sockel','Betong, slät. Granitkant vid vinterträdgården')]
def ytor(a,x,y,b=130): return a.tabell(x,y,[('Nr',7,'l'),('Del',b*.47,'l'),('Kulör och utförande',b*.53-7,'l')],YTA,2.3,5.0)
def nr_(v,L):
    for t,x,y in L: v.tag(x,y,t,form='c',h=2.1)
def hojder(v,u,L,sida='r'):
    for z,t in L: v.niva(u,z,t,sida)
def a_vo():
    a=Ark('A-08','Fasader mot väster och öster','1:100','Långsidor')
    # west: u=-y ; from -9.6 to 13.4
    a.rubrik(15,279,'Fasad mot väster','1:100. Gårdssidan.'); v=fas(a,42,182,100,'W',-9.8,13.2,-1.0,7.9,namn='Fasad mot väster'); uu,z=mark(v,'W',(-9.8,13.2),.4,0,[(-9.8,G-.05),(13.2,G-.05)])
    v.niva(13.55,7.45,'+7,45 nock'); v.niva(13.55,5.05,'+5,05 takfot'); v.niva(13.55,2.88,'+2,88 golv'); v.niva(13.55,0,'±0,00 golv'); v.niva(13.55,G-.05,'−0,50 mark'); v.niva(-10.1,4.86,'+4,86 nock','l'); v.niva(-10.1,3.68,'+3,68','l'); v.niva(-10.1,2.05,'+2,05 takfot','l'); v.niva(-10.1,0,'±0,00 golv','l')
    v.matt([-7.7,-5.5,0,5.5,12.3],-1.65,text=['2200 förhall','5500 lilla huset','5500 vinterträdgård','6800 nya huset'],av=-.95)
    nr_(v,[('1',8.9,1.35),('2',-4.3,1.5),('3',-6.5,3.05),('4',7.23,4.3),('4',10.62,1.2),('7',4.55,1.35),('6',11.4,5.95),('8',5.15,3.6),('9',10.0,-.25)])
    a.rubrik(15,160,'Fasad mot öster','1:100. Mot naturmarken.'); v=fas(a,42,62,100,'E',-13.2,9.8,-1.0,7.9,namn='Fasad mot öster'); mark(v,'E',(-13.2,9.8),9.7,0,[(-13.2,1.05),(-12.75,1.05),(-12.75,G-.05),(9.8,G-.05)])
    v.rect(-12.95,-12.75,G-.2,1.25,w=.25,fill='#dcdcd8',lay='MARK_NY'); v.pil((-12.85,1.1),'Stödmur eller slänt\nläge och höjd avgörs på plats',(-13.0,3.0),2.1,'r') if False else a.text(16,v.Y(1.62),'Stödmur, se A-02',2.2)
    v.niva(10.1,4.86,'+4,86 nock'); v.niva(10.1,2.42,'+2,42 takfot glas'); v.niva(10.1,0,'±0,00 golv'); v.niva(-13.55,7.45,'+7,45','l'); v.niva(-13.55,5.05,'+5,05','l'); v.niva(-13.55,2.88,'+2,88','l'); v.niva(-13.55,0,'±0,00','l')
    v.matt([-12.3,-5.5,0,5.5,7.7],-1.65,text=['6800 nya huset','5500 vinterträdgård','5500 lilla huset','2200 förhall'],av=-.95)
    x=302; y=noter(a,x,279,104,['Röd streckad linje är **dagens mark** enligt Lantmäteriets höjddata. Svart linje är ny mark intill huset.','±0,00 är antaget till **+16,05 i RH2000**. Höjden fastställs på nybyggnadskarta och efter mätning av lilla husets golv.','**Byggnadshöjd** nya huset: 5,8–6,1 m beroende på hur medelmarknivån räknas. Detaljplanen tillåter 6,0 m. Kontrolleras mot nybyggnadskartan innan bygglovet lämnas in.','Taknock till takfot är 2,4 m av husets 7,5 m (tillåtet högst hälften).','Hängrännor med lövsil och stuprör till utkastare eller stenkista. Allt dagvatten tas om hand på tomten.','Taksäkerhet: nockräcke, snörasskydd över entrén, fast stege till skorstenen.','Mark faller från huset, minst 1:20 de första 3 metrarna.'])
    a.text(x,y-3,'Material och kulörer',2.8,'S'); ytor(a,x,y-5,104); skalstock(a,302,40,100,[0,1,2,3,4,5,10]); return a
def a_sn():
    a=Ark('A-09','Fasader mot söder och norr','1:100','Gavlar och gårdsfasader')
    NY=lambda l,m:l in('S_new','G_new','U_new','R_new'); GA=lambda l,m:l in ('S_old','R_old')
    a.rubrik(15,279,'Fasad mot söder','1:100. Nya huset.'); v=fas(a,30,182,100,'S',-.2,10.4,-1.0,7.9,mat=NY,namn='Fasad mot söder'); mark(v,'S',(-.2,10.4),-12.6,0,[(-.2,G-.05),(10.4,G-.05)]); v.matt([.8,9.4],-1.65,av=-.95); v.niva(10.65,7.45,'+7,45'); v.niva(10.65,5.05,'+5,05'); v.niva(10.65,2.88,'+2,88'); v.niva(10.65,0,'±0,00')
    a.rubrik(162,279,'Fasad mot norr','1:100. Lilla huset med förhall.'); v=fas(a,175,182,100,'N',-10.2,.9,-1.0,7.9,namn='Fasad mot norr'); mark(v,'N',(-10.2,.9),7.0,0,[(-10.2,G-.05),(.9,G-.05)]); v.matt([-8.9,-6.1,-2.9,0],-1.65,av=-.6,text=['2800','3200 förhall','2900']); v.niva(1.15,4.86,'+4,86'); v.niva(1.15,3.68,'+3,68'); v.niva(1.15,2.05,'+2,05'); v.niva(1.15,0,'±0,00')
    a.rubrik(15,160,'Gårdsfasad, nya huset mot norr','1:100. Vinterträdgården borttagen i bilden.'); v=fas(a,30,62,100,'N',-10.4,.2,-1.0,7.9,mat=NY,namn='Gårdsfasad nya huset'); mark(v,'N',(-10.4,.2),-5.2,0,[(-10.4,G-.05),(.2,G-.05)]); v.poly([(-8.7,0),(-8.7,2.42),(-3.7,2.42),(-3.7,0)],.25,BLA,None,'streck',lay='LINJE'); v.text(-7.95,1.2,'Vinterträdgårdens\nanslutning'.split('\n')[0],2.1,c=BLA,halo=True); v.text(-7.95,1.2,'anslutning',2.1,c=BLA,halo=True,dy=-3); v.matt([-9.4,-7.0,-6.0,-.8],-1.65,av=-.95); v.niva(.45,7.45,'+7,45'); v.niva(.45,2.88,'+2,88'); v.niva(.45,0,'±0,00')
    a.rubrik(162,160,'Gårdsfasad, lilla huset mot söder','1:100. Vinterträdgården borttagen i bilden.'); v=fas(a,175,62,100,'S',-1.0,10.1,-1.0,7.9,mat=GA,namn='Gårdsfasad lilla huset'); mark(v,'S',(-1.0,10.1),-.3,0,[(-1.0,G-.05),(10.1,G-.05)]); v.poly([(3.7,0),(3.7,2.42),(8.7,2.42),(8.7,0)],.25,BLA,None,'streck',lay='LINJE'); v.matt([0,4.9,7.6,8.9],-1.65,av=-.95); v.niva(10.35,4.86,'+4,86'); v.niva(10.35,2.3,'+2,30'); v.niva(10.35,0,'±0,00')
    x=318; y=noter(a,x,279,88,['Samma höjder och material som på A-08.','Taket på lilla huset är förskjutet: takfoten mot gården slutar vid väggen där vinterträdgården ansluter (x 3,7–9,45) och har vanligt utsprång väster om den.','Locklister börjar och slutar mot foderbräder. Lister delas in från fönstrens mitt.','Fönstrens överkant på entréplan: +2,20 i vardagsrummet, +2,10 i tvättrummet. På övervåningen: +4,73 eller +4,93 i sovrummen, +4,98 i duschrummet.','Blå streckad linje visar var vinterträdgårdens glas och tak ansluter. Fasadpanelen fortsätter innanför glaset.'],2.3)
    a.text(x,y-3,'Material och kulörer',2.8,'S'); ytor(a,x,y-5,88); skalstock(a,318,40,100,[0,1,2,3,4,5]); return a
ALLA=[a_vo,a_sn]
if __name__=='__main__':
    import subprocess; L=[f() for f in ALLA]; spara(L,'ut/fasad.pdf'); [print(k) for a in L for k in krockar(a)]; subprocess.run('rm -f ut/fa-*; pdftoppm -r 130 -png ut/fasad.pdf ut/fa',shell=True)
