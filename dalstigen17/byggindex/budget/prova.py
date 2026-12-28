# Independent check: recompute everything in Python and compare with the recalculated workbook
import sys, json, math; sys.path.insert(0,'.')
from openpyxl import load_workbook
import rader as X, sjalv as SJ; from priser import PR
u=json.load(open('ut.json')); wb=load_workbook(sys.argv[1] if len(sys.argv)>1 else '../Budget_Dalstigen_17.xlsx',data_only=True); B,P,O,D=wb['Budget'],wb['Poster'],wb['Översikt'],wb['Göra själv']
qv={k:v['v'] for k,v in X.Q.items()}; OF=dict(A=.05,B=.15,C=.08,D=.12,E=.12,F=.15,G=.05,H=.05,I=.05); fel=0; S={}; M=u['meta']
RAD={B[f'A{r}'].value:r for r in range(6,B.max_row+1) if B[f'A{r}'].value}; near=lambda a,b,t=.02: abs((a or 0)-b)<=t
def kolla(ok,*t):
    global fel
    if not ok: fel+=1; print('FEL',*t)
SJV={'Ja':[0,0,0,0],'Med hjälp':[0,0,0,0]}; TYPS={}
for r in X.RAD:
    c=[qv[r['q']]*r['atg'][j]*(1+r['spill'])*PR[r['p']][a] for j,a in enumerate(('lo','li','hi'))]; e=RAD[r['kod']]; h=qv[r['q']]*r['atg'][1]*(1+r['spill']) if PR[r['p']]['enh']=='h' else 0
    kolla(near(B[f'H{e}'].value,c[1]) and near(B[f'Z{e}'].value,c[0]) and near(B[f'AA{e}'].value,c[2]),r['kod'],'pris')
    mat,arb,ovr=(c[1],0,0) if r['typ']=='M' else (0,c[1],0) if r['typ']=='A' else (0,0,c[1]); kolla(near(B[f'C{e}'].value,mat) and near(B[f'F{e}'].value,arb) and near(B[f'G{e}'].value,ovr) and near(B[f'D{e}'].value,h if r['typ']=='A' else 0),r['kod'],'uppdelning')
    s=S.setdefault(r['post'],[0]*8); [s.__setitem__(j,s[j]+v) for j,v in enumerate((*c,c[1]*r['ad'],mat,h if r['typ']=='A' else 0,arb,ovr))]
    d=SJ.dom(r)
    if d and d[0]!='Nej':
        a=1 if d[0]=='Ja' else .6; t=(h or SJ.EGNA_TIM[r['kod']])*a; sp=(c[1] if h else c[1]*r['ad'])*a; kolla(near(B[f'M{e}'].value,sp) and near(B[f'L{e}'].value,t*(1.5 if a==1 else 2)),r['kod'],'själv')
        if M[r['post']]['prio']!='senare': q=SJV[d[0]]; q[0]+=1; q[1]+=t; q[2]+=t*(1.5 if a==1 else 2); q[3]+=sp
for k,s in S.items():
    e=u['prad'][k]
    for v,c in zip(s,'IHJQDEFG'): kolla(near(P[f'{c}{e}'].value,v),'post',k,c)
    for v,c in zip((s[4],s[5],s[6],s[7],s[1]),'CDFGH'): kolla(near(B[f'{c}{RAD[k]}'].value,v),'rubrik',k,c)
def tot(ps):
    li=sum(S[k][1] for k in ps); of=sum(S[k][1]*OF[k[0]] for k in ps); k_=.08*li; dn=math.sqrt(sum((S[k][1]-S[k][0])**2 for k in ps)+k_**2); up=math.sqrt(sum((S[k][2]-S[k][1])**2 for k in ps)+k_**2)
    return li*1.08+of-of-dn, li*1.08+of, li*1.08+of+up
for col,pr in (('C',('grund',)),('B',('grund','val')),('D',('grund','val')),('E',('grund','val','senare'))):
    ps=[k for k in S if M[k]['prio'] in pr]; t=tot(ps); ex=[O[f'{col}{r}'].value for r in (14,13,15)]; ok=all(abs(a-b)<.5 for a,b in zip(t,ex)); kolla(ok,col); up=[sum(S[k][i] for k in ps) for i in (4,6,7,5)]; kolla(all(near(O[f'{col}{r}'].value,v,.1) for r,v in zip((20,21,22,24),up)),col,'uppdelning'); print(col,[f'{round(v):,}' for v in ex],'material, arbete, övrigt, tim',[f'{round(v):,}' for v in up])
for r,k in ((29,'Ja'),(30,'Med hjälp')): v=[O[f'{c}{r}'].value for c in 'BCDF']; kolla(all(near(a,b,.1) for a,b in zip(v,SJV[k])),k,v,SJV[k]); print(k,[round(x) for x in v],'helger',round(O[f'E{r}'].value))
print('flik Göra själv:'); tj=[0,0]
for r in range(5,24):
    v=[D.cell(r,c).value for c in range(1,8)]
    if v[0] and isinstance(v[5],(int,float)): print('  ',[x if isinstance(x,str) else round(x) if x is not None else '' for x in v]); tj[str(v[0]).startswith('Summa')]+=v[5]
kolla(near(tj[0],tj[1],.1) and near(tj[1],O['F31'].value,.1),'summa göra själv',tj,O['F31'].value)
for r in (36,37,38,39,40,43): print(O[f'A{r}'].value,round(O[f'B{r}'].value))
print('fel:',fel)
