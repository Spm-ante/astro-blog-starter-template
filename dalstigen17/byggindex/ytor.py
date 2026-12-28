# Measured surface per zone, material and direction, straight from the 3D model
import sys, json, numpy as np; sys.path.insert(0,'/tmp/claude-0/s/708776666246/scratchpad/v2')
from lib import *; import lib, house, furn
WEB[0]=True; house.build(); n0=set(BUCKETS); furn.build(); R={}
for (l,m),b in BUCKETS.items():
    v,_,_,f=b.arrays(); n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])/2; a=np.linalg.norm(n,axis=1); u=n/(a[:,None]+1e-12); up=u[:,2]
    R[f'{l}|{m}']=dict(tot=round(float(a.sum()),1),upp=round(float(a[up>.99].sum()),1),ner=round(float(a[up<-.99].sum()),1),lod=round(float(a[abs(up)<.05].sum()),1),lut=round(float(a[(abs(up)>=.05)&(abs(up)<=.99)].sum()),1),lo=[round(float(x),2) for x in v.min(0)],hi=[round(float(x),2) for x in v.max(0)])
json.dump(R,open('/tmp/claude-0/s/708776666246/scratchpad/index/ytor.json','w'),indent=0)
for k in sorted(R):
    r=R[k]
    if r['tot']>2: print(f"{k:26s} tot {r['tot']:7.1f} upp {r['upp']:6.1f} ner {r['ner']:6.1f} lod {r['lod']:6.1f} lut {r['lut']:6.1f}  {r['lo']} {r['hi']}")
