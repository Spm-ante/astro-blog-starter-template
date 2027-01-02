# Builds the budget workbook. Every cost is a formula: net quantity x consumption x (1 + waste) x unit price
import sys, json, math, datetime; sys.path.insert(0,'..'); sys.path.insert(0,'.')
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.chart import BarChart, Reference
import rader as X, texter as TX_, sjalv as SJ
from priser import PR, KALLA
UT=sys.argv[1] if len(sys.argv)>1 else '../Budget_Dalstigen_17.xlsx'
IDX=json.load(open('gammalt_index.json')); OLD={p['id']:p for p in IDX['poster']}
OF=IDX['of']; GR=IDX['grupper']
META={**{k:dict(del_=v['del'],prio=v['prio'],kx=v['kx'],varfor=v['varfor'],nt=v['nt']) for k,v in OLD.items()},
 'A10':dict(del_='gem',prio='grund',kx=1,varfor='',nt='Bestäm redan i avtalet att besiktningen ska göras och vem som betalar en ny om den inte godkänns.'),
 'C23':dict(del_='nya',prio='val',kx=3,varfor='Hål i taket och plåt mot tegel.',nt='Rummen har redan fönster, men i sovrum 2 når bara 30 procent av golvet kravnivån för dagsljus. Med takfönster blir det 96 procent.'),
 'F18':dict(del_='lilla',prio='val',kx=3,varfor='Bärande yttervägg med okänd uppbyggnad.',nt='Ger bara lite mer dagsljus i siffror, från 46 till 48 procent av köket. Vinsten är ljuset över diskbänken.'),
 'I4':dict(del_='gem',prio='grund',kx=1,varfor='',nt='Fast frakt ingår ofta om en entreprenör köper allt material.')}
META['B4']['varfor']='Slänten är upp till två meter högre än marken vid huset i sydost.'
DEL=dict(nya='Nya huset',vinter='Vinterträdgården',forhall='Förhallen',lilla='Lilla huset',gem='Gemensamt'); PRIO=dict(grund='Nödvändigt',val='Kan väljas bort',senare='Kan vänta')
TYP=dict(M='Material',A='Arbete',K='Maskin',E='Köpt tjänst',T='Avgift'); SAK=dict(T='Taxa',L='Läst pris',S='Sökresultat',B='Egen bedömning'); QS=dict(M='Mätt',R='Räknad',K='Karta',A='Antagen')
INK='1F2A24'; F0='Arial'
f=lambda **k: Font(name=F0,size=k.pop('size',10),**k)
SV,BLA,GRO=f(),f(color='0000FF'),f(color='008000'); FET=f(bold=True); HUV=f(bold=True,color='FFFFFF'); GRA=f(color='6B6B6B',size=9)
HF=PatternFill('solid',fgColor=INK); GUL=PatternFill('solid',fgColor='FFFF00'); LJ=PatternFill('solid',fgColor='F3EFE6'); SUMF=PatternFill('solid',fgColor='E4DCCB')
tunn=Side(style='thin',color='D9D4C8'); tjock=Side(style='medium',color=INK); BOT=Border(bottom=tunn); TOPP=Border(top=Side(style='thin',color=INK),bottom=tunn)
W0=Alignment(vertical='top'); WR=Alignment(vertical='top',wrap_text=True,indent=0); WI=Alignment(horizontal='left',vertical='top',wrap_text=True,indent=1); EI=Alignment(horizontal='left',vertical='top',indent=1); RI=Alignment(vertical='top',horizontal='right'); CE=Alignment(vertical='top',horizontal='center')
KR='#,##0;-#,##0;"–"'; KR2='#,##0.00'; TAL='#,##0.0'; PCT='0%;-0%;"–"'; PCT1='0.0%'
wb=Workbook(); ark={}
def sheet(n,titel,under,widths,frys=None,liggande=True,flik=None):
    ws=wb.create_sheet(n); ark[n]=ws; ws.sheet_view.showGridLines=False
    ws['A1']=titel; ws['A1'].font=f(bold=True,size=16,color=INK); ws['A2']=under; ws['A2'].font=GRA
    ws.row_dimensions[1].height=24
    for i,w in enumerate(widths,1): ws.column_dimensions[L(i)].width=w
    if frys: ws.freeze_panes=frys
    ws.page_setup.orientation='landscape' if liggande else 'portrait'; ws.page_setup.paperSize=9; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0; ws.sheet_properties.pageSetUpPr.fitToPage=True
    ws.page_margins.left=ws.page_margins.right=.4; ws.page_margins.top=ws.page_margins.bottom=.5
    if flik: ws.sheet_properties.tabColor=flik
    return ws
HOG=dict(Budget='C D E F G H K L M R T U V Y Z AA AI AJ AK AL AM AN AO AP',Poster='C D E F G H I J L M N O P Q V',Priser='D E F G H M N',**{'Mängder':'C F','Billigare val':'D E F G H','Göra själv':'C D E F G','Inköpslista':'C E F','Osäkerhet':'C D E F G','Avstämning':'C D E F','Uppföljning':'C D E F G H I J'})
def head(ws,row,H,h=30):
    for i,t in enumerate(H,1):
        c=ws.cell(row,i,t); c.font=HUV; c.fill=HF; c.alignment=Alignment(vertical='center',wrap_text=True,horizontal='right' if L(i) in HOG.get(ws.title,'').split() else 'left',indent=1 if H[i-2:i-1] and L(i-1) in HOG.get(ws.title,'').split() and L(i) not in HOG.get(ws.title,'').split() else 0)
    ws.row_dimensions[row].height=h; ws.print_title_rows=f'{row}:{row}'
def put(ws,ref,v,font=SV,nf=None,al=W0,fill=None,bd=BOT):
    c=ws[ref]; c.value=v; c.font=font; c.alignment=al
    if nf: c.number_format=nf
    if fill: c.fill=fill
    if bd: c.border=bd
    return c
def hojd(ws,row,par,minst=1):   # row height from text length and column width, Arial 10
    n=max([minst]+[sum(max(1,math.ceil(len(s)*1.06/max(1,w))) for s in str(t).split('\n')) for t,w in par if t]); ws.row_dimensions[row].height=round(13.2*n+4,1)
wb.remove(wb.active)
# ---- order of the tabs
O=sheet('Översikt','Budget för Dalstigen 17','Kronor med moms, före rotavdrag. Prisläge december 2026. Kalkyl, inte offert.',[36,15,15,15,15,15,15,15,15,15,15],flik='C08A2B')
B=sheet('Budget','Budget, rad för rad','Material och arbete var för sig, med summa per post. Skriv 1 i den gula kolumnen för det ni gör själva. Med siffrorna 1 och 2 längst till vänster fäller du ihop eller visar raderna under varje post.',
  [8,34,12,11,10,12,14,12,12,42,11,10,12,42,6,12,9,10,9,10,7,11,8,8,11,12,12,38,44,15,15,44,18,17,7,9,9,10,12,12,12,12,26],'C6',flik='C08A2B')
