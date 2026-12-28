# Builds the budget workbook. Every cost is a formula: net quantity x consumption x (1 + waste) x unit price
import sys, json, math, datetime; sys.path.insert(0,'..'); sys.path.insert(0,'.')
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.chart import BarChart, Reference
import rader as X, texter as TX_
from priser import PR, KALLA
UT=sys.argv[1] if len(sys.argv)>1 else '../Budget_Dalstigen_17.xlsx'
IDX=json.load(open('gammalt_index.json')); OLD={p['id']:p for p in IDX['poster']}
OF=IDX['of']; GR=IDX['grupper']
META={**{k:dict(del_=v['del'],prio=v['prio'],kx=v['kx'],varfor=v['varfor'],nt=v['nt']) for k,v in OLD.items()},
 'A10':dict(del_='gem',prio='grund',kx=1,varfor='',nt='Bestäm redan i avtalet att besiktningen ska göras och vem som betalar en ny om den inte godkänns.'),
 'I4':dict(del_='gem',prio='grund',kx=1,varfor='',nt='Fast frakt ingår ofta om en entreprenör köper allt material.')}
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
HOG=dict(Budget='G I J K N O P Q Z AA AB AC AD',Poster='F G H I J K L M N O P Q R S U',Priser='D E F G H M N',**{'Mängder':'C F','Billigare val':'D E F G H','Inköpslista':'C E F','Osäkerhet':'C D E F G','Avstämning':'C D E F','Uppföljning':'C D E F G H I J'})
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
B=sheet('Budget','Budget, rad för rad','Kostnad = nettomängd × åtgång per enhet × (1 + spill) × à-pris. Filtrera i rubrikraden. Grå rader är bortvalda i fliken Poster.',
  [8,34,6,23,12,9,10,8,10,7,11,8,8,11,12,12,12,42,38,44,15,15,44,18,17,7,9,9,9,12],'C5',flik='C08A2B')
P=sheet('Poster','Poster','Summa per post från fliken Budget. Skriv 1 eller 0 i den gula kolumnen för att ta med eller välja bort en post.',[7,40,30,16,15,8,11,11,11,11,11,12,12,12,9,11,11,9,9,46,9],'C5',flik='C08A2B')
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
b0=5; b1=b0+len(X.RAD)-1; bc=lambda c:f"Budget!${c}${b0}:${c}${b1}"
# ---- prices
pid={k:f'P{i:03d}' for i,k in enumerate(PR,1)}; r=5; prow={}; r0=5
head(R,4,['Id','Vad','Enhet','Lågt','Troligt','Högt','Ditt pris (offert)','Pris som används','Säkerhet','Så är priset satt','Källa','Hämtat','Antal rader','Kostnad i budgeten'],42)
for k,v in PR.items():
    prow[k]=r; put(R,f'A{r}',pid[k]); put(R,f'B{r}',v['namn'],al=WR); put(R,f'C{r}','kr/'+v['enh'])
    for c,a in zip('DEF',('lo','li','hi')): put(R,f'{c}{r}',v[a],BLA,KR2 if v['li']<100 else KR)
    put(R,f'G{r}',None,BLA,KR2 if v['li']<100 else KR,fill=GUL); put(R,f'H{r}',f'=IF(ISNUMBER(G{r}),G{r},E{r})',SV,KR2 if v['li']<100 else KR)
    put(R,f'I{r}','Läst timpris' if v['sak']=='L' and v['enh']=='h' else SAK[v['sak']],al=EI); put(R,f'J{r}',v['not_'],al=WR); c=put(R,f'K{r}',KALLA[v['src']][0] if v['src'] else 'Ingen',al=WR)
    if v['src']: c.hyperlink=KALLA[v['src']][1]; c.font=f(color='1F5FA8',underline='single')
    put(R,f'L{r}','2026-12'); put(R,f'M{r}',f"=COUNTIF({bc('M')},A{r})",GRO,'0'); put(R,f'N{r}',f"=SUMIFS({bc('O')},{bc('M')},A{r})",GRO,KR)
    hojd(R,r,[(v['namn'],40),(v['not_'],56),(KALLA[v['src']][0] if v['src'] else '',40)]); r+=1
