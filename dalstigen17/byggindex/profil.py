# ground profile north-south through the houses (x = 5 and x = 9), heights above sea level, for the section drawing
import sys, json, numpy as np; sys.path.insert(0,'../tomt')
from scipy.interpolate import RegularGridInterpolator as RG
a=np.load('../tomt/hojdnat.npz'); b=np.load('../tomt/hojdtat.npz'); A=RG((a['Y'],a['X']),a['Z']); B=RG((b['Y'],b['X']),b['Z'])
def z(x,y): return float((B if -19<=y<=12 else A)([[y,x]])[0])
P={str(x):[[round(float(y),1),round(z(x,y),2)] for y in np.arange(-24,17.01,1)] for x in (3,9)}
import poster, material
from index import *
X=poster.X; new=[p for p in X if p['del'] in ('nya','vinter','forhall') and p['prio']!='senare']+[p for p in X if p['g'] in 'AI' and p['id']!='I1']
r=poster.summa(new); print('nya delar, 131 m2 boarea: kr/m2 trolig',round(r[4]/131.4),'spann',round(r[3]/131.4),round(r[5]/131.4),' summa',round(r[4]))
for d in ('nya','vinter','forhall','lilla','gem'): Q=[p for p in X if p['del']==d]; print(d,sum(p['li'] for p in Q))
alt=sum(p['li']-p['alt']['li'] for p in X if 'alt' in p); print('billigare val sparar',alt)
def f(v): return v
json.dump(P,open('profil.json','w'))
d=dict(poster=X,grupper=GR,kallor=SRC,last=LAST,material=material.M,fonster=material.FONSTER,samord=poster.SAMORD,of=poster.OF,yrke=YRKE,pris=R,profil=P)
open('sida/data.js','w').write('window.IDX = '+json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('},{"id"','},\n{"id"').replace('},{"g"','},\n{"g"')+';\n')