D=sheet('Göra själv','Vad som är rimligt att göra själv','Ja: en händig nybörjare klarar det. Med hjälp: ni gör det mesta och en hantverkare startar, visar och kontrollerar. Välj rader i fliken Budget.',[36,12,16,13,14,14,16,60],'A5',flik='2F6F62')
P=sheet('Poster','Poster','Summa per post från fliken Budget. Skriv 1 eller 0 i den gula kolumnen för att ta med eller välja bort en post. Gör det själv visar om hela posten eller bara delar av den är rimlig.',[7,40,8,12,11,12,14,12,12,12,12,13,12,9,8,11,12,30,17,16,46,8],'D5',flik='C08A2B')
R=sheet('Priser','Prislista','Alla à-priser på ett ställe. Skriv ditt offertpris i den gula kolumnen, så räknas hela budgeten om.',[8,40,9,11,11,11,12,12,17,56,40,12,9,13],'C5',flik='4F6F5C')
Q=sheet('Mängder','Mängder','Allt budgeten räknar på. Skriv måttet från platsen i den gula kolumnen, så räknas budgeten om.',[8,42,11,8,12,11,64],'C5',flik='4F6F5C')
V=sheet('Billigare val','Billigare val','Skriv 1 i den gula kolumnen för att byta. Översikten räknas om.',[7,30,34,13,13,13,9,13,56],'C5',flik='4F6F5C')
K=sheet('Inköpslista','Inköpslista','Allt material i de poster som är med, summerat från fliken Budget. Spill är inräknat.',[8,46,12,9,11,13,46],'C5',flik='4F6F5C')
S=sheet('Osäkerhet','Var osäkerheten finns','Posterna med störst avstånd mellan lågt och högt pris. Börja uppifrån.',[7,38,13,13,13,13,10,46,50],'C5',flik='A3341F')
A=sheet('Avstämning','Skillnad mot det första byggindexet','Det första indexet hade ett klumppris per post. Här syns vad som ändrades när varje post räknades om rad för rad.',[7,42,14,14,13,10,84],'C5',flik='A3341F')
U=sheet('Uppföljning','Uppföljning','Fyll i de gula cellerna när offerter och fakturor kommer. Rad 5 är ett exempel och räknas inte med.',[7,42,13,13,13,13,13,13,13,13,40],'C5',flik='A3341F')
Z=sheet('Källor','Källor och antaganden','',[60,60,30],liggande=True,flik='6B6B6B')
# ---- quantities
qid={k:f'M{i:02d}' for i,k in enumerate(X.Q,1)}; q0=5; q1=q0+len(X.Q)-1; qrow={k:q0+i for i,k in enumerate(X.Q)}
head(Q,4,['Id','Vad','Värde','Enhet','Säkerhet','Mätt på plats','Hur värdet är framtaget'])
for k,v in X.Q.items():
    r=qrow[k]; val=v['v']
    if v['formel']:
        val=v['formel']
        for kk in sorted(X.Q,key=len,reverse=True):
            import re; val=re.sub(rf'(?<![A-Z_]){kk}(?![A-Z_])',f'H{qrow[kk]}',val)
    put(Q,f'A{r}',qid[k]); put(Q,f'B{r}',v['namn'],al=WR); put(Q,f'C{r}',val,SV if v['formel'] else BLA,TAL); put(Q,f'D{r}',v['enh'],al=EI); put(Q,f'E{r}',QS[v['sak']]); put(Q,f'F{r}',None,BLA,TAL,fill=GUL); put(Q,f'G{r}',v['hur'],al=WI); put(Q,f'H{r}',f'=IF(ISNUMBER(F{r}),F{r},C{r})',GRA,TAL)
    hojd(Q,r,[(v['namn'],42),(v['hur'],64)])
Q['H4']='Används'; Q['H4'].font=HUV; Q['H4'].fill=HF; Q['H4'].alignment=Alignment(vertical='center',horizontal='right'); Q.column_dimensions['H'].width=11; Q.auto_filter.ref=f'A4:H{q1}'
QA,QV=f"'Mängder'!$A${q0}:$A${q1}",f"'Mängder'!$H${q0}:$H${q1}"
# ---- rows of the budget (positions needed by the other tabs)
brow=[]; bpost={}; _r=6
for x in X.RAD:
    if x['post'] not in bpost: bpost[x['post']]=_r; _r+=1
    brow.append(_r); _r+=1
b0=6; b1=_r-1; bc=lambda c:f"Budget!${c}${b0}:${c}${b1}"
# ---- prices
pid={k:f'P{i:03d}' for i,k in enumerate(PR,1)}; r=5; prow={}; r0=5
head(R,4,['Id','Vad','Enhet','Lågt','Troligt','Högt','Ditt pris (offert)','Pris som används','Säkerhet','Så är priset satt','Källa','Hämtat','Antal rader','Kostnad i budgeten'],42)
for k,v in PR.items():
    prow[k]=r; put(R,f'A{r}',pid[k]); put(R,f'B{r}',v['namn'],al=WR); put(R,f'C{r}','kr/'+v['enh'])
    for c,a in zip('DEF',('lo','li','hi')): put(R,f'{c}{r}',v[a],BLA,KR2 if v['li']<100 else KR)
    put(R,f'G{r}',None,BLA,KR2 if v['li']<100 else KR,fill=GUL); put(R,f'H{r}',f'=IF(ISNUMBER(G{r}),G{r},E{r})',SV,KR2 if v['li']<100 else KR)
    put(R,f'I{r}','Läst timpris' if v['sak']=='L' and v['enh']=='h' else SAK[v['sak']],al=EI); put(R,f'J{r}',v['not_'],al=WR); c=put(R,f'K{r}',KALLA[v['src']][0] if v['src'] else 'Ingen',al=WR)
    if v['src']: c.hyperlink=KALLA[v['src']][1]; c.font=f(color='1F5FA8',underline='single')
    put(R,f'L{r}','2026-12'); put(R,f'M{r}',f"=COUNTIF({bc('X')},A{r})",GRO,'0'); put(R,f'N{r}',f"=SUMIFS({bc('H')},{bc('X')},A{r})",GRO,KR)
    hojd(R,r,[(v['namn'],40),(v['not_'],56),(KALLA[v['src']][0] if v['src'] else '',40)]); r+=1
r1=r-1; RA=f'Priser!$A${r0}:$A${r1}'; rc=lambda c:f'Priser!${c}${r0}:${c}${r1}'; R.auto_filter.ref=f'A4:N{r1}'
# ---- items
qv0=lambda x:X.Q[x['q']]['v']*x['atg'][1]*PR[x['p']]['li']; post=list(X.POST); p0=5; prad={k:p0+i for i,k in enumerate(post)}; p1=p0+len(post)-1; pc=lambda c:f'Poster!${c}${p0}:${c}${p1}'
# ---- budget
ALTP=('C2','C11','D2','C12','C20','C23','F3','F4','F6','G1'); NALT=len(ALTP); ANR={k:48+i for i,k in enumerate(('sam','gem','mat','pris','rp','rt','pers','ar','alla','andel','tja','thj','helg'))}; an=lambda k:f"'Översikt'!$B${ANR[k]}"
KOLB=['Rad','Vad','Material, kr','Arbetstid, tim','Kr per tim','Arbete, kr','Maskin, tjänst och avgift, kr','Summa, kr','Gör det själv?','Varför eller varför inte','Vi gör det själva 1/0','Er tid, tim','Ni kan spara, kr','Varför raden behövs','Post','Typ','Mängd-id','Netto-mängd','Enhet','Åtgång per enhet','Spill','Antal','Enhet','Pris-id','À-pris','Lågt','Högt','Så är mängden räknad','Så är priset satt','Prisets säkerhet','Mängdens säkerhet','Källa till priset','Byggnadsdel','Prioritet','Med?','Åtgång, låg','Åtgång, hög','Andel arbete för rot','Arbete för rot','Räknas som eget, kr','Räknas som eget, tim','Hantv. timmar som försvinner','Slags arbete']
nk=len(KOLB); head(B,5,KOLB,44); B.print_title_rows='4:5'
for t,c0,c1,fg in (('VAD',1,2,INK),('KOSTNAD',3,8,'8A5A14'),('GÖRA SJÄLV',9,13,'2F6F62'),('SÅ ÄR DET RÄKNAT',14,29,INK),('SÄKERHET OCH KÄLLA',30,32,INK),('URVAL OCH HJÄLPKOLUMNER',33,nk,'6B6B6B')):
    for c in range(c0,c1+1): B.cell(4,c).fill=PatternFill('solid',fgColor=fg); B.cell(5,c).fill=PatternFill('solid',fgColor=fg)
    B.cell(4,c0,t).font=f(bold=True,color='FFFFFF',size=9)
