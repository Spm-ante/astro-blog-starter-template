# dubbel.py: coincident faces with the same normal (black in Cycles). Prints clusters.
import sys, numpy as np, collections
from lib import *; import house, furn, site_
house.build()
P=[];N=[];K=[];A=[]
for k,b in BUCKETS.items():
    V,n,U,F=b.arrays(); V=np.asarray(V);F=np.asarray(F).reshape(-1,3); t=V[F]; c=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); a=np.linalg.norm(c,axis=1)/2; ok=a>2e-3
    P.append(t[ok]);N.append(c[ok]/(2*a[ok,None]));A.append(a[ok]);K+= [k]*int(ok.sum())
P=np.concatenate(P);N=np.concatenate(N);A=np.concatenate(A); print('tris',len(P))
# bucket by rounded plane (axis-aligned enough), then sample points of each tri against the others in the plane
d=(P[:,0]*N).sum(1); key=collections.defaultdict(list)
for i in range(len(P)): key[(*np.round(N[i],2)+0.,round(float(d[i]),3))].append(i)
rng=np.random.default_rng(0); R=collections.Counter(); ex={}
B=np.array([[1/3,1/3,1/3],[.6,.2,.2],[.2,.6,.2],[.2,.2,.6],[.45,.45,.1],[.1,.45,.45],[.45,.1,.45]])
for kk,ix in key.items():
    if len(ix)<2: continue
    ix=np.array(ix)
    for i in ix:
        q=B@P[i]; o=ix[ix!=i]; lo=P[o].min(1)-1e-6; hi=P[o].max(1)+1e-6
        o=o[((lo<=q.max(0))&(hi>=q.min(0))).all(1)]
        if not len(o): continue
        a,b,c=P[o,0],P[o,1],P[o,2]; n=N[i]; f=lambda u,v:np.einsum('ijk,k->ij',np.cross((v-u)[:,None],q[None]-u[:,None]),n)
        s=np.minimum(np.minimum(f(a,b),f(b,c)),f(c,a)); hit=(s>1e-6)
        if hit.any():
            j=o[hit.any(1)][0]; m=q[hit.any(0)].mean(0); kx=(K[i],K[j],tuple(np.round(n,1)+0.)); R[kx]+=A[i]*hit.any(0).mean(); ex.setdefault(kx,np.round(m,2))
for k,a in sorted(R.items(),key=lambda z:-z[1])[:45]: print(round(a,3),k,ex[k])
