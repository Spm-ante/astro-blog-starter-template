# Writes sida/data.js for the index page from the budget, so that page and workbook always show the same numbers
import sys, json, re; sys.path.insert(0,'.')
import rader as X, texter as T, sjalv as SJ; from priser import PR, KALLA
d=json.load(open('gammalt_index.json')); u=json.load(open('ut.json')); prof=json.load(open('../profil.json')); OLD={p['id']:p for p in d['poster']}
qv={k:v['v'] for k,v in X.Q.items()}; ny=[]; TIM=('sn','ma','ro','pl','el','an','gm','ark','kon'); NYTT={'B4':dict(qty=31,hur='två murar söder och öster om nya huset, högst 1,0 m var'),'A8':dict(hur='fyra gropar till berg, en i varje hörn'),'F2':dict(hur='2,7 m bred, limträbalk 165 × 225 på två nya plintar'),'F6':dict(qty=5,hur='kyl, frys, ugn, häll med inbyggd fläkt och diskmaskin'),'C16':dict(qty=75,enh='punkter',hur='uttag, lampor och strömbrytare, räknat per rum')}; NYA={'C23':dict(qty=2,enh='st',hur='55 × 118 cm, treglas med solcellsmotor',varfor=''),'F18':dict(qty=1,enh='st',hur='1,2 × 1,0 m i stället för dagens 0,8 m',varfor=''),'A10':dict(qty=1,enh='st',hur='en besiktning när allt är klart',varfor=''),'I4':dict(qty=1,enh='st',hur='alla leveranser och besök',varfor='')}
ALT={k:(n,[eval(c[1:]) for c in c3]) for k,n,c3 in u['alt']}
for k,namn in X.POST.items():
    o=OLD.get(k,{}); m=u['meta'][k]; R=[r for r in X.RAD if r['post']==k]; lo=li=hi=arb=egen=0; tim={}; rr=[]; src=[]; dl=[0,0,0,0]; eg={'Ja':[0,0],'Med hjälp':[0,0]}
    for r in R:
        n=qv[r['q']]*(1+r['spill']); pr=PR[r['p']]; c=[n*r['atg'][i]*pr[a] for i,a in enumerate(('lo','li','hi'))]; lo+=c[0]; li+=c[1]; hi+=c[2]; arb+=c[1]*r['ad']; egen+=c[1] if pr['sak']=='B' else 0
        if r['p'] in TIM: tim[r['p']]=tim.get(r['p'],0)+n*r['atg'][1]
        rr.append([r['kod'],r['namn'],round(n*r['atg'][1],2),pr['enh'],pr['li'],round(c[1]),r['varfor'],pr['sak'],r['typ']]); d_=SJ.dom(r); h_=n*r['atg'][1] if pr['enh']=='h' else 0; dl[0 if r['typ']=='M' else 1 if r['typ']=='A' else 2]+=c[1]; dl[3]+=h_ if r['typ']=='A' else 0
        if d_ and (d_[0]!='Nej' or r['typ']=='A'): rr[-1]+=[d_[0],d_[2]]
        if d_ and d_[0]!='Nej': a_=1 if d_[0]=='Ja' else .6; e_=eg[d_[0]]; e_[0]+=(c[1] if h_ else c[1]*r['ad'])*a_; e_[1]+=(h_ or SJ.EGNA_TIM[r['kod']])*a_*(1.5 if a_==1 else 2)
        if pr['src'] and 'b_'+pr['src'] not in src: src.append('b_'+pr['src'])
    z={**(o or NYA[k]),**NYTT.get(k,{})}; p=dict(id=k,g=k[0],namn=namn,qty=z['qty'],enh=z['enh'],hur=z['hur'],lo=round(lo),li=round(li),hi=round(hi),arb=round(arb),tim={a:round(b,1) for a,b in tim.items()},kx=m['kx'],varfor=m['varfor'],pris='A' if all(PR[r['p']]['sak']=='T' for r in R) else 'C' if egen>li/2 else 'B',kalla=src,prio=m['prio'],nt=T.NT.get(k,m['nt']),rader=rr,delat=[round(x) for x in dl],eget=[[round(x,1) for x in eg[z]] for z in ('Ja','Med hjälp')])
    p['del']=m['del_']
    if k in ALT: n_,c=ALT[k]; p['alt']=dict(namn=n_[0].lower()+n_[1:],lo=round(c[0]),li=round(c[1]),hi=round(c[2]),arb=round(arb*c[1]/li))
    ny.append(p)
M={}
for r in X.RAD:
    if r['typ']!='M' or u['meta'][r['post']]['prio']=='senare': continue
    a=M.setdefault(r['p'],[0,0,[]]); n=qv[r['q']]*r['atg'][1]*(1+r['spill']); a[0]+=n; a[1]+=n*PR[r['p']]['li']; r['post'] in a[2] or a[2].append(r['post'])
alla=sum(a[1] for a in M.values()); stor={k:a for k,a in M.items() if a[1]>=15000}; mat=[dict(g=PR[k]['kat'],namn=PR[k]['namn'],best=round(a[0],1) if a[0]<20 else round(a[0]),ut=PR[k]['enh'],pris=PR[k]['li'],kost=round(a[1]),i=a[2]) for k,a in M.items() if k in stor]
ordn=list(dict.fromkeys(p['kat'] for p in PR.values())); mat.sort(key=lambda m:(ordn.index(m['g']),-m['kost']))
kallor=dict(d['kallor']); [kallor.__setitem__('b_'+k,list(v)) for k,v in KALLA.items()]; last=d['last']+['b_'+k for k in KALLA if any(p['src']==k and p['sak'] in 'TL' for p in PR.values())]
yrke={**d['yrke'],'ark':'Arkitekt','kon':'Konstruktör'}; pris={k:[PR[k]['lo'],PR[k]['li'],PR[k]['hi']] for k in d['pris']}
ut=dict(poster=ny,grupper=d['grupper'],kallor=kallor,last=last,material=mat,matalla=round(alla),matn=len(M),fonster=[['Vardagsrum, söder',1,2.0,1.7],['Vardagsrum, väster',2,1.2,1.5],['Trapphus, öster',1,1.0,1.9],['Tvätt, öster',1,.6,1.0],['Tvätt, söder',1,.6,1.0],['Sovrum 1 och 3, väster',2,1.1,1.3],['Sovrum 2, norr',1,1.5,1.1],['Sovrum 1, norr',1,1.2,1.1],['Sovrum 3, söder',1,1.2,1.1],['Dusch, öster',1,.6,1.0],['Takfönster, sovrum 1 och 2',2,.55,1.18]],samord=d['samord'],of=d['of'],yrke=yrke,pris=pris,profil=prof)
open('../sida/data.js','w').write('window.IDX = '+json.dumps(ut,ensure_ascii=False,separators=(',',':')).replace('},{"id"','},\n{"id"').replace('},{"g"','},\n{"g"')+';\n')
print(len(ny),'poster',sum(p['li'] for p in ny),'material',len(mat),'av',len(M),round(sum(m['kost'] for m in mat)),'av',round(alla)); from collections import Counter; print(Counter(p['pris'] for p in ny))
print('mängd i index mot budget:'); 
for p in ny:
    if p['qty']!=1: q={X.Q[r['q']]['namn']+' '+str(round(qv[r['q']],1)) for r in X.RAD if r['post']==p['id']}; print(p['id'],p['namn'],'|',round(p['qty'],1),p['enh'],'|',p['hur'],'|',list(q)[:5])