r1=r-1; RA=f'Priser!$A${r0}:$A${r1}'; rc=lambda c:f'Priser!${c}${r0}:${c}${r1}'; R.auto_filter.ref=f'A4:N{r1}'
# ---- items
post=list(X.POST); p0=5; prad={k:p0+i for i,k in enumerate(post)}; p1=p0+len(post)-1; pc=lambda c:f'Poster!${c}${p0}:${c}${p1}'
# ---- budget
head(B,4,['Rad','Vad','Post','Postens namn','Typ','Mängd-id','Netto-mängd','Enhet','Åtgång per enhet','Spill','Antal','Enhet','Pris-id','À-pris','Kostnad','Lågt','Högt','Varför raden behövs','Så är mängden räknad','Så är priset satt','Prisets säkerhet','Mängdens säkerhet','Källa till priset','Byggnadsdel','Prioritet','Med?','Åtgång, låg','Åtgång, hög','Andel arbete','Varav arbete'],42)
prev=None; band=False
for i,x in enumerate(X.RAD):
    r=b0+i; ny=x['post']!=prev; prev=x['post']; band=band^ny; m=META[x['post']]; pr=PR[x['p']]; bd=TOPP if ny else BOT; fl=LJ if band else None
    mp=f'MATCH($M{r},{RA},0)'; lo,li,hi=x['atg']; g2=lambda v:'0.##' if v<10 else '#,##0.#'
    def b(c,v,font=SV,nf=None,al=W0): put(B,f'{c}{r}',v,font,nf,al,fl,bd)
    b('A',x['kod'],FET); b('B',x['namn'],FET,al=WR); b('C',x['post']); b('D',X.POST[x['post']],FET if ny else GRA,al=WR); b('E',TYP[x['typ']]); b('F',qid[x['q']],BLA)
    b('G',f'=INDEX({QV},MATCH(F{r},{QA},0))',GRO,'[=1]0;#,##0.0'); b('H',X.Q[x['q']]['enh'],al=EI); b('I',li,BLA,'#,##0.###'); b('J',x['spill'],BLA,PCT); b('K',f'=G{r}*I{r}*(1+J{r})',SV,TAL); b('L',pr['enh'],al=EI); b('M',pid[x['p']],BLA)
    b('N',f"=INDEX({rc('H')},{mp})",GRO,KR2 if pr['li']<100 else KR); b('O',f'=K{r}*N{r}',FET,KR)
    b('P',f"=G{r}*AA{r}*(1+J{r})*IF(ISNUMBER(INDEX({rc('G')},{mp})),N{r},INDEX({rc('D')},{mp}))",SV,KR); b('Q',f"=G{r}*AB{r}*(1+J{r})*IF(ISNUMBER(INDEX({rc('G')},{mp})),N{r},INDEX({rc('F')},{mp}))",SV,KR)
    b('R',x['varfor'],al=WI); b('S',x['hur'],al=WR); b('T',f"=INDEX({rc('J')},{mp})",GRO,al=WR); b('U',f"=IF(ISNUMBER(INDEX({rc('G')},{mp})),\"Offert\",INDEX({rc('I')},{mp}))",GRO); b('V','Egen bedömning' if qid[x['q']]=='M01' and x['typ']!='T' else QS[X.Q[x['q']]['sak']]); b('W',KALLA[pr['src']][0] if pr['src'] else 'Ingen',al=WR)
    if pr['src']: B[f'W{r}'].hyperlink=KALLA[pr['src']][1]; B[f'W{r}'].font=f(color='1F5FA8',underline='single')
    b('X',DEL[m['del_']],al=EI); b('Y',PRIO[m['prio']]); b('Z',f"=INDEX({pc('F')},MATCH(C{r},{pc('A')},0))",GRO,'0',CE); b('AA',lo,BLA,'#,##0.###'); b('AB',hi,BLA,'#,##0.###'); b('AC',x['ad'],BLA,PCT); b('AD',f'=O{r}*AC{r}',SV,KR)
    hojd(B,r,[(X.POST[x['post']],23),(x['namn'],34),(x['varfor'],40),(x['hur'],36),(pr['not_'],42)])