G_J=PatternFill('solid',fgColor='CFE6D6'); G_H=PatternFill('solid',fgColor='F6E3B4'); G_N=PatternFill('solid',fgColor='EFEFEF'); HB=PatternFill('solid',fgColor='E4DCCB')
for k,r in bpost.items():
    for c in range(1,nk+1): B.cell(r,c).fill=HB; B.cell(r,c).border=Border(top=tjock)
    h=lambda c,v,font=FET,nf=KR,al=W0: put(B,f'{c}{r}',v,font,nf,al,HB,Border(top=tjock))
    h('A',k,nf=None); h('B',X.POST[k],nf=None,al=WR)
    for c in 'CDFGHM': h(c,f'=SUMIFS({c}${b0}:{c}${b1},$O${b0}:$O${b1},$A{r})')
    h('L',f'=SUMIFS(L${b0}:L${b1},$O${b0}:$O${b1},$A{r})'); h('I',f"=INDEX({pc('K')},MATCH($A{r},{pc('A')},0))",nf=None,al=CE); hojd(B,r,[(X.POST[k],34)])
for x,r in zip(X.RAD,brow):
    m=META[x['post']]; pr=PR[x['p']]; mp=f'MATCH($X{r},{RA},0)'; lo,li,hi=x['atg']; T_=x['typ']; d=SJ.dom(x); el=x['p'] in ('sn','ma','ro','pl','el','an')
    B.row_dimensions[r].outlineLevel=1
    def b(c,v,font=SV,nf=None,al=W0,fill=None): put(B,f'{c}{r}',v,font,nf,al,fill)
    b('A',x['kod']); b('B',x['namn'],al=WI); kost=f'=V{r}*Y{r}'
    for c in 'CDEFG': b(c,None)
    if T_=='M': b('C',kost,SV,KR)
    elif T_=='A': b('D',f'=V{r}',SV,TAL); b('E',f'=Y{r}',SV,KR); b('F',f'=D{r}*E{r}',SV,KR)
    else: b('G',kost,SV,KR)
    b('H',f'=SUM(C{r},F{r},G{r})',FET,KR)
    for c in 'IJKLM': b(c,None)
    if d:
        b('I',d[0],FET,al=CE,fill={'Ja':G_J,'Med hjälp':G_H,'Nej':G_N}[d[0]]); b('J',d[2],al=WR)
        if d[0]!='Nej':
            tim=f'V{r}' if pr['enh']=='h' else str(SJ.EGNA_TIM[x['kod']]); arb=f'H{r}' if pr['enh']=='h' else f'AM{r}'; and_='1' if d[0]=='Ja' else an('andel')
            b('K',0,BLA,'0',CE,GUL); b('L',f"={tim}*{and_}*{an('tja' if d[0]=='Ja' else 'thj')}",SV,KR); b('M',f'={arb}*{and_}',SV,KR)
            b('AN',f"=M{r}*AI{r}*{'MAX(K%d,%s)'%(r,an('alla')) if d[0]=='Ja' else 'K%d'%r}"+(f"*(1-INDEX('Billigare val'!$G$5:$G${4+NALT},MATCH(O{r},'Billigare val'!$A$5:$A${4+NALT},0))*INDEX('Billigare val'!$F$5:$F${4+NALT},MATCH(O{r},'Billigare val'!$A$5:$A${4+NALT},0))/INDEX('Billigare val'!$D$5:$D${4+NALT},MATCH(O{r},'Billigare val'!$A$5:$A${4+NALT},0)))" if x['post'] in ALTP else ''),SV,KR)
            b('AQ',SJ.KIND[d[1]],al=EI); b('AO',f'=IF(M{r}=0,0,L{r}*AN{r}/M{r})',SV,KR); b('AP',f'=IF(M{r}=0,0,{tim}*{and_}*AN{r}/M{r})',SV,KR)
    b('N',x['varfor'],al=WI); b('O',x['post']); b('P',TYP[T_]); b('Q',qid[x['q']],BLA)
    b('R',f'=INDEX({QV},MATCH(Q{r},{QA},0))',GRO,'[=1]0;#,##0.0'); b('S',X.Q[x['q']]['enh'],al=EI); b('T',li,BLA,'#,##0.###'); b('U',x['spill'],BLA,PCT); b('V',f'=R{r}*T{r}*(1+U{r})',SV,TAL); b('W',pr['enh'],al=EI); b('X',pid[x['p']],BLA)
    b('Y',f"=INDEX({rc('H')},{mp})",GRO,KR2 if pr['li']<100 else KR)
    b('Z',f"=R{r}*AJ{r}*(1+U{r})*IF(ISNUMBER(INDEX({rc('G')},{mp})),Y{r},INDEX({rc('D')},{mp}))",SV,KR); b('AA',f"=R{r}*AK{r}*(1+U{r})*IF(ISNUMBER(INDEX({rc('G')},{mp})),Y{r},INDEX({rc('F')},{mp}))",SV,KR)
    b('AB',x['hur'],al=WI); b('AC',f"=INDEX({rc('J')},{mp})",GRO,al=WR); b('AD',f"=IF(ISNUMBER(INDEX({rc('G')},{mp})),\"Offert\",INDEX({rc('I')},{mp}))",GRO); b('AE','Egen bedömning' if qid[x['q']]=='M01' and T_!='T' else QS[X.Q[x['q']]['sak']]); b('AF',KALLA[pr['src']][0] if pr['src'] else 'Ingen',al=WR)
    if pr['src']: B[f'AF{r}'].hyperlink=KALLA[pr['src']][1]; B[f'AF{r}'].font=f(color='1F5FA8',underline='single')
    b('AG',DEL[m['del_']],al=EI); b('AH',PRIO[m['prio']]); b('AI',f"=INDEX({pc('C')},MATCH(O{r},{pc('A')},0))",GRO,'0',CE); b('AJ',lo,BLA,'#,##0.###'); b('AK',hi,BLA,'#,##0.###'); b('AL',x['ad'],BLA,PCT); b('AM',f'=H{r}*AL{r}',SV,KR)
    hojd(B,r,[(x['namn'],32),(d[2] if d else '',42),(x['varfor'],40),(x['hur'],36),(pr['not_'],42)])
B.sheet_properties.outlinePr.summaryBelow=False; B.page_setup.paperSize=8; B.auto_filter.ref=f'A5:{L(nk)}{b1}'; B.conditional_formatting.add(f'A{b0}:H{b1}',FormulaRule(formula=[f'$AI{b0}&""="0"'],font=Font(color='A9A9A9')))
dv3=DataValidation(type='list',formula1='"1,0"'); B.add_data_validation(dv3); dv3.add(f'K{b0}:K{b1}')
r=b1+1
for c in range(1,nk+1): B.cell(r,c).fill=SUMF; B.cell(r,c).border=Border(top=tjock)
put(B,f'B{r}','Summa för alla poster',FET,fill=SUMF,bd=Border(top=tjock))
for c in ('C','D','F','G','H','L','M','Z','AA','AM','AN','AO','AP'): put(B,f'{c}{r}',f'=SUMPRODUCT(($O${b0}:$O${b1}<>"")*1,{c}{b0}:{c}{b1})',FET,KR,fill=SUMF,bd=Border(top=tjock))
# ---- items
head(P,4,['Post','Vad','Med? 1/0','Material, kr','Arbetstid, tim','Arbete, kr','Maskin, tjänst och avgift, kr','Troligt, kr','Lågt, kr','Högt, kr','Gör det själv?','Er tid för det som går, tim','Ni kan spara, kr','Svårig-het 1–5','Oför-utsett','Oförutsett, kr','Arbete för rot, kr','Grupp','Byggnadsdel','Prioritet','Bra att veta','Antal rader'],44)
gn=dict(GR); pg=None; NP=22
for k in post:
    r=prad[k]; m=META[k]; g=k[0]; bd=TOPP if g!=pg else BOT; pg=g
    def a(c,v,font=SV,nf=None,al=W0,fill=None): put(P,f'{c}{r}',v,font,nf,al,fill,bd)
    a('A',k,FET); a('B',X.POST[k],FET,al=WR); a('C',0 if m['prio']=='senare' else 1,BLA,'0',CE,GUL)
    for c,q in zip('DEFGHIJLMQ',('C','D','F','G','H','Z','AA','L','M','AM')): a(c,f"=SUMIFS({bc(q)},{bc('O')},$A{r})",f(bold=c=='H',color='008000'),KR)
    a('K',f"=IF(COUNTIFS({bc('O')},$A{r},{bc('I')},\"Ja\")+COUNTIFS({bc('O')},$A{r},{bc('I')},\"Med hjälp\")=0,\"Nej\",IF(COUNTIFS({bc('O')},$A{r},{bc('I')},\"Nej\")=0,IF(COUNTIFS({bc('O')},$A{r},{bc('I')},\"Med hjälp\")=0,\"Ja\",\"Med hjälp\"),\"Delvis\"))",FET,al=CE)
    a('N',m['kx'],BLA,'0',CE); a('O',OF[g],BLA,PCT); a('P',f'=H{r}*O{r}',SV,KR); a('R',gn[g],al=WI); a('S',DEL[m['del_']]); a('T',PRIO[m['prio']]); t=' '.join(z for z in (m['varfor'],TX_.NT.get(k,m['nt'])) if z); a('U',t,al=WR); a('V',f"=COUNTIF({bc('O')},$A{r})",GRO,'0',CE); hojd(P,r,[(t,46),(gn[g],28),(X.POST[k],40)])
