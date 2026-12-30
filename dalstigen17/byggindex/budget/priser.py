# Price list. All prices in kr incl. VAT, before the ROT deduction. Certainty: T tariff, L read on the page, S figure from a search extract, B my own assessment
HB='https://www.hornbach.se/p/'; BH='https://www.bygghemma.se/'; OF='https://offerta.se/guider/'
KALLA = {
 'tim': ('Offerta, timpriser för hantverkare (2026-11-26)', OF+'bygg-och-renovering/vad-kostar-hantverkare-i-timmen'),
 'mark': ('Offerta, schaktarbeten', 'https://offerta.se/tomt-och-markarbeten/schaktarbete'),
 'taxa': ('Vaxholms taxa för bygglov, kart- och mätuppdrag 2026', 'https://www.vaxholm.se/download/18.2ddd516d19d2177b824386b/1774431805972/SBN%20Taxor%20och%20avgifter%202026%20%C2%A73_KF%202026-02-16.pdf'),
 'konstr': ('Offerta, konstruktionsritningar', OF+'arkitekt-och-inredning/vad-kostar-konstruktionsritningar'),
 'ka': ('Boverket, kontrollansvariga', 'https://www.boverket.se/sv/PBL-kunskapsbanken/lov--byggande/byggprocessen/kontrollansvariga/'),
 'bes': ('Boio, besiktning av villa 2026', 'https://boio.se/guide/besiktning'),
 'berg': ('Byggahus forum, sprängning', 'https://www.byggahus.se/forum/threads/vad-gav-du-for-sprangningen.62933/'),
 'grus': ('Heidelberg Materials, prislista ballast Stockholm 2026', 'https://www.ballast.heidelbergmaterials.se/system/files/2025-12/Prislista_Ballast_Stockholm_2026%2025-12-19.pdf'),
 'betong': ('Byggahus forum, betong i Stockholmsområdet (äldre tråd)', 'https://www.byggahus.se/forum/threads/vad-bor-betong-kosta-i-stockholmsomradet.14561/'),
 'kant': ('Hornbach, kantelement 400 mm', HB+'kantelement-eps-finnfoam-s200-rak-fibercement-400x500x1200-mm/10717332/'),
 'nat': ('Hornbach, armeringsnät 6150', HB+'armeringsnat-helnat-6150-5000x2300mm/5143337/'),
 'drb': ('Bygghemma, dränering', BH+'reportage-och-guider/dranering-kostnad/'),
 'regel195': ('Hornbach, regel 45×195 C24', HB+'regel-45x195x4800-mm-c24/8552051/'),
 'regel220': ('Hornbach, regel 45×220 C24', HB+'regel-45x220x3000-mm-c24/10357723/'),
 'regel45': ('Hornbach, regel 45×45', HB+'regel-45x45x4800-mm-g4-0-g4-2/5116754/'),
 'regel70': ('Hornbach, regel 45×70', HB+'regel-45x70x4800-mm-g4-0-g4-2/6261332/'),
 'lakt': ('Hornbach, läkt 25×48', HB+'lakt-25x48x4200-mm-g4-0-g4-3/8342905/'),
 'ypanel': ('Hornbach, ytterpanel 22×145 grundmålad', HB+'ytterpanel-grundmalad-22x145x4200-mm/8343222/'),
 'takf': ('Bygghemma, takfönster Velux Integra med solcell', BH+'hus-och-bygg/fonster/takfonster/pivahangt-takfonster/takfonster-velux-integra-pivahangt-paket-solo-2/p-897304'),
 'snor': ('Byggahus, köpa snörasskydd', 'https://byggahus.se/renovera/kopa-snorasskydd'),
 'pelare': ('Hornbach, limträpelare 90×90', HB+'limtrapelare-setra-gl30h-90x90x3000mm/7640224/'),
 'geonat': ('Hornbach, geonät Benders', HB+'geonat-benders-svart-1-25x25m/6627783/'),
 'band': ('Bygghemma, stålband 25×1,0 mm', BH+'hus-och-bygg/infastning-och-upphangning/markforankring/plintjarn/stalband-fast-sbs-25x10-25-m/p-1588935'),
 'raspont': ('Hornbach, råspont 20×95', HB+'raspont-andspontad-20x95x4200-mm/10384843/'),
 'limtra': ('Hornbach, limträbalk 115×315', HB+'limtrabalk-gl30c-115x315x4000mm/10186260/'),
 'iso': ('Hornbach, isolering 195 mm', HB+'isolering-uni-skiva-35-isover-glasull-195-x-560-x-1160-mm-3-25m-cc60/5094845/'),
 'gips': ('Hornbach, gipsskiva 13 mm', HB+'gipsskiva-norgips-standard-13-x-1200-x-2400-mm/7287220/'),
 'vind': ('Bygghemma, vindskydd', BH+'hus-och-bygg/tak/takpapp/underlagspapp/vindskydd-tolago/p-1855153-1855155'),
 'fonster': ('Bygghemma, fönster 2-luft i trä med 3-glas', BH+'hus-och-bygg/fonster/sidohangda-fonster/sidohangt-trafonster/sidohangt-fonster-svenska-fonster-2-luft-tra-3-glas/p-1791063'),
 'tegel': ('Bygghemma, takpanna Monier Vittinge T11', BH+'hus-och-bygg/tak/takpannor-och-taktegel/tvakupiga-takpannor/takpanna-monier-vittinge-klassisk-t11-naturrod/p-662178'),
 'stege': ('Bauhaus, takstege för tegeltak', 'https://www.bauhaus.se/takstege-cwl-for-ler-betongtegel-rod-1-5m'),
 'steg2': ('Byggmax, taksteg och takstegar', 'https://www.byggmax.se/hus-och-bygg/tak/sno-och-taksakerhet/taksteg'),
 'ocker': ('Hornbach, Falu Rödfärg träfasad ockra', HB+'fasadfarg-falu-rodfarg-trafasad-ockra-10l/12150963/'),
 'vfarg': ('Bauhaus, Beckers Living helmatt 10 l', 'https://www.bauhaus.se/vaggfarg-beckers-living-helmatt-vit-10l'),
 'parl': ('Bygghemma, pärlspont 15×95', BH+'hus-och-bygg/byggmaterial/innerpanel/parlspont/panel-andspont-baseco-snovit-parlspont/p-851000-851002'),
 'slat': ('Bygghemma, slätspont 14×120', BH+'hus-och-bygg/byggmaterial/innerpanel/vaggpanel-och-panelskiva/panel-andspont-baseco-snovit-slatspont/p-851003-851004'),
 'golv': ('Bygghemma, massivt furugolv', BH+'golv-och-vagg/golv/tragolv/massivt-tragolv/massivt-tragolv-dalafloda-hardpine-economy-dolomit/p-452826-449411'),
 'terra': ('Hornbach, klinker terrakotta', HB+'klinker-rustic-terracotta-matt-33x33cm/5612633/'),
 'trappa': ('Offerta, trappor', OF+'bygg-och-renovering/vad-kostar-trappor'),
 'dorr': ('Bygghemma, innerdörrar', BH+'hus-och-bygg/dorrar-och-portar/innerdorrar/'),
 'ydorr': ('Bygghemma, ytterdörr Leksandsdörren Almo', BH+'hus-och-bygg/dorrar-och-portar/ytterdorrar/enkelytterdorr/ytterdorr-leksandsdorren-almo-glas-classic/p-929739'),
 'pard': ('Bygghemma, glasad pardörr Allmoge 150×210', BH+'hus-och-bygg/dorrar-och-portar/altandorr-och-balkongdorr/fonsterdorr-och-glasdorr-altan/fonsterdorr-allmoge-helglasad-pardorr-3-glas-vitmalad-lagerford-150x210/p-209655'),
 'mosaik': ('Bygghemma, hexagonmosaik vit', BH+'golv-och-vagg/kakel-och-klinker/klinker/klinker-badrum/mosaik-tenfors-hexagon-glaze-vit-cm/p-1149962'),
 'zell': ('Hornbach, zellige grön', HB+'kakel-zellige-green-gron-blank-12x12x0-85cm/12347116/'),
 'wc': ('Bygghemma, Gustavsberg Nautic 1591', BH+'kok-och-bad/badrum/toalettstol-och-wc-stol/golvstaende-toalett/toalettstol-gustavsberg-nautic-1591-hygienic-flush-stor-fot/p-732592-732593'),
 'dvagg': ('Bygghemma, duschvägg Hafa Infinity mässing', BH+'kok-och-bad/badrum/dusch/duschvagg/duschvagg-hafa-infinity/p-1417286-1417289'),
 'gv': ('Offerta, golvvärme', 'https://offerta.se/bygg-och-renovering/golvvarme/vad-kostar-det-att-lagga-in-golvvarme'),
 'gvp': ('Bygghemma, vattenburet golvvärmepaket Flooré', BH+'hus-och-bygg/varme-och-ventilation/golvvarme/vattenburen-golvvarme/golvvarme-floore-paket-vattenburen/p-530305'),
 'gvh': ('Hornbach, vattenburen golvvärme (Roth)', 'https://www.hornbach.se/c/varme-ventilation/golvvarme-golvvarmesystem/vattenburen-golvvarme/S17319/'),
 'rad': ('Bygghemma, element och radiatorer', BH+'hus-och-bygg/varme-och-ventilation/element-och-radiator/'),
 'vp': ('Boio, värmepump 2026', 'https://boio.se/guide/varmepump-villa-2026'),
 'ftx': ('Bygghemma, FTX-aggregat', BH+'hus-och-bygg/varme-och-ventilation/ftx-ventilation/ftx-aggregat/'),
 'orang': ('Bygghemma, orangeri 25 m²', BH+'tradgard-och-utemiljo/uterum/kompletta-uterum-och-inglasat-uterum/fristaende-uterum/vaxthus-och-orangeri-landskap-gronska-vinter-25-kvm/p-1342458'),
 'laholm': ('Hornbach, uterum Halle Laholm 15 m² vinter', HB+'uterum-halle-laholm-fristaende-vinter-15m/4669975/'),
 'skjut': ('Hornbach, skjutparti 2,71 m i aluminium', HB+'skjutdorrsparti-halle-primolux-isoler-vit-3st-106x2710x1990mm/12723881/'),
 'skjut2': ('Bygghemma, skjutdörr i trä', BH+'tradgard-och-utemiljo/uterum/fasadparti/skjutpartier/skjutdorr-traryd-fonster-c-tra/p-645842'),
 'motor': ('Bygghemma, att köpa markis', BH+'reportage-och-guider/kopa-markis/'),
 'skap': ('Hornbach, bänkskåp 60 cm', HB+'bankskap-luca932-vit-matt-60cm/10533415/'),
 'metod': ('IKEA, bänkskåp Metod 60 cm', 'https://www.ikea.com/se/sv/p/metod-knivshult-baenkskap-m-tradback-lada-doerr-svartgra-voxtorp-ekmoenstrad-s89589746'),
 'kok': ('Offerta, nytt kök', 'https://offerta.se/bygg-och-renovering/koksrenovering/vad-kostar-det-att-renovera-koket'),
 'ek': ('Hornbach, bänkskiva ek 38×625×3020', HB+'bankskiva-ek-b-c-38x625x3020mm/5507436/'),
 'svatten': ('Säker Vatten, branschregler 2026:1', 'https://sakervatten.se/branschregler2026/'),
 'ho': ('Bygghemma, diskhoar i porslin', BH+'kok-och-bad/kok-och-tvattstuga/diskbank-och-diskho/diskhoar/diskho-porslin/'),
 'bland': ('Bygghemma, köksblandare', BH+'kok-och-bad/kok-och-tvattstuga/koksblandare/'),
 'kyl': ('Elgiganten, integrerat kylskåp', 'https://www.elgiganten.se/product/vitvaror/kyl-frys/kylskap/epoq-kylskap-etr177i24d-integrerat/780160'),
 'hall': ('IKEA, häll med inbyggd fläkt', 'https://www.ikea.com/se/sv/p/foerdelaktig-induktionshaell-integrerad-koeksflaekt-ikea-500-svart-40515865/'),
 'gard': ('Offerta, platsbyggd garderob', 'https://offerta.se/bygg-och-renovering/platsbygga-garderob'),
 'stall': ('Byggahus forum, hyra av ställning', 'https://www.byggahus.se/forum/threads/byggstallning-hyrpris.101099/'),
 'bod': ('Byggahus forum, hyra av personalbod', 'https://www.byggahus.se/forum/threads/hyra-av-personalbod.491112/'),
}
PR = {}; KAT = []
def kat(n): KAT.append(n)
def p(id, namn, enh, lo, li, hi, sak, src=None, not_=''): PR[id] = dict(id=id, kat=KAT[-1], namn=namn, enh=enh, lo=lo, li=li, hi=hi, sak=sak, src=src, not_=not_)
kat('Arbete, kr per timme')
T='Guiden anger {}. Jag räknar med övre halvan, för priserna är högre i Stockholm.'
p('sn','Snickare','h',640,720,850,'L','tim',T.format('560–850 kr'))
p('pl','Plattsättare','h',650,760,900,'L','tim','Guiden anger 650–900 kr.')
p('ro','Rörmokare','h',800,950,1200,'L','tim','Guiden anger 800–1 200 kr.')
p('el','Elektriker','h',750,900,1100,'L','tim','Guiden anger 750–1 100 kr.')
p('ma','Målare','h',500,650,750,'L','tim','Guiden anger 500–750 kr.')
p('an','Markarbetare','h',600,700,850,'B',None,'Inget pris hittat. Satt nära snickarens timpris.')
p('gm','Grävmaskin med förare','h',1000,1300,1500,'L','mark','Guiden anger 850–1 500 kr beroende på maskinens storlek.')
p('ark','Arkitekt eller byggnadsingenjör','h',900,1200,1500,'B',None,'Inget pris hittat. Satt nära konstruktörens timpris.')
p('kon','Konstruktör','h',800,1250,1500,'L','konstr','Guiden anger 800–1 500 kr.')
kat('Avgifter till Vaxholms kommun')
p('lov','Bygglov, tillbyggnad enligt plan','st',11410,11410,16708,'T','taxa','Rad B 1.13. Det högre beloppet, rad B 1.14, gäller om något avviker från detaljplanen.')
p('start','Startbesked med tekniskt samråd','st',7743,7743,7743,'T','taxa','Rad B 1.13. Lov och startbesked avrundas ihop till 19 150 kr i taxan.')
p('plan','Planavgift, justerat belopp','enhet',68,68,68,'T','taxa','Taxans justerade grundbelopp 2026.')
p('nykarta','Nybyggnadskarta','st',10875,15875,15875,'T','taxa','Karta B kostar 10 875 kr och karta A 15 875 kr med moms.')
p('utst','Utstakning, fin','st',7938,7938,15063,'T','taxa','7 938 kr med moms. Med grovutstakning först blir det 7 125 kr mer.')
p('lage','Lägeskontroll, 1–8 punkter','st',5438,5438,5438,'T','taxa','Rad K 20.12, med moms.')
kat('Köpta tjänster')
p('kontr','Kontrollansvarig, hela uppdraget','st',10000,20000,30000,'B','ka','Boverket visar att en kontrollansvarig krävs. Priset är min bedömning efter forumuppgifter på 8 000–26 000 kr.')
p('besikt','Slutbesiktning av fristående besiktningsman','st',8000,12000,16000,'S','bes','Guiden anger 8 000–15 000 kr för besiktning av en villa. En slutbesiktning liknar det i omfattning.')
p('geo','Geotekniskt utlåtande','st',4000,8000,18000,'B',None,'Inget pris hittat. Ungefär en arbetsdag för en geotekniker.')
p('energi','Energiberäkning','st',4000,7000,11000,'B',None,'Inget pris hittat. Ungefär en halv till en arbetsdag.')
p('fukt','Fuktplan och kontroll','st',2000,5000,9000,'B',None,'Inget pris hittat.')
p('invent','Materialinventering med prover','st',2500,4500,8000,'B',None,'Inget pris hittat. Ett besök och några prover på labb.')
p('bergfast','Start av bergarbete: riskanalys, besiktning, etablering','st',12000,28000,45000,'S','berg','Forumtrådar nämner 20 000–40 000 kr innan arbetet börjar.')
p('bergm3','Spräcka eller spränga berg','m³',500,1500,2600,'S','berg','Forum: 300–400 kr per m³ plus moms vid stora volymer. En liten volym på 13 m³ i Stockholm fick offerter på 170 000–200 000 kr totalt.')
p('konstv','Injustering av ventilation och värme','st',4000,7500,12000,'B',None,'Inget pris hittat. Ungefär en arbetsdag med protokoll.')
p('pump','Betongpump, per gjutning','st',4500,7000,11000,'B',None,'Inget aktuellt pris hittat.')
kat('Mark och grund')
p('etab','Etablering av grävmaskin','st',2000,3500,5000,'L','mark','Guiden anger 2 000–5 000 kr.')
p('lass','Bortkörning, ett lass om ca 10 m³','lass',1600,2400,3500,'S','berg','Forum: runt 2 000 kr per lass utan moms.')
p('tipp','Mottagningsavgift för jord','ton',60,130,260,'B',None,'Inget pris hittat. Ren jord är billig, förorenad jord mycket dyrare.')
p('makadam','Makadam, levererad','ton',330,420,520,'S','grus','214–238 kr per ton vid täkten. Moms och ca 120 kr per ton i frakt har lagts till.')
p('duk','Geotextil','m²',9,15,25,'B',None,'Vanligt butiksläge, inte kontrollerat.')
p('eps100','Cellplast 100 mm, S100','m²',40,60,75,'S',None,'Hornbach: 388–1 037 kr per paket om 17,28 m² beroende på kvalitet.')
p('s200','Tillägg för hårdare cellplast, S200, 100 mm','m²',20,40,60,'B',None,'Skillnaden mot S100. Inget pris hittat.')
p('natg','Geonät','m²',30,83,110,'S','geonat','2 599 kr för en rulle om 1,25×25 m.')
p('plint','Plint: form, betong och armering','st',500,900,1600,'B',None,'Vanligt butiksläge, inte kontrollerat.')
p('kantel','Kantelement 400 mm','m',324,416,499,'S','kant','300 mm kostar 324 kr, 400 mm 416 kr och 500 mm 499 kr per meter.')
p('armnat','Armeringsnät 6150','m²',56,69.5,80,'S','nat','799 kr per nät om 11,5 m².')
p('armjarn','Armeringsjärn och byglar','kg',16,22,30,'B',None,'Inget aktuellt pris hittat.')
p('betong','Betong C25/30, levererad','m³',1700,2100,2600,'B','betong','En gammal forumuppgift på 1 240 kr per m³ utan moms blir 1 550 kr med moms. Uppräknat till dagens nivå.')
p('radon','Radonslang och täta genomföringar','st',2500,4500,8000,'B',None,'Inget pris hittat. Material till en platta.')
p('drror','Dräneringsrör 110 mm med kopplingar','m',35,60,90,'B','drb','Slang finns från 399 kr per rulle. Rör med släta väggar kostar mer.')
p('dagror','Markavloppsrör 110 mm med delar','m',60,110,170,'B',None,'Vanligt butiksläge, inte kontrollerat.')
p('brunn','Spolbrunn eller dagvattenbrunn','st',1100,1900,3200,'B',None,'Inget pris hittat.')
p('kassett','Magasin för regnvatten, 2 m³','st',8000,14000,24000,'B',None,'Kassetter och duk. Inget pris hittat.')
p('pem','Plaströr för vatten, värme eller kablar','m',25,45,70,'B',None,'Vanligt butiksläge, inte kontrollerat.')
p('kulvert','Isolerad värmekulvert, två rör','m',450,700,1100,'B',None,'Inget pris hittat.')
p('sten','Mursten eller murblock','m²',300,800,1600,'S',None,'Betongblock i låga spannet, natursten i höga.')
p('jordm','Matjord eller fyllnadsmassor, levererat','ton',220,350,500,'B',None,'Inget pris hittat.')
p('plank','Avstängning, trädskydd och skyltar','st',2500,5000,9000,'B',None,'Virke, stängsel och skyltar.')
p('marksten','Marksten eller natursten','m²',300,650,1300,'B',None,'Betongsten i låga spannet, granit i höga.')
p('sand','Sättsand och kantstöd','m²',50,90,140,'B',None,'Vanligt butiksläge, inte kontrollerat.')
kat('Trä och skivor')
p('r195','Regel 45×195, C24','m',62.65,65.95,75,'S','regel195','62,65 kr vid större köp.')
p('r220','Regel 45×220, C24','m',70,76.95,88,'S','regel220','76,95 kr per meter.')
p('r245','Regel 45×245, C24','m',80,86,102,'B','regel220','Inget butikspris hittat. Uppräknat efter höjd från 76,95 kr för 45×220.')
p('r45','Regel 45×45','m',14.95,16,18,'S','regel45','14,95–16,45 kr per meter.')
p('r70','Regel 45×70','m',23.95,24.95,28,'S','regel70','23,95–24,95 kr per meter.')
p('lakt','Läkt 25×48','m',8.5,8.95,11,'S','lakt','8,50–8,95 kr per meter.')
p('glesp','Glespanel 28×70','m',10,12.5,16,'B',None,'Vanligt butiksläge, inte kontrollerat.')
p('ypan','Ytterpanel 22×145, grundmålad','m',29.4,30.95,38,'S','ypanel','29,40 kr vid större köp.')
p('rasp','Råspont 20×95','m²',115,126,150,'S','raspont','11,95 kr per meter, vilket blir ca 126 kr per m².')
p('lim115','Limträ 115×315','m',560,614,720,'S','limtra','614 kr per meter.')
p('lim90','Limträ 90×225','m',320,358,430,'S','limtra','358 kr per meter.')
p('lim165','Limträ 165×495','m',1150,1400,1900,'B','limtra','Inget butikspris hittat. Uppräknat efter volym från 614 kr för 115×315.')
p('lim115h','Limträ 115×360','m',640,700,830,'B','limtra','Uppräknat efter höjd från 614 kr för 115×315.')
p('lim78','Limträ 78×180','m',210,260,340,'B','limtra','Inget butikspris hittat. Uppräknat efter volym, med tillägg för liten dimension.')
p('st115','Limträstolpe 115×115','m',200,240,300,'B','limtra','Inget butikspris hittat. Uppräknat efter volym från 115×315.')
p('st90','Limträstolpe 90×90','m',131,138,180,'S','pelare','138,33 kr per meter, 131,33 kr vid tio stycken.')
p('st9165','Limträstolpe 90×165','m',225,252,320,'B','limtra','Inget butikspris hittat. Uppräknat efter volym från 115×315.')
p('st1165','Limträstolpe 115×165','m',285,322,400,'B','limtra','Uppräknat efter volym från 115×315.')
p('st165','Limträstolpe 165×165','m',410,461,580,'B','limtra','Uppräknat efter volym från 115×315.')
p('lim18','Limträ 115×180','m',310,351,430,'B','limtra','Uppräknat efter volym från 115×315.')
p('lim16','Limträ 165×225','m',560,629,780,'B','limtra','Uppräknat efter volym från 115×315.')
p('band','Stålband till vindkryss','m',15,25,45,'B','band','Bygghemma: 371 kr för 25 m i den tunnare dimensionen 25×1. Husets band blir bredare.')
p('spann','Spännhylsa och fäste till stålband','st',50,80,140,'B',None,'Vanligt butiksläge, inte kontrollerat.')
p('gspik','Extra spik till skivorna i gavlarna','st',200,300,500,'B',None,'En kartong. Vanligt butiksläge, inte kontrollerat.')
p('kortl','Kortlingar och lång skruv till snörasskydd','m',15,27,50,'B',None,'Regel 45×95 och två skruvar per konsol.')
p('drag','Dragstag av stål med spännhylsa, ett kryss','st',450,700,1200,'B',None,'Inget pris hittat. Två stag, fyra fästen och två spännhylsor.')
p('gbes','Balkskor, stolpskor och plåt till glasstommen','st',1800,2700,4500,'B',None,'Inget pris hittat. Fyra stolpskor, åtta balkbeslag och plåten i den glidande skarven.')
p('lim66','Limträ 66×80, reglar mellan stolpar','m',95,130,190,'B','limtra','Inget butikspris hittat. Uppräknat efter volym, med tillägg för liten dimension.')
p('tbsko','Balksko till takbjälke','st',45,75,130,'B',None,'Vanligt butiksläge, inte kontrollerat. Med ankarspik.')
p('osb','OSB-skiva 11 mm','m²',72,80,95,'S',None,'Hornbach: 239 kr per skiva om 3 m².')
p('spgolv','Golvspånskiva 22 mm','m²',110,135,170,'B',None,'Vanligt butiksläge, inte kontrollerat.')
p('gips','Gipsskiva 13 mm','m²',38,41,52,'S','gips','119 kr per skiva om 2,88 m², 109 kr vid större köp.')
p('vatskiva','Våtrumsskiva','m²',140,160,210,'S',None,'Hornbach: 359 kr per skiva om 2,25 m².')
p('beslag','Balkskor, vinklar och bult','m²',25,45,80,'B',None,'Per m² bjälklag eller tak.')
p('fast','Skruv, spik, tejp och fog','m²',25,45,70,'B',None,'Per m² byggd yta. Småsaker som sällan syns i en offert.')
kat('Isolering och tätskikt')
p('i195','Isolering 195 mm','m²',129,145,165,'S','iso','129–165 kr per m² beroende på märke.')
p('i145','Isolering 145 mm','m²',75,83.9,100,'S','iso','Hornbach: 83,90 kr per m².')
p('i95','Isolering 95 mm','m²',55,66,80,'B','iso','Mellan priset för 45 och 145 mm.')
p('i45','Isolering 45 mm','m²',35,45,58,'B','iso','Vanligt butiksläge, inte kontrollerat.')
p('angsp','Ångspärr 0,2 mm','m²',6,7.4,11,'S',None,'Bauhaus: 499 kr per rulle om 67,5 m².')
p('vindd','Vindskydd','m²',11,13.1,20,'L','vind','983 kr per rulle om 75 m².')
p('papp','Underlagspapp till tak','m²',35,50,70,'S',None,'Hornbach: 749 kr per rulle om 15 m².')
kat('Tak och plåt')
p('panna','Takpanna i lertegel, Vittinge T11','st',27.21,34,38,'L','tegel','34 kr hos Bygghemma. Bauhaus 27,21 kr.')
p('nock','Nockpannor med tätning','m',280,400,560,'B',None,'Inget pris hittat.')
p('fascia','Vit takfot och vindskiva, målad','m',90,150,230,'B',None,'Två brädor och foder per meter.')
p('spalt','Luftspalt i taket','m²',30,45,65,'B',None,'Skiva eller läkt som håller spalten öppen.')
p('ranna','Hängränna med krokar','m',110,160,240,'S',None,'Själva rännan kostar ca 70 kr per meter. Krokar, gavlar och skarvar tillkommer.')
p('stup','Stuprör med svep och utkastare','m',75,110,170,'S',None,'Rör 2,5 m kostar 135–249 kr. Svep och böjar tillkommer.')
p('tstege','Takstege','m',1330,1400,1700,'S','stege','1 995 kr för 1,5 m hos Bauhaus, 3 299 kr för 2,4 m hos Byggmax.')
p('snoras','Snörasskydd för tegeltak','m',410,600,840,'S','snor','Byggahus: 2 039 kr för ca 5 m utan frakt. Bauhaus: 1 895 kr för 2,5 m.')
p('plat','Beslagsplåt, bockad och lackerad','m',250,450,800,'B',None,'Inget pris hittat. Beror på form och metall.')
kat('Fönster, dörrar och glas')
p('fonL','Fönster 1,5–3,4 m², trä, 3-glas','st',14000,21000,29000,'B','fonster','Uppräknat efter yta från fönstret på 12 886 kr.')
p('fonM','Fönster 1–1,9 m², trä, 3-glas','st',10500,13500,18000,'L','fonster','Från 12 886 kr för ett fönster med två lufter.')
p('fonS','Fönster under 1 m², trä, 3-glas','st',5500,8000,11500,'B','fonster','Nedräknat efter yta från fönstret på 12 886 kr.')
p('spr','Spröjs, per fönster','st',500,1200,2500,'B',None,'Löstagbar i låga spannet, fast i höga.')
p('takfon','Takfönster 55×118 med plåt, 3-glas, solcellsmotor','st',12375,14000,17500,'B','takf','Från 12 375 kr för minsta storleken, från 15 205 kr i paketet Solo 7. Priset för just 55×118 är uppskattat.')
p('morkl','Mörkläggningsgardin till takfönster','st',900,2200,3800,'B',None,'Inget svenskt pris hittat. Handdragen i låga spannet, med solcell i höga.')
p('tfsats','Isolering, virke och tätning till takfönster','st',700,1300,2200,'B',None,'Vanligt butiksläge, inte kontrollerat.')
p('ydorr','Glasad ytterdörr i trä','st',5495,19000,38000,'S','ydorr','5 495 kr för en enkel dörr och 16 234 kr för en modell med spröjs. Massiva trädörrar kostar mer.')
p('las','Lås, trycke och gångjärn','st',1200,2500,5500,'B',None,'Vanligt butiksläge, inte kontrollerat.')
p('idorr','Innerdörr, spegeldörr i furu','st',1500,2263,6000,'L','dorr','2 263 kr för en massiv dörr med tre speglar.')
p('karm','Karm till innerdörr','st',600,799,1300,'S',None,'Bauhaus: ca 799 kr.')
p('trycke','Trycke i mässing','st',350,750,1800,'B',None,'Vanligt butiksläge, inte kontrollerat.')
p('skbes','Skjutdörrsbeslag','st',1200,2500,5000,'B',None,'Inget pris hittat.')
p('halvr','Halvrunt fönster, 3-glas','st',5000,11000,19000,'B','fonster','Inget pris hittat. Specialform, brukar kosta mer än ett rakt fönster.')
p('takglas','Isolerglas till tak, härdat och laminerat','m²',2600,4300,7500,'B',None,'Inget svenskt pris hittat. Glaset ska klara 4,7 kN snö per m² närmast nya huset, därför är det höga priset höjt. Två glasmästare behöver lämna pris.')
p('vaggglas','Isolerglas till vägg, härdat','m²',1700,2900,4500,'B','laholm','Inget pris per m² hittat. Ett helt uterum på 15 m² med samma sorts glas kostar 189 995 kr.')
p('tprofil','Glasningsprofil till tak, lister och tätning','m²',800,1500,2500,'B',None,'Inget pris hittat. Räknat per m² tak.')
p('vprofil','Glasningslister till väggar','m²',300,600,1000,'B',None,'Inget pris hittat.')
p('pardorr','Glasad pardörr, 150×210','st',9000,17000,30000,'B','pard','Enkeldörren i samma serie kostar 7 690 kr. Pardörren är räknad som drygt två.')
p('skjutp','Skjutparti 2,7 × 2,05 m','st',15895,58000,171699,'S','skjut2','15 895 kr i aluminium hos Hornbach och 171 699 kr i trä hos Bygghemma. Troligt pris är ett enklare parti i trä.')
p('undermark','Solskydd under glastak','m²',700,1300,2400,'B',None,'Inget pris hittat. Vävdukar på vajer i låga spannet.')
p('motor','Motor med fjärrkontroll','st',2500,4000,7000,'S','motor','Guiden anger från 4 000 kr.')
p('lucka','Öppningsbar taklucka med motor','st',5500,9000,15000,'B',None,'Inget pris hittat.')
kat('Ytskikt')
p('ocker','Fasadfärg till trä','liter',150,184,200,'S','ocker','Ockra kostar 1 841 kr per 10 liter.')
p('vfarg','Väggfärg, helmatt','liter',65,129.5,200,'S','vfarg','1 295 kr per 10 liter för Beckers. Hornbachs egen kostar 749 kr och Alcro 1 799 kr.')
p('lackf','Snickerifärg','liter',150,240,380,'B',None,'Vanligt butiksläge, inte kontrollerat.')
p('spack','Spackel, remsor och slip','m²',8,14,25,'B',None,'Per m² vägg.')
p('sspont','Slätspont till innertak','m²',319,360,420,'L','slat','420 kr hos Bygghemma, 319 kr hos Hornbach.')
p('pspont','Pärlspont 15×95','m²',330,439,520,'L','parl','8 720 kr per paket om 20 m².')
p('blist','Bröstlist, sockel och överliggare','m',55,95,160,'B',None,'Tre lister per meter vägg.')
p('fgolv','Massivt furugolv','m²',330,425,650,'L','golv','425 kr per m².')
p('gunder','Underlag, lim och olja till trägolv','m²',60,110,170,'B',None,'Per m² golv.')
p('tplatta','Terrakottaplatta','m²',299,1100,2200,'S','terra','Fabriksgjord klinker från 299 kr. Handgjord platta i utländska butiker motsvarar 750–2 200 kr.')
p('tfix','Fix, fog och behandling till terrakotta','m²',130,220,350,'B',None,'Fix, fog, olja och vax per m².')
p('mosaik','Klinkermosaik till våtrumsgolv','m²',835,995,2450,'S','mosaik','995 kr hos Bygghemma, 836–2 455 kr hos Hornbach.')
p('zellige','Kakel, handgjord typ','m²',400,850,1600,'S','zell','Zellige till kök och dusch. Slätt vitt kakel kostar mindre.')
p('kfix','Fix, fog och kantlist','m²',60,100,160,'B',None,'Per m² kakel eller klinker.')
p('tat','Tätskikt med lim, remsor och manschetter','m²',150,230,340,'S',None,'Folie 2 290 kr per rulle, membran 999–1 090 kr och manschetter från 100 kr.')
p('sockel','Golvsockel, furu','m',35,65,110,'B',None,'Vanligt butiksläge, inte kontrollerat.')
p('foder','Dörr- och fönsterfoder','m',28,48,85,'B',None,'Vanligt butiksläge, inte kontrollerat.')
p('smyg','Smyg och fönsterbänk','st',450,850,1700,'B',None,'Per fönster.')
p('slip','Slipa och olja trägolv','m²',250,380,550,'B',None,'Arbete och olja. Inget pris hittat i den här genomgången.')
kat('El')
p('elmat','Material per elpunkt','st',150,240,420,'B',None,'Dosa, rör, kabel och uttag eller strömställare.')
p('elrum','Kabelvägar och fast kabel','m²',70,120,190,'B',None,'Per m² boyta.')
p('elcen','Elcentral med jordfelsbrytare','st',6000,9500,15000,'B',None,'Inget pris hittat.')
p('elkab','Matarkabel','m',90,160,260,'B',None,'Inget pris hittat.')
p('natag','Större huvudsäkring hos elnätsbolaget','st',0,4500,15000,'B',None,'Beror på dagens säkring. Kontrollera med elnätsbolaget.')
p('lampT','Taklampa','st',700,1800,4000,'B',None,'Beror helt på smak.')
p('lampV','Vägglampa','st',400,1000,2200,'B',None,'Beror helt på smak.')
kat('Vatten, värme och ventilation')
p('tapp','Rör och fördelare per tappställe','st',1100,1900,2900,'B',None,'Rör-i-rör, skåp och kopplingar.')
p('lack','Fuktsensor med avstängningsventil till kök','st',2500,4500,9000,'B','svatten','Källan gäller kravet, inte priset. Inget pris hittat.')
p('avl','Avloppsrör inomhus med delar','m',90,170,280,'B',None,'Ljudisolerade rör i höga spannet.')
p('gbrunn','Golvbrunn med ram','st',900,2200,4500,'B',None,'Inget pris hittat.')
p('gvror','Golvvärmerör med skenor','m²',110,180,391,'S','gvp','Ett färdigt paket kostar 3 519 kr för 9 m², 391 kr per m², med reglering. Lösa rör i en platta kostar mindre.')
p('gvford','Fördelare, shunt och termostater','st',14000,20095,27000,'S','gvh','Komplett paket från Roth för fem rum.')
p('shunt','Egen värmekrets med shunt','st',4200,5595,8500,'S','gvh','5 595 kr hos Hornbach.')
p('radi','Radiator med ventil','st',1100,2600,4800,'S','rad','Vattenburna element från 748 kr. Större modeller och ventiler tillkommer.')
p('vpump','Värmepump luft-vatten med innedel','st',92000,118000,140000,'L','vp','Guiden anger 130 000–200 000 kr på plats, varav 25–35 procent är arbete.')
p('vptill','Fundament, tank, rör och expansionskärl','st',8000,14000,22000,'B','vp','Ryms i guidens totalpris.')
p('ftxag','FTX-aggregat','st',38400,43100,52000,'L','ftx','38 400–43 100 kr för aggregat i rätt storlek.')
p('kanal','Ventilationskanal med delar','m',110,190,300,'B',None,'Isolerad där den går i kallt utrymme.')
p('don','Ventilationsdon','st',250,450,800,'B',None,'Vanligt butiksläge, inte kontrollerat.')
p('ljud','Ljuddämpare, galler och takhuv','st',4000,7500,12000,'B',None,'Hela satsen till ett hus.')
kat('Badrum och tvätt')
p('wcstol','Toalettstol','st',3256,3925,7000,'S','wc','3 256–4 716 kr för Nautic.')
p('hand','Tvättställ med ekhylla','st',2500,6000,12000,'B',None,'Inget pris hittat.')
p('bbland','Tvättställsblandare i mässing','st',1200,2800,5500,'B',None,'Inget pris hittat. Satt under köksblandaren.')
p('dset','Takduschset i mässing','st',3500,8000,15000,'B',None,'Inget pris hittat.')
p('dvagg','Duschvägg i klarglas','st',5199,5600,9630,'S','dvagg','5 199–9 630 kr.')
p('badsm','Spegel, krokar och handdukstork','st',2000,4500,9000,'B',None,'Vanligt butiksläge, inte kontrollerat.')
p('elgv','Elgolvvärme med termostat','m²',750,1100,1500,'L','gv','Guiden anger 750–1 500 kr per m² på plats.')
kat('Kök och snickerier')
p('stomme','Skåpstomme, 60 cm','st',1145,1900,2923,'S','skap','1 145–2 195 kr hos Hornbach och 2 923 kr för ett skåp från IKEA, med enkel lucka.')
p('lucka1','Målad ramlucka eller lådfront, måttgjord','st',700,2000,3800,'B','kok','Inget styckpris hittat. Bygger på att måttgjorda luckor höjer ett kök från ca 10 000 till 20 000 kr per meter.')
p('kpanel','Täcksida eller pärlspontpanel','st',500,1200,2400,'B',None,'Per panel, ca 0,5 m².')
p('knopp','Knopp eller handtag i mässing','st',80,190,380,'B',None,'Vanligt butiksläge, inte kontrollerat.')
p('ladb','Låda med dämpat beslag','st',400,750,1200,'B',None,'Vanligt butiksläge, inte kontrollerat.')
p('ekskiva','Bänkskiva i ek, 3,02 m','st',2755,3500,3799,'S','ek','3 095–3 799 kr hos Hornbach, 2 995 kr hos Bauhaus.')
p('ho','Porslinsho','st',7339,9500,17679,'L','ho','7 339–17 679 kr.')
p('kbland','Köksblandare','st',2600,5495,9236,'L','bland','1 360–9 236 kr. Troligt pris är en modell med utdragbar pip.')
p('kylsk','Kylskåp, integrerat, 178 cm','st',7000,9995,17000,'S','kyl','9 995 kr.')
p('frys','Frysskåp, integrerat, 178 cm','st',7500,11000,18000,'B','kyl','Inget pris hittat. Satt strax över kylskåpet.')
p('ugn','Inbyggnadsugn','st',4500,8000,16000,'B',None,'Inget pris hittat i den här genomgången.')
p('hallf','Induktionshäll med fläkt','st',7995,12995,29995,'S','hall','7 995 och 12 995 kr hos IKEA, 22 995 kr för Electrolux, 29 995 kr för den dyraste.')
p('diskm','Diskmaskin, integrerad','st',5500,6995,13000,'S',None,'Electrolux 6 995 kr.')
p('lack','Droppskydd och vattenlarm','st',300,700,1500,'B',None,'Enligt sökutdrag krävs det vid installation från 2026.')
p('virke','Snickerivirke och skivor','m²',300,520,850,'B','gard','MDF, furu och ek per m² snickeriyta.')
p('besl','Beslag och gångjärn','st',2000,4500,8000,'B','gard','Till ett platsbyggt skåp.')
p('trappL','Svängd trappa med räcke, 16 steg','st',30000,55000,85000,'L','trappa','Guiden anger 30 000–80 000 kr för L-trappa och 50 000–150 000 kr för platsbyggd.')
p('trappS','Fast lofttrappa, 11 steg','st',15000,30000,50000,'L','trappa','Guiden anger 15 000–50 000 kr för en rak trätrappa.')
p('racke','Räcke i trä','m',500,1000,1900,'B','trappa','Ståndare, stolpar och handledare per meter.')
kat('Byggplats och frakt')
p('stallh','Hyra av ställning, per omgång','st',10000,16000,26000,'S','stall','Forum: 25 000 kr för en hel villa i en månad, med montering.')
p('cont','Container för byggavfall, hämtad och tömd','st',3500,5500,8500,'B',None,'Inget pris hittat. Priset beror på vikt och sortering.')
p('bod','Bod och toalett','månad',2000,3500,5500,'S','bod','Forum: ca 4 000 kr per månad för en personalbod.')
p('strom','Byggström','månad',600,1200,2200,'B',None,'Centraler och förbrukning. Mest på vintern.')
p('fors','Byggförsäkring','st',4000,8000,15000,'B',None,'Inget pris hittat. Fråga ditt försäkringsbolag.')
p('avf','Hyra av avfuktare och byggvärme','månad',2500,4500,8000,'B',None,'Inget pris hittat.')
p('frakt','Frakt av byggmaterial, per leverans','st',900,1900,3499,'S','parl','Bygghemma tar från 3 499 kr för panelen. Bygghandeln kör ofta billigare.')
p('kran','Kranbil, halv dag','st',5000,7500,11000,'B',None,'Inget pris hittat.')
p('fram','Framkörning, per tillfälle','st',400,500,600,'L','tim','Guiden anger 400–600 kr.')
kat('Trädgård')
p('gras','Gräsfrö eller färdigt gräs','m²',12,35,70,'B',None,'Frö i låga spannet, rullgräs i höga.')
p('vaxt','Växter','st',2500,8000,20000,'B',None,'Beror helt på smak.')
