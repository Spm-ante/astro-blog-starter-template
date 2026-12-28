import json, sys, numpy as np
from lagg import *
from scipy.interpolate import LinearNDInterpolator
sys.path.insert(0,'../v2')
# model (x,y) -> zoom px: old house corners. sheet: NW? find by matching 8.9 x 5.5 rectangle; model +y points 29.5 deg from north
q=f(POL['gamla']); c=q.mean(0); S=1/0.0568447; an=np.radians(29.5); ex=np.array([np.cos(an),np.sin(an)]); ey=np.array([np.sin(an),-np.cos(an)])   # image y down
to=lambda x,y: c+S*(np.asarray(x)[...,None]*0+(np.asarray(x)[...,None]-4.45)*ex+(np.asarray(y)[...,None]-2.75)*ey)
back=lambda p:(((p-c)@ex)/S+4.45,((p-c)@ey)/S+2.75)
print('sides m',np.linalg.norm(q[1]-q[0])/S,np.linalg.norm(q[2]-q[1])/S); print('old corners in model', [tuple(round(float(v),2) for v in back(p)) for p in q]); n=f(POL['nya']); print('new corners', [tuple(round(float(v),2) for v in back(p)) for p in n]); w=f(POL['vinter']); print('vinter',[tuple(round(float(v),2) for v in back(p)) for p in w])
# list candidate contours with their crossing order along two scan lines
C=[(i,np.array([px(p) for p in l['p']])) for i,l in enumerate(L) if l['w']=='0.24' and len(l['p'])>3]
for i,p in C:
    le=np.linalg.norm(np.diff(p,axis=0),axis=1).sum()
    if le>150 and p[:,0].max()>330 and p[:,0].min()<1250: print(i,len(p),'len',round(le/S,1),'start',np.round(p[0]).astype(int).tolist(),'end',np.round(p[-1]).astype(int).tolist(),'y@620',[round(float(np.interp(620,p[k:k+2,0][::(1 if p[k,0]<p[k+1,0] else -1)],p[k:k+2,1][::(1 if p[k,0]<p[k+1,0] else -1)]))) for k in range(len(p)-1) if (p[k,0]-620)*(p[k+1,0]-620)<0])