B.page_setup.paperSize=8; B.auto_filter.ref=f'A4:AD{b1}'; B.conditional_formatting.add(f'A{b0}:AD{b1}',FormulaRule(formula=[f'$Z{b0}=0'],font=Font(color='A9A9A9')))
r=b1+1
for c in range(1,31): B.cell(r,c).fill=SUMF; B.cell(r,c).border=Border(top=tjock)
put(B,f'B{r}','Summa för alla rader',FET,fill=SUMF,bd=Border(top=tjock))
for c in ('O','P','Q','AD'): put(B,f'{c}{r}',f'=SUM({c}{b0}:{c}{b1})',FET,KR,fill=SUMF,bd=Border(top=tjock))
# ---- items
head(P,4,['Post','Vad','Grupp','Byggnadsdel','Prioritet','Med? 1/0','Material','Arbete','Maskin','Köpta tjänster','Avgifter','Troligt','Lågt','Högt','Oför-utsett','Oförutsett, kr','Varav arbete','Tim-mar','Svårig-het 1–5','Bra att veta','Antal rader'],42)
gn=dict(GR); pg=None
for k in post:
    r=prad[k]; m=META[k]; g=k[0]; bd=TOPP if g!=pg else BOT; pg=g
    def a(c,v,font=SV,nf=None,al=W0,fill=None): put(P,f'{c}{r}',v,font,nf,al,fill,bd)
    a('A',k,FET); a('B',X.POST[k],FET,al=WR); a('C',gn[g],al=WR); a('D',DEL[m['del_']]); a('E',PRIO[m['prio']]); a('F',0 if m['prio']=='senare' else 1,BLA,'0',CE,GUL)
    for c,t in zip('GHIJK',TYP.values()): a(c,f"=SUMIFS({bc('O')},{bc('C')},$A{r},{bc('E')},\"{t}\")",GRO,KR)
    a('L',f'=SUM(G{r}:K{r})',FET,KR); a('M',f"=SUMIFS({bc('P')},{bc('C')},$A{r})",GRO,KR); a('N',f"=SUMIFS({bc('Q')},{bc('C')},$A{r})",GRO,KR); a('O',OF[g],BLA,PCT); a('P',f'=L{r}*O{r}',SV,KR); a('Q',f"=SUMIFS({bc('AD')},{bc('C')},$A{r})",GRO,KR)
    a('R',f"=SUMIFS({bc('K')},{bc('C')},$A{r},{bc('L')},\"h\")",GRO,'#,##0;-#,##0;"–"'); a('S',m['kx'],BLA,'0',CE); t=' '.join(z for z in (m['varfor'],TX_.NT.get(k,m['nt'])) if z); a('T',t,al=WI); a('U',f"=COUNTIF({bc('C')},$A{r})",GRO,'0',CE); hojd(P,r,[(t,46),(gn[g],30),(X.POST[k],40)])
