import json, base64, numpy as np
from collections import deque
d=json.load(open('web/plan.json'))['nav']; nx,ny,g,x0,y0=d['nx'],d['ny'],d['g'],d['x0'],d['y0']
F=[np.unpackbits(np.frombuffer(base64.b64decode(b),np.uint8))[:nx*ny].reshape(ny,nx).T.astype(bool) for b in d['f']]; H=[np.frombuffer(base64.b64decode(b),np.uint8).reshape(ny,nx).T/32-4 for b in d['h']]
ij=lambda x,y:(int((x-x0)/g),int((y-y0)/g)); seen=[np.zeros_like(F[0]),np.zeros_like(F[0])]; q=deque([(0,*ij(-6,-3))]); seen[0][q[0][1:]]=True
while q:
    l,i,j=q.popleft()
    for a,b in ((1,0),(-1,0),(0,1),(0,-1),(0,0)):
        for m in (l,1-l):
            p=(i+a,j+b)
            if not(0<=p[0]<nx and 0<=p[1]<ny) or seen[m][p] or not F[m][p] or abs(H[m][p]-H[l][i,j])>.4: continue
            seen[m][p]=True; q.append((m,*p))
R=dict(kok=(0,5.5,1.0),entre=(0,4.5,4.6),forhall=(0,4.5,6.8),trappavsats=(0,4.5,8.2),lofttrappa=(0,3.35,3.7),loft=(1,5.2,2.75),loft_ost=(1,6.6,2.75),hall_old=(0,1.4,2.6),sov_old=(0,1.5,4.2),vinter=(0,5.2,-2.7),gard=(0,.5,-2.2),vardag=(0,3.4,-7.0),hall=(0,7.0,-8.0),tvatt=(0,7.6,-10.6),uhall=(1,7.0,-9.8),sovrum=(1,3.95,-7.0),barn1=(1,6.4,-7.9),barn2=(1,2.6,-10.4),dusch=(1,7.6,-11.0),skogen=(0,5,11),soder=(0,5,-14.5))
for k,(l,x,y) in R.items():
    i,j=ij(x,y); s=seen[l][max(0,i-3):i+4,max(0,j-3):j+4]; print(k,'ok' if s.any() else 'NEJ', int(s.sum()), 'fri' if F[l][i,j] else 'hinder', round(float(H[l][i,j]),2))
