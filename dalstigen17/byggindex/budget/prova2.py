import sys,json,math,subprocess; sys.path.insert(0,'.')
from openpyxl import load_workbook
import rader as X; from priser import PR
u=json.load(open('ut.json')); wb=load_workbook('../Budget_Dalstigen_17.xlsx'); T='/tmp/claude-0/s/708776666246/scratchpad/index/budget/prov.xlsx'
def rad(ws,v): return next(r for r in range(5,200) if ws[f'A{r}'].value==v)
q=[k for k,v in X.Q.items() if k in('FL','VAGG_N','YV')] ; key=next(x['q'] for x in X.RAD if x['kod']=='C1.01')
wb['Priser'][f"G{rad(wb['Priser'],u['pid']['sn'])}"]=800; wb['Mängder'][f"F{rad(wb['Mängder'],u['qid'][key])}"]=160; wb['Billigare val'][f"G{rad(wb['Billigare val'],'G1')}"]=1; wb['Poster'][f"F{u['prad']['C14']}"]=0
wb.save(T); print(subprocess.run(['python3',sys.argv[1],T,'180'],capture_output=True,text=True).stdout[:60])
w=load_workbook(T,data_only=True); O=w['Översikt']
qv={k:v['v'] for k,v in X.Q.items()}; 
dep=[k for k,v in X.Q.items() if v['formel'] and key in v['formel']]; print('ändrad mängd',key,'beroende',dep); qv[key]=160
S={}
for r in X.RAD:
    p=PR[r['p']]; pris=(800,800,800) if r['p']=='sn' else (p['lo'],p['li'],p['hi']); c=[qv[r['q']]*r['atg'][j]*(1+r['spill'])*pris[j] for j in range(3)]; s=S.setdefault(r['post'],[0,0,0]); [s.__setitem__(j,s[j]+c[j]) for j in range(3)]
OF=dict(A=.05,B=.15,C=.08,D=.12,E=.12,F=.15,G=.05,H=.05,I=.05); ps=[k for k in S if u['meta'][k]['prio']!='senare' and k!='C14']
sp=S['G1'][1]-w['Billigare val'][f"E{rad(w['Billigare val'],'G1')}"].value
li=sum(S[k][1] for k in ps); t=(li-sp)*1.08+sum(S[k][1]*OF[k[0]] for k in ps)-sp*.05; print('ark',round(O['B12'].value,1),'python',round(t,1),'andra kolumner',round(O['D12'].value))
for r in range(5,110):
    if O[f'A{r}'].value=='Offert': print('rader med offert',O[f'B{r}'].value)