r=p1+1
for c in range(1,NP+1): P.cell(r,c).fill=SUMF; P.cell(r,c).border=Border(top=tjock)
put(P,f'B{r}','Summa för alla poster',FET,fill=SUMF,bd=Border(top=tjock))
for c in 'DEFGHIJLMPQV': put(P,f'{c}{r}',f'=SUM({c}{p0}:{c}{p1})',FET,KR,fill=SUMF,bd=Border(top=tjock))
P.auto_filter.ref=f'A4:V{p1}'; P.conditional_formatting.add(f'A{p0}:V{p1}',FormulaRule(formula=[f'$C{p0}=0'],font=Font(color='A9A9A9')))
for t,fi in (('Ja',G_J),('Med hjälp',G_H),('Delvis',G_H),('Nej',G_N)):
    for ws,rg in ((P,f'K{p0}:K{p1}'),(B,f'I{b0}:I{b1}')): c0=rg.split(':')[0]; ws.conditional_formatting.add(rg,FormulaRule(formula=[f'{c0}="{t}"'],fill=PatternFill('solid',bgColor=fi.fgColor.rgb)))
dv=DataValidation(type='list',formula1='"1,0"',allow_blank=False); P.add_data_validation(dv); dv.add(f'C{p0}:C{p1}')
# ---- cheaper options
ALT=[('C2','Standardmått utan spröjs',('=5*6500+4*9000+3*4000+18*250+12*4*640','=5*9500+4*14500+3*6000+18*450+12*6*720','=5*13000+4*20000+3*8500+18*800+12*8*850'),'Fönster i standardstorlek kostar mindre, och spröjsen faller bort. Montering och plåt är oförändrade.'),
('C11','Fabriksgjord klinker i terrakottafärg',('=12.1*(299*1.12+130*1.05+1*650)','=12.1*(399*1.12+220*1.05+1.2*760)','=12.1*(650*1.12+350*1.05+1.6*900)'),'Klinker från 299 kr per m² hos Hornbach. Jämna plattor går fortare att lägga.'),
('D2','Fabriksgjord klinker i terrakottafärg',('=26.5*(299*1.12+130*1.05+1*650)','=26.5*(399*1.12+220*1.05+1.2*760)','=26.5*(650*1.12+350*1.05+1.6*900)'),'Samma platta som i hallen.'),
('C12','Rak standardtrappa',('=15000+6*640+3*500','=30000+10*720+5*650','=50000+18*850+9*750'),'Offertas guide anger 15 000–50 000 kr. Kräver mer golvyta och ger mindre plats för skåp under.'),
('C20','Frånluft utan återvinning',('=5000+15*110+4*250+10*800+3000','=9000+25*190+6*450+16*950+7500+3000','=15000+35*300+8*800+26*1200+12000+5000'),'Fläkt, några kanaler och ventiler i fönstren. Högre värmekostnad varje år, och energiberäkningen kan säga nej.'),
('C23','Takfönster som öppnas för hand',('=2*(7859+900+700+450)+2*7*640+2*0.7*500','=2*(9000+1200+1300+850)+2*10*720+2*1*650','=2*(11500+1600+2200+1700)+2*15*850+2*1.6*750'),'Samma fönster utan motor kostar från 7 859 kr hos Bygghemma. Fönstret sitter 2,7 m över golvet och öppnas med stång.'),
('F3','Skjutparti i aluminium',('=15895+8*640','=15895+13*720','=22000+22*850'),'Hornbach säljer ett parti på 2,71 m för 15 895 kr. Ser modernare ut än trä.'),
('F4','Standardluckor som målas',('=14*1145+33*450+8*500+14*400+39.6*80+10.5*300+9.1*3.5*640','=14*1900+33*900+8*900+14*750+39.6*190+10.5*520+9.1*5*720','=14*2923+33*1600+8*1600+14*1200+39.6*380+10.5*850+9.1*7*850'),'Samma stommar, men luckor i standardmått för ca 900 kr styck i stället för 2 000.'),
('F6','Enklare vitvaror',('=5500+6000+3500+7995+4500+600','=7000+7500+4500+7995+5500+1400','=9000+10000+7000+12995+7000+3000'),'Billigaste nivån för varje apparat i prislistan.'),
('G1','Köpta garderober med snickarlister',('=6*2200+4*1500+8*640','=6*3500+4*2000+18*720','=6*5500+4*3500+34*850'),'Offertas guide anger 15 000–25 000 kr för att bygga in standardstommar. Skrivplatsen blir enklare.')]
head(V,4,['Post','Vad','Billigare val','Budget nu','Med det billigare valet','Du sparar','Välj 1/0','Sparas i ditt urval','Varför det blir billigare'],42)
for i,(k,n,c3,why) in enumerate(ALT):
    r=5+i; pr_=prad[k]; put(V,f'A{r}',k,FET); put(V,f'B{r}',X.POST[k],al=WR); put(V,f'C{r}',n,FET,al=WR); put(V,f'D{r}',f'=Poster!H{pr_}',GRO,KR); put(V,f'E{r}',c3[1],BLA,KR); put(V,f'F{r}',f'=D{r}-E{r}',SV,KR); put(V,f'G{r}',0,BLA,'0',CE,GUL); put(V,f'H{r}',f'=F{r}*G{r}*Poster!C{pr_}',SV,KR); put(V,f'I{r}',why,al=WI); put(V,f'J{r}',f'=H{r}*Poster!O{pr_}',GRA,KR); put(V,f'K{r}',f"=(D{r}*Poster!Q{pr_}/Poster!H{pr_})*G{r}*Poster!C{pr_}*F{r}/D{r}",GRA,KR); hojd(V,r,[(why,56),(X.POST[k],30),(n,34)])
