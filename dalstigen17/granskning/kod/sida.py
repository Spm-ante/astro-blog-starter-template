import json
F=json.load(open('fig.json')); K=json.load(open('kost.json')); css=open('sida/fig.css').read()
def bar(n,a,d,mx=10): return f'<div class="mn"><b>{n}</b><div><i class="ba" style="width:{a/mx*100:.0f}%"></i><span>{str(a).replace(".",",")} h</span></div><div><i class="bd" style="width:{d/mx*100:.0f}%"></i><span>{str(d).replace(".",",")} h</span></div></div>'
sol=''.join(bar(*r) for r in (('21 mars',2.0,4.9),('5 maj',4.0,6.8),('21 juni',6.6,9.5),('15 september',1.8,4.4)))
T=[('','A i dag','A med isolerat mellanhus','B vinkel','C i rad','D öster'),
('Sol i glasrummet, 21 mars','2,0 h','inget glasrum','4,0 h','5,9 h','4,9 h'),
('Sol i glasrummet, 21 juni','6,6 h','inget glasrum','6,5 h','9,7 h','9,5 h'),
('Vägen till sovrummen','genom glasrummet','isolerat rum','isolerad länk','länk genom badrummet','isolerad länk'),
('Går att bygga i etapper','nej','nej','ja','ja','ja'),
('Schakt','44 m³','44 m³','13 m³','36 m³','17 m³'),
('Träd som fälls','0','0','2','5','4'),
('Till tomtgräns','4,9 m','4,9 m','4,1 m','4,7 m','4,2 m'),
('Till grannens hus','8,9 m','8,9 m','6,3 m','3,5 m','18,7 m'),
('Trolig kostnad','6,07 mkr','5,85 mkr','5,84 mkr','inte räknad','5,84 mkr'),
('Omdöme','Ändra','Reserv','Tvåa','För nära grannen','Förordas')]
T=[(r[0],r[5],*r[1:5]) for r in T]
tab='<table><thead><tr>'+''.join(f'<th class="{"name" if i==0 else "vald" if i==1 else ""}">{c}</th>' for i,c in enumerate(T[0]))+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td class="{"name" if i==0 else "vald" if i==1 else ""}">{c}</td>' for i,c in enumerate(r))+'</tr>' for r in T[1:])+'</tbody></table>'
sma=''.join(f'<figure>{F[k]}<figcaption><b>{n}</b> {t}</figcaption></figure>' for k,n,t in (('lA','A i dag.','Glasrum mellan husen.'),('lA+','A med mellanhus.','Tegeltak och fönster i stället för glastak.'),('lB','B vinkel.','Nya huset vrids och flyttar närmare.'),('lC','C i rad.','Nya huset väster om lilla huset.'),('lD','D öster.','Nya huset vrids ett kvarts varv.')))
ID=[('Ändra','Glasrummet mellan husen','Det skuggas av nya huset, får snön från dess tak på sig och är enda vägen till sovrummen. Därför måste det hållas varmt hela vintern, ungefär 7 000 kWh värme om året. På söderfasaden kan det vara ett färdigt uterum utan värme.'),
('Ändra','Bjälklaget över vardagsrummet','Reglar 45 × 220 över 4,85 m sviktar 1,6 mm per 100 kg. Riktvärdet är högst 1,5. Lättbalkar på 300 mm ger 0,6 mm. De bygger 8 cm mer, och det ryms i läge D men knappast i läge A där huset redan ligger vid högsta höjden.'),
('Ändra','Nockbalken','Fritt över 8 m krävs limträ på ungefär 14 × 50 cm. Med stöd på hallväggen räcker 11,5 × 27 cm. Väggen finns redan, men den måste ritas som bärande hela vägen ner.'),
('Ändra','Dagsljuset','Uppskattat 47 % av ytan i sovrum, kök och vardagsrum når kravnivån. Hälften behövs. Ett takfönster vardera i sovrum 1 och 2 och ett bredare köksfönster mot norr ger 64 % i läge A och 59 % i läge D. Räkna med omkring 60 000 kr.'),
('Ändra','Terrakotta i uterummet','Utan värme behövs frosttålig klinker där. Terrakottan blir kvar i hall och förhall.'),
('Behåll','Planen i nya huset','Rummens storlek, trappan och hallen fungerar. Hela planen går att återanvända i läge D.'),
('Behåll','Skåpväggen i vardagsrummet','4,7 m full höjd är husets största förvaring. Den hamnar mot lilla huset, där det ändå inte finns något att titta på.'),
('Behåll','Duschrum ovanför tvätten','Rören går rakt upp. Det är det billigaste stället för ett badrum på övervåningen.'),
('Behåll','Kyl och frys i nordöstra hörnet','Bara 4 m från förhallen med matkassarna. Från trappan i nya huset blir det 6 m i läge D mot 11 m i dag.'),
('Behåll','Förhallen på lilla huset','Ljus, rätt placerad och oberoende av resten. Kostar 392 000 kr och kan byggas först eller sist.'),
('Behåll','Lofttrappan','Den ger loftet en riktig användning. Räkna loftet som extra sovplats, inte som ett sovrum till.'),
('Behåll','Öppet till nock, tunn takfot och snickarglädje','Det är husets karaktär. Snickarglädjen i gaveln kostar 11 000 kr.'),
('Vänta','Nytt duschrum i lilla huset','164 000 kr för något som redan fungerar. Kan göras när som helst.')]
ide=''.join(f'<li class="{dict(Ä="i1",B="i2",V="i3")[a[0]]}"><b class="d">{a}</b><div><h3>{b}</h3><p>{c}</p></div></li>' for a,b,c in ID)
kr=''.join(f'<li><span>{t}</span><b>{("+" if v>0 else "−")+str(abs(v))}</b></li>' for t,v in K['D']['rader'])
html=f'''<!DOCTYPE html><html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Granskning av huset</title>
<meta name="claude:search" content="Arkitektgranskning av en tillbyggnad till ett äldre hus. Jämför fem lägen för det nya huset med sol, snö, schakt, avstånd och kostnad, visar flygfoto, skalenliga planer och sektioner och ger ett omdöme per idé. Avslutas med tre beslut.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400..700&display=swap">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fffefa,#1a1613);--ink:light-dark(#211b15,#f3ecdf);--soft:light-dark(#5d5348,#c3b7a5);--rule:light-dark(#ddd2bf,#453b31)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
{css.replace("--ink:#211b15;","").replace("--golv:#f6efe0","--golv:light-dark(#f6efe0,#3a3128)").replace("--mob:#e3d6bd","--mob:light-dark(#e3d6bd,#574a3c)").replace("--mark:#cdbfa3","--mark:light-dark(#cdbfa3,#5d5041)").replace("--larm:#c8371f","--larm:light-dark(#c8371f,#ff8264)")}
svg text.k{{fill:#211b15}}
*{{box-sizing:border-box;min-width:0}}html{{scroll-padding-top:20px}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 "Familjen Grotesk",system-ui,sans-serif;overflow-x:clip}}
.band{{padding:clamp(36px,5vw,76px) max(5vw,16px)}}.in{{max-width:1240px;margin:auto}}
h1{{font-size:clamp(34px,4.6vw,52px);line-height:1.05;margin:0 0 .5em;font-weight:700;text-wrap:balance}}h2{{font-size:clamp(27px,3.2vw,38px);line-height:1.1;margin:0 0 .5em;text-wrap:balance}}h3{{font-size:19px;line-height:1.25;margin:0}}
p{{margin:0 0 1em;max-width:66ch}}a{{color:inherit}}figure{{margin:0}}figcaption{{font-size:15px;line-height:1.4;color:var(--soft);margin-top:8px;max-width:70ch}}figcaption b{{color:var(--ink)}}svg{{width:100%;height:auto;display:block}}
.top{{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);background:#8d3524;color:#fff}}.top>div{{padding:clamp(32px,4.5vw,72px) clamp(20px,4vw,60px) clamp(32px,4.5vw,72px) max(5vw,16px);align-self:center}}.top p{{color:#fdeee6}}.top figure{{align-self:stretch}}.top svg{{height:100%;min-height:340px}}
.top ul{{list-style:none;margin:1.4em 0 0;padding:0}}.top li{{border-top:1px solid #ffffff59;padding:9px 0;display:flex;justify-content:space-between;gap:20px}}.top li b{{white-space:nowrap}}
.tva{{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:clamp(24px,4vw,56px);align-items:center}}.tva.o{{grid-template-columns:minmax(0,5fr) minmax(0,7fr)}}
.oc{{background:#e2a83b;color:#211b15;--ink:#211b15;--soft:#46371a;--rule:#b98118;--golv:#fdf3dc;--mob:#ecd39c;--mark:#b98f43;--larm:#a82713;--hn:#fff0c9}}
.plan{{display:grid;grid-template-columns:minmax(0,18.6fr) minmax(0,9.4fr);gap:24px;align-items:end;margin:28px 0 36px}}.vit{{background:var(--bg)}}
.mn{{display:grid;grid-template-columns:8.2em minmax(0,1fr);column-gap:12px;padding:10px 0;border-top:1px solid var(--rule)}}.mn b{{grid-row:span 2;align-self:center}}.mn div{{display:flex;align-items:center;gap:8px;height:24px}}.mn i{{height:16px;border-radius:0 3px 3px 0}}.mn span{{white-space:nowrap;font-size:15px}}.ba{{background:var(--soft);opacity:.55}}.bd{{background:var(--hn)}}.ny2 i{{display:inline-block;width:14px;height:14px;margin-right:6px;vertical-align:-1px}}
.sma{{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:18px;margin:26px 0 34px}}
.scroll{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;min-width:820px;font-size:16px}}th,td{{text-align:left;padding:10px 12px;border-bottom:1px solid var(--rule);vertical-align:top}}th{{font-weight:700}}.name{{font-weight:600}}td.vald,th.vald{{background:#e2a83b;color:#211b15}}tbody tr:last-child td{{font-weight:700}}
.ide{{list-style:none;padding:0;margin:26px 0 0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:48px}}.ide li{{display:grid;grid-template-columns:5.2em minmax(0,1fr);gap:14px;padding:16px 0;border-top:1px solid var(--rule)}}.ide p{{margin:4px 0 0;font-size:16px}}.d{{font-size:16px;padding:2px 0;align-self:start}}.i1 .d{{color:var(--larm)}}.i3 .d{{color:var(--soft)}}
.kr{{list-style:none;padding:0;margin:0}}.kr li{{display:flex;justify-content:space-between;gap:20px;padding:9px 0;border-top:1px solid var(--rule)}}.kr b{{white-space:nowrap;flex:none}}.kr li:last-child{{border-top:3px solid var(--ink);font-size:20px;font-weight:700}}
.bes{{background:#8d3524;color:#fff}}.bes ol{{margin:28px 0 0;padding:0;list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:36px}}.bes li{{border-top:3px solid #fff;padding-top:14px}}.bes h3{{font-size:23px;margin-bottom:8px}}.bes p{{color:#fdeee6;margin:0}}
.not ul{{padding-left:1.1em;margin:0}}.not li{{margin-bottom:.55em;max-width:66ch}}
@media(max-width:900px){{.top,.tva,.tva.o,.plan{{grid-template-columns:minmax(0,1fr)}}.top figure{{order:-1}}.top>div{{padding-inline:max(5vw,16px)}}.ide,.bes ol{{grid-template-columns:minmax(0,1fr)}}.sma{{grid-template-columns:repeat(2,minmax(0,1fr))}}.plan figure+figure{{max-width:420px}}}}
@media(max-width:600px){{table{{font-size:14px}}.scroll .name{{position:sticky;left:0;width:36vw;background:var(--bg)}}.ide li{{grid-template-columns:minmax(0,1fr);gap:2px}}svg text{{font-size:28px!important}}.foto text{{font-size:30px!important}}.sek text{{font-size:30px!important}}.plan figure+figure text{{font-size:26px!important}}}}
</style></head><body>
<header class="top"><div><h1>Flytta nya huset åt öster och ge glasrummet solen</h1>
<p>Jag har prövat varje idé mot detaljplan, byggregler, sol, snö, mark, vardag och kostnad. Rummen håller. Läget gör det inte: nya huset står i söder och tar solen från det rum som skulle bli finast.</p>
<p>Mitt förslag är att vrida samma hus ett kvarts varv och ställa det öster om lilla huset, med en kort isolerad länk emellan.</p>
<ul><li><span>Sol i glasrummet i mars</span><b>2,0 → 4,9 timmar</b></li><li><span>Värme till glasrummet</span><b>7 000 kWh → ingen</b></li><li><span>Trolig kostnad</span><b>6,07 → 5,84 mkr</b></li></ul></div>
<figure class="foto">{F['foto'].replace('xMidYMid meet','').replace('role="img"','role="img" preserveAspectRatio="xMidYMid slice"',1)}</figure></header>

<section class="band"><div class="in tva"><figure class="sek">{F['sekA']}<figcaption>Dagens förslag i genomskärning, söder till vänster. Skala lika i höjd och längd.</figcaption></figure>
<div><h2>Tre problem i dagens läge hänger ihop</h2>
<p><b>Skuggan.</b> En klar marsdag ligger glasrummet i skugga mitt på dagen. Nya huset är 7,5 m högt och står söder om det.</p>
<p><b>Snön.</b> Den rasar från taket och driver ihop mot väggen. Närmast huset blir lasten ungefär 5,7 kN/m², mot 1,6 på ett vanligt tak. Därför går det inte att använda ett färdigt uterum där.</p>
<p><b>Vägen.</b> Glasrummet är enda vägen mellan kök och sovrum. Det måste vara varmt varje dag på vintern, och inget av husen blir helt förrän allt är byggt.</p></div></div></section>

<section class="band oc"><div class="in"><h2>Samma hus, vridet ett kvarts varv</h2>
<p>Planen i nya huset är oförändrad. Hallen hamnar mot lilla huset, vardagsrummet får söderläge och söder om lilla huset blir det plats för en solig gård.</p>
<div class="plan"><figure>{F['planD']}<figcaption>Entréplan. Länken går från köket rakt in i hallen, tre steg ner.</figcaption></figure><figure>{F['planU']}<figcaption>Övervåningen, större skala. Streckat är två nya takfönster.</figcaption></figure></div>
<div class="tva"><figure class="sek">{F['sekD']}<figcaption>Genomskärning från väster till öster. Huset följer marken, så stödmuren i söder behövs inte.</figcaption></figure>
<div><h3>Det du vinner</h3><p>Uterum på söderfasaden, 8,9 timmar sol på gården i maj mot 5,8 i dag, och 6 m mellan trappa och kylskåp mot 11. Huset blir ungefär 5,6 m högt i planens mening. Gränsen är 6,0 och i dag ligger vi på 5,8–6,1.</p>
<h3>Det du förlorar</h3><p>Fyra träd fälls. Köksfönstren mot öster får nya husets vägg 1,5 m bort och morgonsolen i maj minskar från 3,9 till 2,4 timmar. Loftfönstret åt samma håll tappar utsikten. Grunden blir upp till 1,5 m hög i nordöstra hörnet.</p></div></div></div></section>

<section class="band"><div class="in tva o"><div><h2>Soltimmar i glasrummet en klar dag</h2><p class="ny2"><span><i class="ba"></i>Läget i dag</span> &nbsp; <span><i class="bd"></i>Läge D</span></p>{sol}</div>
<div><h3>Så är det räknat</h3><p>Solens bana, husens volymer, marken runt om och 42 träd som jag läst av från flygfotot. Träden är den svagaste delen: höjd och läge är uppskattade. Skillnaden mellan lägena är säkrare än timmarna i sig.</p><p>De höga tallarna i sydväst står hos grannen och tar kvällssolen i alla lägen. Dem kan vi inte räkna bort.</p><p>Ett glasrum i sol blir varmt, ungefär 6–9 kW en klar sommardag. Luckor och skugga behövs även i det nya läget.</p></div></div></section>

<section class="band" style="padding-top:0"><div class="in"><h2>Fem lägen, samma prov</h2><p>Jag sökte igenom 3 835 lägen som klarar fyra meter till gränsen. Fyra var värda att räkna på, plus ett sätt att rädda dagens läge.</p>
<div class="sma">{sma}</div><div class="scroll">{tab}</div></div></section>

<section class="band" style="padding-top:0"><div class="in"><h2>Omdöme per idé</h2><ul class="ide">{ide}</ul></div></section>

<section class="band" style="padding-top:0"><div class="in tva"><div><h2>Kostnaden avgör inte valet</h2><ul class="kr">{kr}<li><span>Skillnad mot i dag, tusen kronor</span><b>−{abs(K['D']['diff'])}</b></li></ul></div>
<div><p>Skillnaden är ungefär 230 000 kr till fördel för D, men osäkerheten är större än så, omkring 400 000 kr åt båda håll. Läge B och ett isolerat mellanhus hamnar på samma summa.</p><p>Det som verkligen sparar pengar är att bygga i etapper. I läge D kan uterummet vänta, 348 000 kr, och förhallen likaså, 392 000 kr. I dagens läge går det inte att vänta med glasrummet.</p><p>Uterum och förhall är tillsammans omkring 23 m². Tillbyggnader upp till 30 m² kan vara fria från bygglov, om kommunen inte räknar området som särskilt värdefullt. Nya huset behöver bygglov i alla lägen.</p><p>Summorna bygger på priserna i din budget. Träd, länk, grundmur och brandskydd är mina egna uppskattningar.</p></div></div></section>

<section class="band not" style="padding-top:0"><div class="in tva"><div><h2>Det här vet jag inte än</h2><ul><li>Exakt var lilla huset står. Kartan kan vara en och en halv meter fel. En nybyggnadskarta, cirka 16 000 kr, avgör det.</li><li>Var berget ligger. Provgropar kostar omkring 20 000 kr.</li><li>Var vatten, avlopp och el går öster om huset.</li><li>Vilken utsikt du vill ha från vardagsrum och uterum.</li><li>Om kommunen godkänner tre steg i länken. Reglerna tillåter det i en tillbyggnad när marken är skäl nog och en ramp går att lägga till senare.</li><li>Snölasten. Jag har antagit 2,0 kN/m² på mark. Konstruktören bekräftar.</li></ul></div>
<div><h3>Regler jag prövat mot</h3><p><a href="https://www.vaxholm.se/download/18.62f7e1a4172a22fbd361043/1591951255777/Dp377_Planbeskrivning.pdf">Detaljplan 377</a>: högst 160 m² byggnadsarea, två våningar, 6 m byggnadshöjd, sadeltak och fyra meter till gräns. Läge D ger ungefär 133 m².</p><p>Boverket om <a href="https://www.boverket.se/sv/byggande/bygglov-rivningslov-marklov-och-anmalan/vad-far-jag-bygga-utan-bygglov/gora-en-tillbyggnad/">tillbyggnad utan bygglov</a>, <a href="https://www.boverket.se/sv/PBL-kunskapsbanken/regler-om-byggande/hygien-halsa-och-miljo/ljusforhallanden/">dagsljus</a>, <a href="https://www.boverket.se/sv/PBL-kunskapsbanken/regler-om-byggande/sakerhet-anvandning/trappor-ramper/">trappor</a> och <a href="https://www.boverket.se/sv/PBL-kunskapsbanken/regler-om-byggande/tillganglighet-och-anvandbarhet/andring/">tillgänglighet vid ändring</a>.</p><p>Flygfoto: Lantmäteriet.</p></div></div></section>

<section class="band bes"><div class="in"><h2>Tre beslut</h2><ol><li><h3>Var ska nya huset stå?</h3><p>Jag förordar D. Vill du behålla dagens läge är ett isolerat mellanhus bättre än glastaket.</p></li><li><h3>Får uterummet vara ouppvärmt?</h3><p>Jag förordar ja. Du använder det från tidig vår till sen höst och slipper värma det på vintern.</p></li><li><h3>Vad byggs först?</h3><p>Jag förordar nya huset och länken först, sedan uterummet och förhallen.</p></li></ol></div></section>
</body></html>'''
open('sida/index.html','w').write(html); print(len(html))
