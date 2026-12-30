# What is reasonable to do yourself, row by row. J = yes, H = with help, N = no. (verdict, kind of work, reason)
EL='Fast el får bara göras av ett registrerat elföretag.'; ROR='Läcker det kan försäkringen ge mindre om rören inte följer branschreglerna.'; VAT='Fel i tätskiktet syns först när det läckt länge. Fråga försäkringsbolaget om de kräver intyg.'
BAR='Bärande. Resten av huset måttas efter den.'; TAK='Arbete på tak på hög höjd, och det måste gå fort innan det regnar.'; PLATTA='Ett fel i plattan går inte att rätta efteråt.'
MAL='Kräver tid men få verktyg. Förarbetet avgör hur det blir.'; PAN='Går att lära sig. Öva där det syns minst och ta tid på dig vid fönstren.'; SNI='Raka skåp går bra. Passningen mot väggar och tak är svår.'
KIND=dict(mal='Målning',riv='Rivning, röjning och städning',mark='Mark och sten',skiv='Reglar och skivor',iso='Isolering och tätning',pan='Panel och lister',golv='Golv och kakel',sni='Kök, skåp och dörrar',rit='Ritningar och lampor')
J,H,N='Ja','Med hjälp','Nej'
S={}
def s(koder,v,kind,why):
    for k in koder.split(): assert k not in S,k; S[k]=(v,kind,why)