r=p1+1
for c in range(1,22): P.cell(r,c).fill=SUMF; P.cell(r,c).border=Border(top=tjock)
put(P,f'B{r}','Summa för alla poster',FET,fill=SUMF,bd=Border(top=tjock))
for c in 'GHIJKLMNPQRU': put(P,f'{c}{r}',f'=SUM({c}{p0}:{c}{p1})',FET,KR,fill=SUMF,bd=Border(top=tjock))
P.auto_filter.ref=f'A4:U{p1}'; P.conditional_formatting.add(f'A{p0}:U{p1}',FormulaRule(formula=[f'$F{p0}=0'],font=Font(color='A9A9A9')))
dv=DataValidation(type='list',formula1='"1,0"',allow_blank=False); P.add_data_validation(dv); dv.add(f'F{p0}:F{p1}')
# ---- cheaper options
ALT=[('C2','Standardmått utan spröjs',('=5*6500+4*9000+3*4000+18*250+12*4*640','=5*9500+4*14500+3*6000+18*450+12*6*720','=5*13000+4*20000+3*8500+18*800+12*8*850'),'Fönster i standardstorlek kostar mindre, och spröjsen faller bort. Montering och plåt är oförändrade.'),
('C11','Fabriksgjord klinker i terrakottafärg',('=12.1*(299*1.12+130*1.05+1*650)','=12.1*(399*1.12+220*1.05+1.2*760)','=12.1*(650*1.12+350*1.05+1.6*900)'),'Klinker från 299 kr per m² hos Hornbach. Jämna plattor går fortare att lägga.'),
('D2','Fabriksgjord klinker i terrakottafärg',('=26.5*(299*1.12+130*1.05+1*650)','=26.5*(399*1.12+220*1.05+1.2*760)','=26.5*(650*1.12+350*1.05+1.6*900)'),'Samma platta som i hallen.'),
('C12','Rak standardtrappa',('=15000+6*640+3*500','=30000+10*720+5*650','=50000+18*850+9*750'),'Offertas guide anger 15 000–50 000 kr. Kräver mer golvyta och ger mindre plats för skåp under.'),
('C20','Frånluft utan återvinning',('=5000+15*110+4*250+10*800+3000','=9000+25*190+6*450+16*950+7500+3000','=15000+35*300+8*800+26*1200+12000+5000'),'Fläkt, några kanaler och ventiler i fönstren. Högre värmekostnad varje år, och energiberäkningen kan säga nej.'),
('F3','Skjutparti i aluminium',('=15895+8*640','=15895+13*720','=22000+22*850'),'Hornbach säljer ett parti på 2,71 m för 15 895 kr. Ser modernare ut än trä.'),
('F4','Standardluckor som målas',('=14*1145+33*450+8*500+14*400+39.6*80+10.5*300+9.1*3.5*640','=14*1900+33*900+8*900+14*750+39.6*190+10.5*520+9.1*5*720','=14*2923+33*1600+8*1600+14*1200+39.6*380+10.5*850+9.1*7*850'),'Samma stommar, men luckor i standardmått för ca 900 kr styck i stället för 2 000.'),
('F6','Enklare vitvaror',('=5500+6000+3500+7995+4500+600','=7000+7500+4500+7995+5500+1400','=9000+10000+7000+12995+7000+3000'),'Billigaste nivån för varje apparat i prislistan.'),
('G1','Köpta garderober med snickarlister',('=6*2200+4*1500+8*640','=6*3500+4*2000+18*720','=6*5500+4*3500+34*850'),'Offertas guide anger 15 000–25 000 kr för att bygga in standardstommar. Skrivplatsen blir enklare.')]
head(V,4,['Post','Vad','Billigare val','Budget nu','Med det billigare valet','Du sparar','Välj 1/0','Sparas i ditt urval','Varför det blir billigare'],42)
for i,(k,n,c3,why) in enumerate(ALT):
    r=5+i; pr_=prad[k]; put(V,f'A{r}',k,FET); put(V,f'B{r}',X.POST[k],al=WR); put(V,f'C{r}',n,FET,al=WR); put(V,f'D{r}',f'=Poster!L{pr_}',GRO,KR); put(V,f'E{r}',c3[1],BLA,KR); put(V,f'F{r}',f'=D{r}-E{r}',SV,KR); put(V,f'G{r}',0,BLA,'0',CE,GUL); put(V,f'H{r}',f'=F{r}*G{r}*Poster!F{pr_}',SV,KR); put(V,f'I{r}',why,al=WI); put(V,f'J{r}',f'=H{r}*Poster!O{pr_}',GRA,KR); put(V,f'K{r}',f"=(D{r}*Poster!Q{pr_}/Poster!L{pr_})*G{r}*Poster!F{pr_}*F{r}/D{r}",GRA,KR); hojd(V,r,[(why,56),(X.POST[k],30),(n,34)])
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
    put(K,f'A{r}',pid[k]); put(K,f'B{r}',PR[k]['namn'],al=WR); put(K,f'C{r}',f"=SUMIFS({bc('K')},{bc('M')},$A{r},{bc('E')},\"Material\",{bc('Z')},1)",GRO,TAL); put(K,f'D{r}',PR[k]['enh'],al=EI); put(K,f'E{r}',f"=INDEX({rc('H')},MATCH(A{r},{RA},0))",GRO,KR2 if PR[k]['li']<100 else KR); put(K,f'F{r}',f'=C{r}*E{r}',SV,KR); put(K,f'G{r}',', '.join(anv),al=WI); hojd(K,r,[(PR[k]['namn'],46),(', '.join(anv),46)]); r+=1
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
    for c,s_ in zip('CDE','MLN'): put(S,f'{c}{r}',f'=Poster!{s_}{pr_}',GRO,KR)
    put(S,f'F{r}',f'=E{r}-C{r}',FET,KR); put(S,f'G{r}',f'=F{r}/(Poster!$N${p1+1}-Poster!$M${p1+1})',SV,PCT1); a_,b_=TX_.RISK.get(k,('','')); put(S,f'H{r}',a_,al=WI); put(S,f'I{r}',b_,al=WR); hojd(S,r,[(a_,46),(b_,50),(X.POST[k],38)])