v1=4+len(ALT); r=v1+1
for c,t in (('J','Sparat i oförutsett'),('K','Mindre arbete')): V[f'{c}4']=t; V[f'{c}4'].font=HUV; V[f'{c}4'].fill=HF; V[f'{c}4'].alignment=Alignment(wrap_text=True,vertical='center'); V.column_dimensions[c].width=12
for c in range(1,12): V.cell(r,c).fill=SUMF; V.cell(r,c).border=Border(top=tjock)
put(V,f'B{r}','Summa',FET,fill=SUMF,bd=Border(top=tjock))
for c in 'DEFHJK': put(V,f'{c}{r}',f'=SUM({c}5:{c}{v1})',FET,KR,fill=SUMF,bd=Border(top=tjock))
vs=r; dv2=DataValidation(type='list',formula1='"1,0"'); V.add_data_validation(dv2); dv2.add(f'G5:G{v1}')
# ---- purchase list
head(K,4,['Pris-id','Material','Antal','Enhet','À-pris','Kostnad','Används i']); r=5; kat=None; mt=[k for k in PR if any(x['p']==k and x['typ']=='M' for x in X.RAD)]
for k in mt:
    if PR[k]['kat']!=kat:
        kat=PR[k]['kat']; put(K,f'A{r}',kat,FET,fill=LJ); [put(K,f'{c}{r}',None,fill=LJ) for c in 'BCDEFG']; r+=1
    anv=[]; [anv.append(x['post']) for x in X.RAD if x['p']==k and x['typ']=='M' and x['post'] not in anv]
    put(K,f'A{r}',pid[k]); put(K,f'B{r}',PR[k]['namn'],al=WR); put(K,f'C{r}',f"=SUMIFS({bc('V')},{bc('X')},$A{r},{bc('P')},\"Material\",{bc('AI')},1)",GRO,TAL); put(K,f'D{r}',PR[k]['enh'],al=EI); put(K,f'E{r}',f"=INDEX({rc('H')},MATCH(A{r},{RA},0))",GRO,KR2 if PR[k]['li']<100 else KR); put(K,f'F{r}',f'=C{r}*E{r}',SV,KR); put(K,f'G{r}',', '.join(anv),al=WI); hojd(K,r,[(PR[k]['namn'],46),(', '.join(anv),46)]); r+=1
k1=r-1
for c in range(1,8): K.cell(r,c).fill=SUMF; K.cell(r,c).border=Border(top=tjock)
put(K,f'B{r}','Summa material i ditt urval',FET,fill=SUMF,bd=Border(top=tjock)); put(K,f'F{r}',f'=SUM(F5:F{k1})',FET,KR,fill=SUMF,bd=Border(top=tjock)); ksum=r
# ---- uncertainty
qv={k:v['v'] for k,v in X.Q.items()}; kost={k:[0,0,0] for k in post}
for x in X.RAD:
    for i,a_ in enumerate(('lo','li','hi')): kost[x['post']][i]+=qv[x['q']]*x['atg'][i]*(1+x['spill'])*PR[x['p']][a_]
topp=sorted(post,key=lambda k:kost[k][0]-kost[k][2])[:20]; print('utan risktext',[k for k in topp if k not in TX_.RISK])
head(S,4,['Post','Vad','Lågt','Troligt','Högt','Avstånd','Andel av alla avstånd','Vad som avgör','Så får du svaret'],42)
for i,k in enumerate(topp):
    r=5+i; pr_=prad[k]; put(S,f'A{r}',k,FET); put(S,f'B{r}',X.POST[k],FET,al=WR)
    for c,s_ in zip('CDE','IHJ'): put(S,f'{c}{r}',f'=Poster!{s_}{pr_}',GRO,KR)
    put(S,f'F{r}',f'=E{r}-C{r}',FET,KR); put(S,f'G{r}',f'=F{r}/(Poster!$J${p1+1}-Poster!$I${p1+1})',SV,PCT1); a_,b_=TX_.RISK.get(k,('','')); put(S,f'H{r}',a_,al=WI); put(S,f'I{r}',b_,al=WR); hojd(S,r,[(a_,46),(b_,50),(X.POST[k],38)])
# ---- reconciliation
head(A,4,['Post','Vad','Första indexet','Budget','Skillnad','Skillnad, %','Varför det skiljer'])
for i,k in enumerate(post):
    r=5+i; o=OLD.get(k); put(A,f'A{r}',k,FET); put(A,f'B{r}',X.POST[k],al=WR); put(A,f'C{r}',o['li'] if o else 0,BLA,KR); put(A,f'D{r}',f'=Poster!H{prad[k]}',GRO,KR); put(A,f'E{r}',f'=D{r}-C{r}',SV,'+#,##0;-#,##0;"–"'); put(A,f'F{r}',f'=IF(C{r}=0,"ny",E{r}/C{r})',SV,'+0%;-0%;"–"',RI); d=abs(kost[k][1]-(o['li'] if o else 0)); t=TX_.SKILL.get(k,'Nästan samma pris. Uppdelningen bekräftar indexet.' if d<8000 or (o and d/o['li']<.08) else '???'); put(A,f'G{r}',t,al=WI); hojd(A,r,[(t,84),(X.POST[k],42)])
    if t=='???': print('saknar förklaring',k,round(d))
r=5+len(post); a1=r-1
for c in range(1,8): A.cell(r,c).fill=SUMF; A.cell(r,c).border=Border(top=tjock)
put(A,f'B{r}','Summa före samordning och oförutsett',FET,fill=SUMF,bd=Border(top=tjock))
for c in 'CDE': put(A,f'{c}{r}',f'=SUM({c}5:{c}{a1})',FET,KR,fill=SUMF,bd=Border(top=tjock))
put(A,f'F{r}',f'=E{r}/C{r}',FET,'+0.0%;-0.0%;"–"',RI,SUMF,Border(top=tjock))
# ---- follow-up
head(U,4,['Post','Vad','Budget','Offert 1','Offert 2','Offert 3','Beställt','Fakturerat','Kvar att fakturera','Avvikelse mot budget','Anteckning'],42)
for c,v in zip('ABCDEFGHK',['Ex.','Exempel: tak med tegel',265000,289000,254000,271000,254000,120000,'Offert 2 vald. Ställning ingår inte.']): put(U,f'{c}5',v,f(italic=True,color='6B6B6B'),KR if c not in 'ABK' else None,WR if c=='K' else W0)
put(U,'I5','=IF(ISNUMBER(G5),G5-H5,0)',f(italic=True,color='6B6B6B'),KR); put(U,'J5','=IF(ISNUMBER(G5),G5-C5,0)',f(italic=True,color='6B6B6B'),'+#,##0;-#,##0;"–"')
for i,k in enumerate(post):
    r=6+i; put(U,f'A{r}',k,FET); put(U,f'B{r}',X.POST[k],al=WR); put(U,f'C{r}',f'=Poster!H{prad[k]}*Poster!C{prad[k]}',GRO,KR); [put(U,f'{c}{r}',None,BLA,KR,fill=GUL) for c in 'DEFGH']; put(U,f'I{r}',f'=IF(ISNUMBER(G{r}),G{r}-H{r},0)',SV,KR); put(U,f'J{r}',f'=IF(ISNUMBER(G{r}),G{r}-C{r},0)',SV,'+#,##0;-#,##0;"–"'); put(U,f'K{r}',None,BLA,al=WR,fill=GUL); hojd(U,r,[(X.POST[k],42)])
r=6+len(post); u1=r-1
for c in range(1,12): U.cell(r,c).fill=SUMF; U.cell(r,c).border=Border(top=tjock)
put(U,f'B{r}','Summa utan exemplet',FET,fill=SUMF,bd=Border(top=tjock))
for c in 'CGHIJ': put(U,f'{c}{r}',f'=SUM({c}6:{c}{u1})',FET,KR,fill=SUMF,bd=Border(top=tjock))
# ---- overview
def sec(r,t,n=9):
    put(O,f'A{r}',t,f(bold=True,size=12,color=INK),bd=None); O.row_dimensions[r].height=20
def rub(r,H,h=30):
    for i,t in enumerate(H,1):
        c=O.cell(r,i,t); c.font=HUV; c.fill=HF; c.alignment=Alignment(vertical='center',wrap_text=True,horizontal='left' if i==1 else 'right')
    O.row_dimensions[r].height=h
def not_(r,t,col='C',till='E'):
    put(O,f'{col}{r}',t,GRA,al=WI,bd=None); O.merge_cells(f'{col}{r}:{till}{r}'); n=math.ceil(len(t)/(46 if till=='E' else 92)); O.row_dimensions[r].height=max(O.row_dimensions[r].height or 0,round(12.2*n+4,1))