s('A1.01 A1.02 A1.03 A1.04',H,'rit','Ritningarna kan tas fram ur 3D-modellen. Låt en byggnadsingenjör granska dem.')
s('B1.03',J,'riv','Kräver bara ork och enkla verktyg.'); s('B2.02',J,'mark','Spadarbete. Ta reda på var ledningarna går först.'); s('B8.07',J,'mark','Spadarbete. Rören läggs av rörmokaren.'); s('B9.04',J,'mark','Kratta, kantsten och singel.')
s('B4.04',H,'mark','En låg mur går att lägga själv. Konstruktören bestämmer hur den ska byggas.'); s('B5.01 B6.01 E2.02',H,'mark','Hyr en markvibrator. Låt den som gjuter kontrollera att ytan är plan.'); s('B7.08',H,'mark','Rören är lätta att lägga, men fallet måste mätas noga.')
s('B5.11 B5.12 B6.11 B6.12 E2.11 E2.12',N,'',PLATTA); s('B6.13',N,'','Ska vara tätt mot två hus och ändå kunna röra sig.')
s('B8.06 C14.16 C15.16 C17.03 C18.03 C18.06 D3.03 D3.04 E6.05 F1.03 F7.05 F15.16',N,'',ROR); s('C19.03',N,'','Garantin gäller oftast bara om ett behörigt företag har installerat pumpen.'); s('C20.05',N,'','Fel dragna kanaler låter och drar. Systemet ska mätas och godkännas.')
s('C14.17 C15.17 C16.02 C16.05 C18.07 C19.04 D5.02 D6.05 E6.17 F7.02 F9.03 F15.17 C14.15 F15.15',N,'',EL); s('G4.03',H,'rit','Ni får byta en lampa i ett torrt rum. Nya fasta uttag kräver elektriker.')
s('C1.12 C1.17 C1.19 C3.07 C4.12 C4.21 C4.25 E4.11 F2.01 F2.04 F8.04 F18.07',N,'',BAR); s('B4.09',H,'mark','Hyr en markvibrator. Varje lager ska packas innan nästa nät läggs.'); s('F2.09',H,'mark','Gräva går bra själv. Låt snickaren sätta ut plintarna och kontrollera höjden.'); s('D1.08 D1.19',N,'','Bärande, och glaset tål inga skeva mått.'); s('E3.12',H,'skiv','Liten och låg stomme. Följ konstruktörens ritning och låt en snickare kontrollera den.')
s('C4.14 C4.15 C4.18 C5.05 C5.06 C23.05',N,'',TAK); s('E4.13 E4.14 E4.19',N,'','Lågt tak, men vinkelrännorna mot det gamla taket läcker lätt.'); s('D4.04',N,'','Här läcker det om något läcker.')
s('C1.13 C4.13 E3.13 E4.12',H,'iso','Lätt arbete, men ångspärren måste bli helt tät. Låt någon kontrollera den innan skivorna sätts upp.'); s('F12.05',H,'iso','Lågt och trångt men ofarligt. Ångspärren måste bli helt tät.')
s('C1.14 E3.14',H,'pan','Enkla moment som upprepas många gånger. Arbetet sker från ställning, så var två.')
s('C1.15 E3.15',J,'skiv','Skivor är tunga men enkla. Hyr en skivlyft till de höga väggarna.'); s('C7.06',H,'skiv','Raka väggar går bra. De sneda överkanterna på övervåningen tar tid.'); s('C17.04',J,'skiv','Några reglar och skivor runt ett rör.'); s('C20.06',H,'skiv','Vanliga reglar och skivor, men kanalerna får inte klämmas.'); s('C14.18 F15.18',H,'skiv','Går bra utanför duschen. Lämna allt som rör tätskiktet.')
s('C2.06 E5.05 F18.08',N,'','Fel tätning runt ett fönster ger fukt i väggen.'); s('F3.02',N,'','Partiet väger flera hundra kilo.'); s('D1.09',N,'','Takglasen väger 100–200 kg styck och ska bli täta.'); s('D6.04',N,'','Luckorna sitter i glastaket och måste vara täta.'); s('F13.03',N,'','Hålet sågas i båge i en gammal gavel och ska bli tätt.')
s('C6.02 E3.17',J,'mal','Ställningen står redan där. '+MAL); s('F17.01 F17.03',J,'mal','Lågt hus. Skrapningen tar längst tid.')
s('C23.07 F18.10',J,'mal','Små ytor. '+MAL); s('C9.03 E6.15 F11.03',J,'mal','Det vanligaste att göra själv. Spacklingen är svårast.'); s('C12.03 C13.06 C21.05 C22.05 E6.10 E7.05 E8.04 E9.03 F8.06 F14.05 F16.04 G1.07 G2.04 G3.04',J,'mal',MAL); s('D1.10',J,'mal','Stommen målas på bockar på marken innan den reses.')
s('C8.03 E6.12',H,'pan','Två personer och en låg ställning inomhus. Snedtaket är svårast.'); s('C22.04 E6.09 F14.04',H,'pan',PAN); s('C21.04 C23.06 E6.18 F2.06 F18.09',H,'pan','Hyr en geringssåg. Smygarna är svårast, listerna lättast.')
s('C10.03 F10.03',H,'golv','Går bra om underlaget är plant. Börja i ett litet rum.'); s('F10.01',H,'golv','Hyr en golvslip. Det är lätt att slipa ojämnt.'); s('C11.03 D2.03 E6.03',H,'golv','Handgjorda plattor är svåra att få jämna. Fabriksgjorda är lättare.'); s('F5.07',J,'golv','Liten yta utanför våtrummet. En bra första kakelsättning.')
s('C14.07 F15.07 C15.06',N,'',VAT); s('C14.02',N,'','Fallet mot brunnen är underlag för tätskiktet.'); s('C12.02 F8.05',N,'','Måttbeställd och tung. Ett fel blir en olycksrisk.')
s('C13.05',H,'sni','Karmen måste stå i lod, annars går dörren inte att stänga.'); s('C15.15',H,'sni','Skåp och hyllor går bra. Såga runt rören med mall.'); s('E7.04',H,'pan','Som att bygga en liten altan. Räcket måste vara stadigt.'); s('E8.03 F16.03 G1.06 G2.03 G3.03',H,'sni',SNI); s('E9.01',H,'pan','Tas ner försiktigt och lagas på en bänk. Uppsättningen kräver två.')
s('F4.07',H,'sni','Stommarna går bra att montera själv. Fronterna och ön kräver vana.'); s('F5.06',H,'sni','Oljning går bra. Limning och urtag för ho och häll kräver vana.')
s('E1.01',J,'riv','Liten och låg. Spara gavelkransen, den ska upp igen.'); s('F1.02',J,'riv','Först när inventeringen är klar och el och vatten är bortkopplade. Rör inga bärande väggar.'); s('F15.01',J,'riv','Först när inventeringen är klar och el och vatten är bortkopplade.')
s('I2.02',J,'riv','Någon måste göra det varje vecka.'); s('I3.05',J,'riv','Kräver bara tid.'); s('I1.02',N,'','En fel rest ställning är farlig för alla på bygget.')
s('H1.04',J,'mark','Tungt men enkelt. Packa underlaget noga, annars sätter sig stenen.'); s('H2.04',J,'mark','Gör det i lugn takt efter inflyttningen.')
REGLER=[
('El','Fast el får bara göras av ett registrerat elföretag, till exempel nya uttag, kablar i väggen och golvvärme på 230 volt. Själv får man byta en lampa i ett torrt rum och ett uttag eller en strömbrytare upp till 16 ampere.','Elsäkerhetsverket','https://elsakerhetsverket.se/privatpersoner/detta-far-du-gora-sjalv-med-el/vad-far-jag-gora-sjalv-med-el'),
('Badrum och tvättstuga','Det finns inget förbud mot att göra tätskiktet själv. Sju av åtta bolag godkände det i en rundringning, men ett krävde intyg. Avvikelser från branschreglerna kan sänka ersättningen.','Byggahus, rundringning till försäkringsbolag','https://byggahus.se/vilka-forsakringsbolag-kraver-vatrumsintyg-eller-kvalitetsdokument-for-att-ersatta-vattenskada-i'),
('Vatten och avlopp','Inget förbud, men arbetet ska vara fackmässigt. Enligt Säker Vatten är branschreglerna en förutsättning för att försäkringen ska täcka en skada fullt ut.','Säker Vatten, branschregler 2026:1','https://sakervatten.se/branschregler2026/'),
('Rotavdrag','Eget arbete ger inget avdrag. Hjälper ni hantverkaren ska era timmar räknas bort.','Skatteverket','https://www.skatteverket.se/privat/fastigheterochbostad/rotarbeteochrutarbete/safungerarrotavdraget.4.5947400c11f47f7f9dd80004014.html'),
('Asbest i lilla huset','Asbest är farligt först när det bearbetas och dammar. Boverket råder att kontakta labb och saneringsfirma i god tid.','Boverket','https://www.boverket.se/sv/byggande/forebygg-fel-brister-skador/risker/asbest/'),
('Tidsåtgång','En tumregel på forumet är 50 procent mer tid om man gör det själv, och 100 procent mer utan erfarenhet.','Byggahus forum','https://www.byggahus.se/forum/'),
]
EGNA_TIM={'F10.01':12}   # working hours in a bought service that has no hours of its own
import rader as X
fattas=[r['kod'] for r in X.RAD if r['typ']=='A' and r['kod'] not in S]; fel=[k for k in S if k not in {r['kod'] for r in X.RAD}]
assert not fattas and not fel,(fattas,fel)
OVR={'K':(N,'','Maskin med förare.'),'T':(N,'','Kommunens avgift.'),'E':(N,'','Köps som färdig tjänst.')}
def dom(r): return S.get(r['kod']) or OVR.get(r['typ'])
if __name__=='__main__':
    from priser import PR
    qv={k:v['v'] for k,v in X.Q.items()}; T={}
    for r in X.RAD:
        d=dom(r)
        if not d: continue
        n=qv[r['q']]*r['atg'][1]*(1+r['spill']); t=T.setdefault((d[0],d[1]),[0,0,0]); t[0]+=1; t[1]+=n if PR[r['p']]['enh']=='h' else EGNA_TIM.get(r['kod'],0); t[2]+=n*PR[r['p']]['li']
    for k in sorted(T): print(k,[round(v) for v in T[k]])
    print('längsta skäl',max(len(v[2]) for v in S.values()))