# ---- reconciliation
head(A,4,['Post','Vad','Första indexet','Budget','Skillnad','Skillnad, %','Varför det skiljer'])
for i,k in enumerate(post):
    r=5+i; o=OLD.get(k); put(A,f'A{r}',k,FET); put(A,f'B{r}',X.POST[k],al=WR); put(A,f'C{r}',o['li'] if o else 0,BLA,KR); put(A,f'D{r}',f'=Poster!L{prad[k]}',GRO,KR); put(A,f'E{r}',f'=D{r}-C{r}',SV,'+#,##0;-#,##0;"–"'); put(A,f'F{r}',f'=IF(C{r}=0,"ny",E{r}/C{r})',SV,'+0%;-0%;"–"',RI); d=abs(kost[k][1]-(o['li'] if o else 0)); t=TX_.SKILL.get(k,'Nästan samma pris. Uppdelningen bekräftar indexet.' if d<8000 or (o and d/o['li']<.08) else '???'); put(A,f'G{r}',t,al=WI); hojd(A,r,[(t,84),(X.POST[k],42)])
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
    r=6+i; put(U,f'A{r}',k,FET); put(U,f'B{r}',X.POST[k],al=WR); put(U,f'C{r}',f'=Poster!L{prad[k]}*Poster!F{prad[k]}',GRO,KR); [put(U,f'{c}{r}',None,BLA,KR,fill=GUL) for c in 'DEFGH']; put(U,f'I{r}',f'=IF(ISNUMBER(G{r}),G{r}-H{r},0)',SV,KR); put(U,f'J{r}',f'=IF(ISNUMBER(G{r}),G{r}-C{r},0)',SV,'+#,##0;-#,##0;"–"'); put(U,f'K{r}',None,BLA,al=WR,fill=GUL); hojd(U,r,[(X.POST[k],42)])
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
AN=dict(sam=31,gem=32,mat=33,pris=34,rp=35,rt=36,pers=37,ar=38)
sec(4,'Totalt'); rub(5,['','Ditt urval','Bara det nödvändiga','Utan det som kan vänta','Allt'])
fil={'C':['Nödvändigt'],'D':['Nödvändigt','Kan väljas bort'],'E':None}
def su(col,c,extra=''):   # sum of a column in Poster for a scenario
    if c=='B': return f"SUMPRODUCT({pc(col)},{pc('F')})"
    if c=='E': return f"SUM({pc(col)})"
    return '+'.join(f"SUMIFS({pc(col)},{pc('E')},\"{t}\")" for t in fil[c])
