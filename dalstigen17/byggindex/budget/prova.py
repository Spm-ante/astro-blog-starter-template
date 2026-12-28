# Independent check: recompute everything in Python and compare with the recalculated workbook
import sys, json, math; sys.path.insert(0,'.')
from openpyxl import load_workbook
import rader as X; from priser import PR
u=json.load(open('ut.json')); wb=load_workbook(sys.argv[1] if len(sys.argv)>1 else '../Budget_Dalstigen_17.xlsx',data_only=True); B,P,O=wb['Budget'],wb['Poster'],wb['Översikt']
qv={k:v['v'] for k,v in X.Q.items()}; OF=dict(A=.05,B=.15,C=.08,D=.12,E=.12,F=.15,G=.05,H=.05,I=.05); fel=0; S={}
for i,r in enumerate(X.RAD):
    c=[qv[r['q']]*r['atg'][j]*(1+r['spill'])*PR[r['p']][a] for j,a in enumerate(('lo','li','hi'))]; e=5+i
    for v,k in zip(c,'POQ'):
        if abs(B[f'{k}{e}'].value-v)>.01: fel+=1; print('fel',r['kod'],k,B[f'{k}{e}'].value,v)
    s=S.setdefault(r['post'],[0,0,0,0]); [s.__setitem__(j,s[j]+c[j]) for j in range(3)]; s[3]+=c[1]*r['ad']
for k,s in S.items():
    e=u['prad'][k]
    for v,c in zip(s,'MLNQ' if False else ('M','L','N','Q')):
        if abs(P[f'{c}{e}'].value-v)>.02: fel+=1; print('fel post',k,c)
def tot(ps):
    li=sum(S[k][1] for k in ps); of=sum(S[k][1]*OF[k[0]] for k in ps); k_=.08*li; dn=math.sqrt(sum((S[k][1]-S[k][0])**2 for k in ps)+k_**2); up=math.sqrt(sum((S[k][2]-S[k][1])**2 for k in ps)+k_**2)
    return li*1.08+of-of-dn, li*1.08+of, li*1.08+of+up, sum(S[k][3] for k in ps)
M=u['meta']
for col,pr in (('C',('grund',)),('B',('grund','val')),('D',('grund','val')),('E',('grund','val','senare'))):
    t=tot([k for k in S if M[k]['prio'] in pr]); ex=[O[f'{col}{r}'].value for r in (13,12,14)]
    ok=all(abs(a-b)<.5 for a,b in zip(t[:3],ex)); fel+=not ok; print(col,'stämmer' if ok else 'FEL',[f'{round(v):,}' for v in ex],[f'{round(v):,}' for v in t])
print('fel:',fel); 
for r in (18,19,20,21,22,25,26): print(O[f'A{r}'].value,round(O[f'B{r}'].value,1))
for r in range(5,107):
    if O[f'A{r}'].value and r>40: print([x if isinstance(x,str) else round(x,2) if x is not None else '' for x in [O.cell(r,c).value for c in range(1,10)]])
V=wb['Billigare val']; [print([x if isinstance(x,str) else round(x) for x in [V.cell(r,c).value for c in (1,3,4,5,6)] if x is not None]) for r in range(5,15)]
K=wb['Inköpslista']; print('inköp',[round(c.value) for c in K['F'] if isinstance(c.value,(int,float))][-1])
