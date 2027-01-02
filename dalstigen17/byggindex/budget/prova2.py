# Interaction test: own price, own measure, cheaper option, deselected post and own work, compared with Python. argv[1] = recalc.py
import sys,json,subprocess; sys.path.insert(0,'.')
from openpyxl import load_workbook
import rader as X, sjalv as SJ; from priser import PR
u=json.load(open('ut.json')); T='/tmp/claude-0/s/708776666246/scratchpad/index/budget/prov.xlsx'; OF=dict(A=.05,B=.15,C=.08,D=.12,E=.12,F=.15,G=.05,H=.05,I=.05)
def rad(ws,v): return next(r for r in range(4,700) if ws[f'A{r}'].value==v)
key=next(x['q'] for x in X.RAD if x['kod']=='C1.01'); EGET=['C9.03','C11.03','G1.06','F10.01','H1.04','C14.18']
for alla in (0,1):
    wb=load_workbook('../Budget_Dalstigen_17.xlsx'); ws=wb['Priser']; ws[f"G{rad(ws,u['pid']['sn'])}"]=800; ws=wb['Mängder']; ws[f"F{rad(ws,u['qid'][key])}"]=160
    ws=wb['Billigare val']; [ws.__setitem__(f"G{rad(ws,k)}",1) for k in ('G1','C11')]; wb['Poster'][f"C{u['prad']['C14']}"]=0
    B=wb['Budget']; [B.__setitem__(f"K{rad(B,k)}",1) for k in EGET]; O=wb['Översikt']; O[f"B{rad(O,'Räkna med att ni gör alla Ja själva, 1/0')}"]=alla
    wb.save(T); print(subprocess.run(['python3',sys.argv[1],T,'240'],capture_output=True,text=True).stdout[:48].replace('\n',' '))
    w=load_workbook(T,data_only=True); O=w['Översikt']; V=w['Billigare val']; qv={k:v['v'] for k,v in X.Q.items()}; qv[key]=160; S={}; alt={k:V[f'E{rad(V,k)}'].value for k in ('G1','C11')}; eg=[]
    for r in X.RAD:
        p=PR[r['p']]; pris=800 if r['p']=='sn' else p['li']; n=qv[r['q']]*r['atg'][1]*(1+r['spill']); c=n*pris; S[r['post']]=S.get(r['post'],0)+c; d=SJ.dom(r)
        if d and d[0]!='Nej' and (r['kod'] in EGET or (alla and d[0]=='Ja')) and u['meta'][r['post']]['prio']!='senare' and r['post']!='C14':
            a=1 if d[0]=='Ja' else .6; h=p['enh']=='h'; eg.append((r['post'],(c if h else c*r['ad'])*a,(n if h else SJ.EGNA_TIM[r['kod']])*a*(1.5 if a==1 else 2)))
    f=lambda k: alt[k]/S[k] if k in alt else 1
    ps=[k for k in S if u['meta'][k]['prio']!='senare' and k!='C14']; sp={k:S[k]-alt[k] for k in alt}; e=sum(b*f(k) for k,b,_ in eg); t_=sum(t*f(k) for k,_,t in eg)
    t=(sum(S[k] for k in ps)-sum(sp.values()))*1.08+sum(S[k]*OF[k[0]] for k in ps)-sum(sp[k]*OF[k[0]] for k in sp)-e
    ok=abs(O['B13'].value-t)<1 and abs(O['F32'].value-e)<1 and abs(O['D32'].value-t_)<.5
    print('alla Ja' if alla else 'valda rader','ark',round(O['B13'].value),'python',round(t),'| sparat',round(O['F32'].value),round(e),'| er tid',round(O['D32'].value,1),round(t_,1),'| rader',O['B32'].value,'av',len(eg),'| rot',round(O['B39'].value),'OK' if ok else 'FEL')