def cond(c): return pc('F') if c=='B' else '1' if c=='E' else '('+'+'.join(f"({pc('E')}=\"{t}\")" for t in fil[c])+')'
rows=['Summa för posterna','Billigare val','Hantverkarens påslag på material','Prisökning till byggstart','Samordning','Oförutsett','Troligt pris','Lågt','Högt','Antal poster']
for i,n in enumerate(rows):
    r=6+i; tot=n=='Troligt pris'; put(O,f'A{r}',n,FET if tot or i==0 else SV,fill=SUMF if tot else None)
    for c in 'BCDE':
        s0=f'{c}6+{c}7+{c}8+{c}9'; own=f"-'Billigare val'!$H${vs}" if c=='B' else '0'
        F=['='+su('L',c),'='+own if c=='B' else 0,f'=({su("G",c)})*$B${AN["mat"]}',f'=({c}6+{c}7+{c}8)*$B${AN["pris"]}',f'=({s0})*$B${AN["sam"]}',f"={su('P',c)}"+(f"-'Billigare val'!$J${vs}" if c=='B' else ''),f'=SUM({c}6:{c}11)',
           f"={c}12-{c}11-SQRT(SUMPRODUCT({cond(c)}*({pc('L')}-{pc('M')})^2)+($B${AN['gem']}*{c}6)^2)",f"={c}12+SQRT(SUMPRODUCT({cond(c)}*({pc('N')}-{pc('L')})^2)+($B${AN['gem']}*{c}6)^2)",
           f"=SUM({pc('F')})" if c=='B' else f"=COUNTA({pc('A')})" if c=='E' else '='+'+'.join(f"COUNTIF({pc('E')},\"{t}\")" for t in fil[c])][i]
        put(O,f'{c}{r}',F,f(bold=tot or i==0,color='008000' if i in(0,1,9) else '000000',size=12 if tot else 10),KR if i<9 else '0',RI,SUMF if tot else None)
O.row_dimensions[12].height=20
for r,t in ((6,'Från fliken Poster. Ditt urval styrs av den gula kolumnen Med.'),(10,'Entreprenörens planering och ansvar.'),(11,'Störst för mark och lilla huset. Procentsatsen står per post.'),(13,'Alla poster blir sällan billiga eller dyra samtidigt, så spannet är smalare än summan av ytterlägena.')): not_(r,t,'F','K')
sec(17,'Rotavdrag för ditt urval')
for r,n,v,nf in ((18,'Arbetskostnad',f"=SUMPRODUCT({pc('Q')},{pc('F')})-'Billigare val'!$K${vs}",KR),(19,'30 procent av arbetet',f'=B18*B{AN["rp"]}',KR),(20,'Högsta avdrag',f'=B{AN["rt"]}*B{AN["pers"]}*B{AN["ar"]}',KR),(21,'Rotavdrag',f'=MIN(B19,B20)',KR),(22,'Att betala efter rot, troligt',f'=B12-B21',KR)): put(O,f'A{r}',n,FET if r>20 else SV); put(O,f'B{r}',v,FET if r>20 else SV,nf,RI)
not_(18,'Bara arbete räknas. Material, maskiner och avgifter ger inget avdrag.'); not_(21,'Enligt Skatteverket: 30 procent, högst 50 000 kr per person och år.')
sec(24,'Är summan rimlig?')
nya=[k for k in post if (META[k]['del_'] in('nya','vinter','forhall') and META[k]['prio']!='senare') or (k[0] in 'AI' and k!='I1')]
put(O,'A25','Nya delar, kr per m² boyta'); lst='+'.join(f'Poster!L{prad[k]}*(1+$B${AN["sam"]}+Poster!O{prad[k]})' for k in nya); put(O,'B25',f'=({lst})/B26',SV,KR,RI); put(O,'A26','Boyta i nya delar, m²'); put(O,'B26',"='Mängder'!H%d+'Mängder'!H%d+'Mängder'!H%d+0.2"%(qrow['BOA'],qrow['TE_V'],qrow['TE_F']),GRO,TAL,RI)
not_(25,'Offerta anger 30 000–50 000 kr per m² för en tillbyggnad med kök eller badrum.')
sec(29,'Antaganden du kan ändra'); rub(30,['Antagande','Värde'],18)
for k,n,v,nf,t in (('sam','Samordning',.08,PCT,'Vanligt är 5–15 procent. Lägre om du håller ihop bygget själv.'),('gem','Gemensam prisosäkerhet',.08,PCT,'Om hela marknaden är dyrare eller billigare än jag tror.'),('mat','Påslag på material',0,PCT,'Offerta: 10–15 procent är vanligt. Jag räknar med att hantverkarens rabatt hos bygghandeln täcker det.'),('pris','Prisökning till byggstart',0,PCT,'Fyll i om bygget startar långt fram.'),('rp','Rotavdrag, andel',.3,PCT,'Skatteverket 2026.'),('rt','Rotavdrag, tak per person och år',50000,KR,'Skatteverket 2026.'),('pers','Antal ägare',1,'0','Fyll i 2 om ni äger huset tillsammans.'),('ar','Antal kalenderår',1,'0','Fyll i 2 om bygget går över ett årsskifte.')):
    r=AN[k]; put(O,f'A{r}',n); put(O,f'B{r}',v,BLA,nf,RI,GUL); not_(r,t)