AN=ANR; CT=lambda c:f"Budget!${c}${b1+1}"; SI=lambda c,*kr: f"SUMIFS({bc(c)},{bc('AI')},1"+''.join(f",{bc(a)},{v}" for a,v in kr)+")"
sec(4,'Totalt'); rub(5,['','Ditt urval','Bara det nödvändiga','Utan det som kan vänta','Allt'])
fil={'C':['Nödvändigt'],'D':['Nödvändigt','Kan väljas bort'],'E':None}
def su(col,c):
    if c=='B': return f"SUMPRODUCT({pc(col)},{pc('C')})"
    if c=='E': return f"SUM({pc(col)})"
    return '+'.join(f"SUMIFS({pc(col)},{pc('T')},\"{t}\")" for t in fil[c])
def cond(c): return pc('C') if c=='B' else '1' if c=='E' else '('+'+'.join(f"({pc('T')}=\"{t}\")" for t in fil[c])+')'
rows=['Summa för posterna','Billigare val','Hantverkarens påslag på material','Prisökning till byggstart','Samordning','Oförutsett','Eget arbete','Troligt pris','Lågt','Högt','Antal poster']
for i,n in enumerate(rows):
    r=6+i; tot=n=='Troligt pris'; put(O,f'A{r}',n,FET if tot or i==0 else SV,fill=SUMF if tot else None)
    for c in 'BCDE':
        s0=f'{c}6+{c}7+{c}8+{c}9'
        F=['='+su('H',c),f"=-'Billigare val'!$H${vs}" if c=='B' else 0,f'=({su("D",c)})*$B${AN["mat"]}',f'=({c}6+{c}7+{c}8)*$B${AN["pris"]}',f'=({s0})*$B${AN["sam"]}',f"={su('P',c)}"+(f"-'Billigare val'!$J${vs}" if c=='B' else ''),f"=-{CT('AN')}" if c=='B' else 0,f'=SUM({c}6:{c}12)',
           f"={c}13-{c}11-SQRT(SUMPRODUCT({cond(c)}*({pc('H')}-{pc('I')})^2)+($B${AN['gem']}*{c}6)^2)",f"={c}13+SQRT(SUMPRODUCT({cond(c)}*({pc('J')}-{pc('H')})^2)+($B${AN['gem']}*{c}6)^2)",
           f"=SUM({pc('C')})" if c=='B' else f"=COUNTA({pc('A')})" if c=='E' else '='+'+'.join(f"COUNTIF({pc('T')},\"{t}\")" for t in fil[c])][i]
        put(O,f'{c}{r}',F,f(bold=tot or i==0,color='008000' if i in(0,1,6,10) else '000000',size=12 if tot else 10),KR if i<10 else '0',RI,SUMF if tot else None)
for r,t in ((6,'Från fliken Poster. Ditt urval styrs av den gula kolumnen Med.'),(10,'Entreprenörens planering och ansvar.'),(11,'Störst för mark och lilla huset. Procentsatsen står per post.'),(12,'Det ni har markerat i fliken Budget. Samordning och oförutsett är kvar som buffert.'),(14,'Alla poster blir sällan billiga eller dyra samtidigt, så spannet är smalare än summan av ytterlägena.')): not_(r,t,'F','K')
O.row_dimensions[13].height=20
sec(18,'Material och arbete'); rub(19,['Före samordning och oförutsett','Ditt urval','Bara det nödvändiga','Utan det som kan vänta','Allt'])
for r,n,q in ((20,'Material','D'),(21,'Arbete','F'),(22,'Maskin, tjänst och avgift','G')):
    put(O,f'A{r}',n); [put(O,f'{c}{r}','='+su(q,c),GRO,KR,RI) for c in 'BCDE']
put(O,'A23','Summa',FET,fill=SUMF); [put(O,f'{c}23',f'=SUM({c}20:{c}22)',FET,KR,RI,SUMF) for c in 'BCDE']
put(O,'A24','Hantverkarnas arbetstid, timmar'); [put(O,f'{c}24','='+su('E',c),GRO,KR,RI) for c in 'BCDE']; put(O,'A25','Arbetets andel av summan'); [put(O,f'{c}25',f'={c}21/{c}23',SV,PCT,RI) for c in 'BCDE']
sec(27,'Det ni kan göra själva i ditt urval'); rub(28,['Rimligt att göra själv?','Antal rader','Hantverkarens tid, tim','Er tid, tim','Helger för en person','Ni kan spara, kr'])
for r,t,fk,fi in ((29,'Ja','tja',G_J),(30,'Med hjälp','thj',G_H)):
    put(O,f'A{r}',t,FET,fill=fi); put(O,f'B{r}',f"=COUNTIFS({bc('I')},A{r},{bc('AI')},1)",GRO,KR,RI); put(O,f'D{r}','='+SI('L',('I',f'A{r}')),GRO,KR,RI); put(O,f'C{r}',f'=D{r}/B{AN[fk]}',SV,KR,RI); put(O,f'E{r}',f'=D{r}/B{AN["helg"]}',SV,KR,RI); put(O,f'F{r}','='+SI('M',('I',f'A{r}')),f(bold=True,color='008000'),KR,RI)
put(O,'A31','Allt som går',FET,fill=SUMF); [put(O,f'{c}31',f'=SUM({c}29:{c}30)',FET,KR,RI,SUMF) for c in 'BCDEF']
put(O,'A32','Det ni har valt',FET,fill=GUL); put(O,'B32',f"=SUMPRODUCT(({bc('AN')}>0)*({bc('O')}<>\"\"))",GRO,KR,RI); put(O,'C32',f"={CT('AP')}",GRO,KR,RI); put(O,'D32',f"={CT('AO')}",GRO,KR,RI); put(O,'E32',f'=D32/B{AN["helg"]}',SV,KR,RI); put(O,'F32',f"={CT('AN')}",f(bold=True,color='008000'),KR,RI)
not_(33,'Vid Med hjälp räknar jag med att ni tar över 60 procent av timmarna. Er tid är hantverkarens tid gånger 1,5 eller 2. Verktyg och maskinhyra ingår inte.','A','F')
sec(35,'Rotavdrag för ditt urval')
for r,n,v,nf in ((36,'Arbetskostnad som ger rot',f"=SUMPRODUCT({pc('Q')},{pc('C')})-'Billigare val'!$K${vs}-SUMPRODUCT(({bc('AL')}>0)*({bc('O')}<>\"\"),{bc('AN')})",KR),(37,'30 procent av arbetet',f'=B36*B{AN["rp"]}',KR),(38,'Högsta avdrag',f'=B{AN["rt"]}*B{AN["pers"]}*B{AN["ar"]}',KR),(39,'Rotavdrag','=MIN(B37,B38)',KR),(40,'Att betala efter rot, troligt','=B13-B39',KR)): put(O,f'A{r}',n,FET if r>38 else SV); put(O,f'B{r}',v,FET if r>38 else SV,nf,RI)
not_(36,'Eget arbete ger inget rotavdrag. Material, maskiner och avgifter gör det inte heller.'); not_(39,'Enligt Skatteverket: 30 procent, högst 50 000 kr per person och år. Taket nås även om ni gör mycket själva.')
sec(42,'Är summan rimlig?')
nya=[k for k in post if (META[k]['del_'] in('nya','vinter','forhall') and META[k]['prio']!='senare') or (k[0] in 'AI' and k!='I1')]
put(O,'A43','Nya delar, kr per m² boyta'); lst='+'.join(f'Poster!H{prad[k]}*(1+$B${AN["sam"]}+Poster!O{prad[k]})' for k in nya); put(O,'B43',f'=({lst})/B44',SV,KR,RI); put(O,'A44','Boyta i nya delar, m²'); put(O,'B44',"='Mängder'!H%d+'Mängder'!H%d+'Mängder'!H%d+0.2"%(qrow['BOA'],qrow['TE_V'],qrow['TE_F']),GRO,TAL,RI)
not_(43,'Offerta anger 30 000–50 000 kr per m² för en tillbyggnad med kök eller badrum.')
sec(46,'Antaganden du kan ändra'); rub(47,['Antagande','Värde'],18)
for k,n,v,nf,t in (('sam','Samordning',.08,PCT,'Vanligt är 5–15 procent. Lägre om du håller ihop bygget själv.'),('gem','Gemensam prisosäkerhet',.08,PCT,'Om hela marknaden är dyrare eller billigare än jag tror.'),('mat','Påslag på material',0,PCT,'Offerta: 10–15 procent är vanligt. Jag räknar med att hantverkarens rabatt hos bygghandeln täcker det.'),('pris','Prisökning till byggstart',0,PCT,'Fyll i om bygget startar långt fram.'),('rp','Rotavdrag, andel',.3,PCT,'Skatteverket 2026.'),('rt','Rotavdrag, tak per person och år',50000,KR,'Skatteverket 2026.'),('pers','Antal ägare',1,'0','Fyll i 2 om ni äger huset tillsammans.'),('ar','Antal kalenderår',1,'0','Fyll i 2 om bygget går över ett årsskifte.'),
    ('alla','Räkna med att ni gör alla Ja själva, 1/0',0,'0','Skriv 1 så slipper du markera varje rad med Ja i fliken Budget.'),('andel','Er andel vid Med hjälp',.6,PCT,'Resten är hantverkaren som startar, visar och kontrollerar.'),('tja','Er tid mot hantverkarens, Ja',1.5,'0.0','Min bedömning. En tumregel på Byggahus forum är 50–100 procent mer tid.'),('thj','Er tid mot hantverkarens, Med hjälp',2,'0.0','Samma tumregel, den högre nivån.'),('helg','Arbetstimmar per helg och person',16,'0','Två hela dagar.')):
    r=AN[k]; put(O,f'A{r}',n); put(O,f'B{r}',v,BLA,nf,RI,GUL); not_(r,t,'C','F')
