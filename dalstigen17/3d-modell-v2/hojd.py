# hojd.py: building height by the 45 degree rule, measured in the model against the ground around the new house
import numpy as np; from lib import *; import house, site_
house.build(); V=np.concatenate([b.arrays()[0] for (l,m),b in BUCKETS.items() if l=='R_new' and m not in ('zincd','iron','green','zinc')]); print({m for (l,m) in BUCKETS if l=='R_new'})
x=(V[:,0]>.9)&(V[:,0]<9.3)
for n,yf,s in (('norr',-5.5,1),('söder',-12.3,-1)):
    v=V[x&((V[:,1]-yf)*s>-2.5)]; h=v[:,2]+(v[:,1]-yf)*s; k=h.argmax(); print(n,'45-gradersplan skär fasaden på z =',round(float(h.max()),3),'vid',np.round(v[k],2))
xs=np.linspace(.8,9.4,60); ys=np.linspace(-12.3,-5.5,50); g=[site_.H(float(a),float(b))[0] for a,b in [(a,-12.6) for a in xs]+[(a,-5.2) for a in xs]+[(.5,b) for b in ys]+[(9.7,b) for b in ys]]; g=np.array([float(v) for v in g]); print('mark medel',g.mean().round(3),'min',g.min().round(3),'max',g.max().round(3),'nock',round(float(V[:,2].max()),2))