sec(41,'Ditt urval per grupp'); rub(42,['Grupp','Material','Arbete','Maskin','Köpta tjänster','Avgifter','Troligt','Lågt','Högt'])
for i,(g,n) in enumerate(GR):
    r=43+i; put(O,f'A{r}',f'{g}. {n}')
    for c,s_ in zip('BCDEFGHI','GHIJKLMN'): put(O,f'{c}{r}',f"=SUMIFS({pc(s_)},{pc('C')},\"{n}\",{pc('F')},1)",f(bold=c=='G',color='008000'),KR,RI)
r=43+len(GR); g1=r-1; put(O,f'A{r}','Summa',FET,fill=SUMF); [put(O,f'{c}{r}',f'=SUM({c}43:{c}{g1})',FET,KR,RI,SUMF) for c in 'BCDEFGHI']; not_(r+1,'Lågt och högt per grupp är summan av ytterlägena.','A','I')
r+=3; sec(r,'Ditt urval per byggnadsdel'); rub(r+1,['Byggnadsdel','Material','Arbete','Maskin','Köpta tjänster','Avgifter','Troligt','Lågt','Högt']); d0=r+2
for i,n in enumerate(DEL.values()):
    q=d0+i; put(O,f'A{q}',n)
    for c,s_ in zip('BCDEFGHI','GHIJKLMN'): put(O,f'{c}{q}',f"=SUMIFS({pc(s_)},{pc('D')},\"{n}\",{pc('F')},1)",f(bold=c=='G',color='008000'),KR,RI)
r=d0+5; put(O,f'A{r}','Summa',FET,fill=SUMF); [put(O,f'{c}{r}',f'=SUM({c}{d0}:{c}{r-1})',FET,KR,RI,SUMF) for c in 'BCDEFGHI']
r+=2; sec(r,'Arbetstid i ditt urval'); rub(r+1,['Yrke','Timmar','Kr per timme','Kostnad','Veckor för en person']); h0=r+2; yr=['sn','ma','ro','pl','el','an','gm','ark','kon']
for i,k in enumerate(yr):
    q=h0+i; put(O,f'A{q}',PR[k]['namn']); put(O,f'B{q}',f"=SUMIFS({bc('K')},{bc('M')},\"{pid[k]}\",{bc('Z')},1)",GRO,KR,RI); put(O,f'C{q}',f'=Priser!H{prow[k]}',GRO,KR,RI); put(O,f'D{q}',f'=B{q}*C{q}',SV,KR,RI); put(O,f'E{q}',f'=B{q}/40',SV,TAL,RI)