dv4=DataValidation(type='list',formula1='"1,0"'); O.add_data_validation(dv4); dv4.add(f'B{AN["alla"]}')
KH=['Material','Arbetstid, tim','Arbete','Maskin, tjänst och avgift','Troligt','Lågt','Högt','Ni kan spara själva']; KC=list(zip('BCDEFGHI','DEFGHIJM'))
sec(63,'Ditt urval per grupp'); rub(64,['Grupp']+KH); GR0=65
for i,(g,n) in enumerate(GR):
    r=GR0+i; put(O,f'A{r}',f'{g}. {n}')
    for c,s_ in KC: put(O,f'{c}{r}',f"=SUMIFS({pc(s_)},{pc('R')},\"{n}\",{pc('C')},1)",f(bold=c=='F',color='008000'),KR,RI)
r=GR0+len(GR); g1=r-1; put(O,f'A{r}','Summa',FET,fill=SUMF); [put(O,f'{c}{r}',f'=SUM({c}{GR0}:{c}{g1})',FET,KR,RI,SUMF) for c,_ in KC]; not_(r+1,'Lågt och högt per grupp är summan av ytterlägena.','A','I')
r+=3; sec(r,'Ditt urval per byggnadsdel'); rub(r+1,['Byggnadsdel']+KH); d0=r+2
for i,n in enumerate(DEL.values()):
    q=d0+i; put(O,f'A{q}',n)
    for c,s_ in KC: put(O,f'{c}{q}',f"=SUMIFS({pc(s_)},{pc('S')},\"{n}\",{pc('C')},1)",f(bold=c=='F',color='008000'),KR,RI)
r=d0+5; put(O,f'A{r}','Summa',FET,fill=SUMF); [put(O,f'{c}{r}',f'=SUM({c}{d0}:{c}{r-1})',FET,KR,RI,SUMF) for c,_ in KC]
r+=2; sec(r,'Arbetstid per yrke i ditt urval'); rub(r+1,['Yrke','Timmar','Kr per timme','Kostnad','Veckor för en person','Varav Ja, tim','Varav Med hjälp, tim']); h0=r+2; yr=['sn','ma','ro','pl','el','an']
for i,k in enumerate(yr):
    q=h0+i; put(O,f'A{q}',PR[k]['namn']); X_=('X','"%s"'%pid[k]); put(O,f'B{q}','='+SI('D',X_),GRO,KR,RI); put(O,f'C{q}',f'=Priser!H{prow[k]}',GRO,KR,RI); put(O,f'D{q}',f'=B{q}*C{q}',SV,KR,RI); put(O,f'E{q}',f'=B{q}/40',SV,TAL,RI); put(O,f'F{q}','='+SI('D',X_,('I','"Ja"')),GRO,KR,RI); put(O,f'G{q}','='+SI('D',X_,('I','"Med hjälp"')),GRO,KR,RI)
q=h0+len(yr); put(O,f'A{q}','Summa',FET,fill=SUMF); [put(O,f'{c}{q}',f'=SUM({c}{h0}:{c}{q-1})' if c!='C' else None,FET,KR if c!='E' else TAL,RI,SUMF) for c in 'BCDEFG']; not_(q+1,'Antalet timmar är min bedömning. Grävmaskin, arkitekt och konstruktör ligger under Maskin, tjänst och avgift.','A','I')
r=q+3; sec(r,'Hur säkra är priserna?'); rub(r+1,['Prisets säkerhet','Antal rader','Kostnad','Andel']); s0=r+2; SB=[('Taxa','Kommunens beslutade avgift.'),('Offert','Ditt eget pris från fliken Priser.'),('Läst pris','Jag har läst priset på varan eller tjänsten på källans sida.'),('Läst timpris','Timpriset är läst på sidan. Antalet timmar är min bedömning.'),('Sökresultat','Jag har bara sett priset i ett sökresultat, inte på sidan.'),('Egen bedömning','Inget pris hittat, eller uppräknat från något liknande. Byt mot en offert först.')]
for i,(n,t) in enumerate(SB):
    q=s0+i; put(O,f'A{q}',n); put(O,f'B{q}',f"=COUNTIFS({bc('AD')},A{q},{bc('AI')},1)",GRO,KR,RI); put(O,f'C{q}','='+SI('H',('AD',f'A{q}')),GRO,KR,RI); put(O,f'D{q}',f'=C{q}/C{s0+6}',SV,PCT,RI); not_(q,t,'E','I')