q=h0+len(yr); put(O,f'A{q}','Summa',FET,fill=SUMF); [put(O,f'{c}{q}',f'=SUM({c}{h0}:{c}{q-1})' if c!='C' else None,FET,KR if c!='E' else TAL,RI,SUMF) for c in 'BCDE']; not_(q+1,'Antalet timmar är min bedömning. Timpriserna är lästa hos Offerta, utom för arkitekt och markarbetare.','A','I')
r=q+3; sec(r,'Hur säkra är priserna?'); rub(r+1,['Prisets säkerhet','Antal rader','Kostnad','Andel']); s0=r+2; SB=[('Taxa','Kommunens beslutade avgift.'),('Offert','Ditt eget pris från fliken Priser.'),('Läst pris','Jag har läst priset på varan eller tjänsten på källans sida.'),('Läst timpris','Timpriset är läst på sidan. Antalet timmar är min bedömning.'),('Sökresultat','Jag har bara sett priset i ett sökresultat, inte på sidan.'),('Egen bedömning','Inget pris hittat, eller uppräknat från något liknande. Byt mot en offert först.')]
for i,(n,t) in enumerate(SB):
    q=s0+i; put(O,f'A{q}',n); put(O,f'B{q}',f"=COUNTIFS({bc('U')},A{q},{bc('Z')},1)",GRO,'#,##0;-#,##0;"–"',RI); put(O,f'C{q}',f"=SUMIFS({bc('O')},{bc('U')},A{q},{bc('Z')},1)",GRO,KR,RI); put(O,f'D{q}',f'=C{q}/C{s0+6}',SV,PCT,RI); not_(q,t,'E','I')
q=s0+6; put(O,f'A{q}','Summa',FET,fill=SUMF); [put(O,f'{c}{q}',f'=SUM({c}{s0}:{c}{q-1})',FET,KR if c!='D' else PCT,RI,SUMF) for c in 'BCD']
r=q+2; sec(r,'Så läser du filen')
for i,(t,fo,fi) in enumerate((('Gul cell: fyll i eller ändra',BLA,GUL),('Blå siffra: ett värde jag har skrivit in',BLA,None),('Svart siffra: uträkning på samma flik',SV,None),('Grön siffra: hämtad från en annan flik',GRO,None))): put(O,f'A{r+1+i}',t,fo,fill=fi)
r+=6; sec(r,'Ingår inte')
for i,(n,t) in enumerate(TX_.EJ): put(O,f'A{r+1+i}',n,al=WR); put(O,f'B{r+1+i}',t,al=W0,bd=None); hojd(O,r+1+i,[(n,34)])
slut=r+len(TX_.EJ)
# chart: cost per group, split in material / labour / other
hx=slut+3; sec(hx-1,'Underlag till diagrammet'); rub(hx,['Grupp','Material','Arbete','Maskin, tjänster och avgifter'])
for i,(g,n) in enumerate(GR):
    q=hx+1+i; put(O,f'A{q}',n,GRA); put(O,f'B{q}',f'=B{43+i}/1000',GRA,KR,RI); put(O,f'C{q}',f'=C{43+i}/1000',GRA,KR,RI); put(O,f'D{q}',f'=(D{43+i}+E{43+i}+F{43+i})/1000',GRA,KR,RI)
ch=BarChart(); ch.type='bar'; ch.grouping='stacked'; ch.overlap=100; ch.gapWidth=55; ch.add_data(Reference(O,min_col=2,max_col=4,min_row=hx,max_row=hx+len(GR)),titles_from_data=True); ch.set_categories(Reference(O,min_col=1,min_row=hx+1,max_row=hx+len(GR)))
from openpyxl.chart.shapes import GraphicalProperties
for s_,c in zip(ch.series,('B9791B','2F6F62','8C8C8C')): s_.graphicalProperties=GraphicalProperties(solidFill=c); s_.graphicalProperties.line.solidFill='FFFFFF'
ch.title='Ditt urval per grupp, tusen kronor'; ch.title.overlay=False; ch.legend.position='b'; ch.legend.overlay=False; ch.roundedCorners=False; ch.x_axis.delete=False; ch.y_axis.delete=False; ch.x_axis.scaling.orientation='maxMin'; ch.y_axis.numFmt='#,##0'; ch.y_axis.number_format='#,##0'; ch.y_axis.majorGridlines.spPr=GraphicalProperties(ln=__import__('openpyxl.drawing.line',fromlist=['LineProperties']).LineProperties(solidFill='E3DED2')); ch.y_axis.crosses='max'
ch.height=11; ch.width=17.5; O.add_chart(ch,'F17')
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