q=s0+6; put(O,f'A{q}','Summa',FET,fill=SUMF); [put(O,f'{c}{q}',f'=SUM({c}{s0}:{c}{q-1})',FET,KR if c!='D' else PCT,RI,SUMF) for c in 'BCD']
r=q+2; sec(r,'Så läser du filen')
for i,(t,fo,fi) in enumerate((('Gul cell: fyll i eller ändra',BLA,GUL),('Blå siffra: ett värde jag har skrivit in',BLA,None),('Svart siffra: uträkning på samma flik',SV,None),('Grön siffra: hämtad från en annan flik',GRO,None))): put(O,f'A{r+1+i}',t,fo,fill=fi)
r+=6; sec(r,'Ingår inte')
for i,(n,t) in enumerate(TX_.EJ): put(O,f'A{r+1+i}',n,al=WR); put(O,f'B{r+1+i}',t,al=W0,bd=None); hojd(O,r+1+i,[(n,34)])
slut=r+len(TX_.EJ)
# ---- what can be done yourself, by kind of work
head(D,4,['Slags arbete','Rimligt?','Hantverkarens tid, tim','Er tid, tim','Helger för en person','Ni kan spara, kr','Sparat per egen timme, kr','Tänk på'],32)
TIPS={('mal','Ja'):'Störst besparing med minst risk. Tvätta, skrapa och spackla ordentligt. Ute ska det vara torrt och över fem grader.',('riv','Ja'):'Börja här. Låt inventera asbest innan ni river i lilla huset, och låt behöriga koppla bort el och vatten.',('mark','Ja'):'Spadarbete och plattläggning. Gården och planteringen kan vänta tills ni flyttat in.',('skiv','Ja'):'Gips och OSB på raka väggar. Hyr en skivlyft.',('golv','Ja'):'Kaklet ovanför bänken i köket.',('pan','Med hjälp'):'Störst post bland det som kräver hjälp. Låt en snickare sätta upp de första raderna.',('sni','Med hjälp'):'Montera stommar och skåp själva. Låt en snickare passa in fronter och hörn.',('skiv','Med hjälp'):'Reglar och skivor mot snedtaken på övervåningen.',('iso','Med hjälp'):'Låt någon mäta tätheten innan skivorna sätts upp.',('golv','Med hjälp'):'Fabriksgjord klinker är lättare att lägga än den handgjorda.',('mark','Med hjälp'):'Markvibrator går att hyra. Fallet på dräneringen måste mätas.',('rit','Med hjälp'):'3D-modellen har redan måtten. En byggnadsingenjör granskar.'}
r=5
for v_,fk,fi in (('Ja','tja',G_J),('Med hjälp','thj',G_H)):
    ks=[k for k in SJ.KIND if any(SJ.S.get(x['kod'],('','',''))[:2]==(v_,k) for x in X.RAD)]
    ks.sort(key=lambda k:-sum(qv0(x) for x in X.RAD if SJ.S.get(x['kod'],('','',''))[:2]==(v_,k)))
    r_=r
    for k in ks:
        kk=(('I',f'B{r}'),('AQ',f'A{r}')); put(D,f'A{r}',SJ.KIND[k],FET); put(D,f'B{r}',v_,FET,al=CE,fill=fi); put(D,f'D{r}','='+SI('L',*kk),GRO,KR); put(D,f'C{r}',f"=D{r}/'Översikt'!$B${AN[fk]}",GRO,KR); put(D,f'E{r}',f"=D{r}/'Översikt'!$B${AN['helg']}",GRO,TAL); put(D,f'F{r}','='+SI('M',*kk),f(bold=True,color='008000'),KR); put(D,f'G{r}',f'=IF(D{r}=0,0,F{r}/D{r})',SV,KR); put(D,f'H{r}',TIPS[(k,v_)],al=WI); hojd(D,r,[(TIPS[(k,v_)],58)]); r+=1
    put(D,f'A{r}',f'Summa {v_}',FET,fill=SUMF); [put(D,f'{c}{r}',f'=SUM({c}{r_}:{c}{r-1})' if c in 'CDEF' else (f'=IF(D{r}=0,0,F{r}/D{r})' if c=='G' else None),FET,TAL if c=='E' else KR,fill=SUMF) for c in 'BCDEFGH']; r+=2
put(D,f'A{r}','Regler att känna till',f(bold=True,size=12,color=INK),bd=None); r+=1
for n,t,kl,u in SJ.REGLER:
    put(D,f'A{r}',n,FET,al=WR); put(D,f'B{r}',t,al=WR); D.merge_cells(f'B{r}:G{r}'); c=put(D,f'H{r}',kl,f(color='1F5FA8',underline='single'),al=WI); c.hyperlink=u; hojd(D,r,[(t,84),(n,34)]); r+=1
put(D,f'A{r}','Reglerna har jag bara sett i sökresultat. Läs sidorna och fråga ert försäkringsbolag innan ni börjar.',GRA,bd=None)
# chart: cost per group, split in material / labour / other
hx=slut+3; sec(hx-1,'Underlag till diagrammet'); rub(hx,['Grupp','Material','Arbete','Maskin, tjänst och avgift'])
for i,(g,n) in enumerate(GR):
    q=hx+1+i; put(O,f'A{q}',n,GRA); put(O,f'B{q}',f'=B{GR0+i}/1000',GRA,KR,RI); put(O,f'C{q}',f'=D{GR0+i}/1000',GRA,KR,RI); put(O,f'D{q}',f'=E{GR0+i}/1000',GRA,KR,RI)
ch=BarChart(); ch.type='bar'; ch.grouping='stacked'; ch.overlap=100; ch.gapWidth=55; ch.add_data(Reference(O,min_col=2,max_col=4,min_row=hx,max_row=hx+len(GR)),titles_from_data=True); ch.set_categories(Reference(O,min_col=1,min_row=hx+1,max_row=hx+len(GR)))
from openpyxl.chart.shapes import GraphicalProperties
for s_,c in zip(ch.series,('B9791B','2F6F62','8C8C8C')): s_.graphicalProperties=GraphicalProperties(solidFill=c); s_.graphicalProperties.line.solidFill='FFFFFF'
ch.title='Ditt urval per grupp, tusen kronor'; ch.title.overlay=False; ch.legend.position='b'; ch.legend.overlay=False; ch.roundedCorners=False; ch.x_axis.delete=False; ch.y_axis.delete=False; ch.x_axis.scaling.orientation='maxMin'; ch.y_axis.numFmt='#,##0'; ch.y_axis.number_format='#,##0'; ch.y_axis.majorGridlines.spPr=GraphicalProperties(ln=__import__('openpyxl.drawing.line',fromlist=['LineProperties']).LineProperties(solidFill='E3DED2')); ch.y_axis.crosses='max'
ch.height=11; ch.width=17.5; O.add_chart(ch,'H18')
O.freeze_panes='A4'
# ---- sources
r=4; put(Z,f'A{r}','Så är budgeten gjord',f(bold=True,size=12),bd=None); r+=1
for t in ('Mängderna är mätta i 3D-modellen av huset. Schakten är räknad från Lantmäteriets höjdmodell. Det som är antaget står som Antagen.','Åtgång och arbetstid per enhet är vanliga värden i branschen som jag har satt själv. De har ingen källa och är den svagaste delen av kalkylen.','Priserna är butikspriser och guidepriser med moms. Där inget pris fanns står Egen bedömning, och skälet står bredvid.','Lågt och högt per rad är ytterlägen: både låg åtgång och lågt pris, eller både hög åtgång och högt pris.','Priser från forum är enskilda personers uppgifter och kan vara gamla.'): put(Z,f'A{r}',t,al=WR,bd=None); Z.merge_cells(f'A{r}:C{r}'); hojd(Z,r,[(t,145)]); r+=1
r+=1; [put(Z,f'{c}{r}',t,HUV,fill=HF) for c,t in zip('ABC',('Källa','Adress','Används i priserna'))]; r+=1
for k,(n,u) in KALLA.items():
    anv=[pid[z] for z in PR if PR[z]['src']==k]
    if not anv: continue
    put(Z,f'A{r}',n,al=WR); c=put(Z,f'B{r}',u,f(color='1F5FA8',underline='single',size=9),al=WR); c.hyperlink=u; t=', '.join(anv); put(Z,f'C{r}',t,al=WR); hojd(Z,r,[(n,60),(u,64),(t,30)]); r+=1
for n,u in (('Skatteverket, belopp och procent 2026','https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba89.html'),('Offerta, om- och tillbyggnad','https://offerta.se/guider/bygg-och-renovering/vad-kostar-om-och-tillbyggnation')): put(Z,f'A{r}',n,al=WR); c=put(Z,f'B{r}',u,f(color='1F5FA8',underline='single',size=9),al=WR); c.hyperlink=u; put(Z,f'C{r}','Översikt'); hojd(Z,r,[(n,60),(u,64)]); r+=1
wb.properties.title='Budget Dalstigen 17'; wb.properties.creator=''; wb.save(UT)
json.dump(dict(kost=kost,pid=pid,qid=qid,meta=META,typ=TYP,prad=prad,nya=nya,alt=[(k,n,c3) for k,n,c3,_ in ALT]),open('ut.json','w'),ensure_ascii=False)
print('sparad',UT,len(X.RAD),'rader',len(post),'poster',len(PR),'priser',len(X.Q),'mängder', 'diagramunderlag rad',hx)
