import numpy as np, contextlib, io
with contextlib.redirect_stdout(io.StringIO()): from mark import *
Zc={359:11,358:11,356:12,351:13,349:14,484:15,478:15,346:16,348:16,345:17,343:18,361:19,487:20,339:21,337:22}
D=dict(C); P,Zv=[],[]
for i,z in Zc.items():
    p=D[i]
    for a,b in zip(p[:-1],p[1:]):
        k=max(1,int(np.linalg.norm(b-a)/S/.7)); P+= [a+(b-a)*t/k for t in range(k)]; Zv+=[z]*k
P+= [np.array(v,float) for v in ((645,610),(1180,143),(1270,1521),(435,1630))]; Zv+=[16.3,11.6,20.4,22.3]
P=np.array(P); Zv=np.array(Zv,float); m=(P[:,0]>150)&(P[:,0]<1500)&(P[:,1]>100)&(P[:,1]<1700); P,Zv=P[m],Zv[m]; bx,by=back(P)
from scipy.interpolate import RBFInterpolator
u,ix=np.unique(np.round(np.stack([bx,by],1),1),axis=0,return_index=True)
def fit(sm): return RBFInterpolator(u,Zv[ix],neighbors=60,kernel='linear',smoothing=sm)
R1=fit(.0); L1=LinearNDInterpolator(u,Zv[ix])
h=lambda x,y:(R1(np.array([[x,y]]))[0],float(L1(x,y)))
if __name__=='__main__':
    print(len(u))
    for n,x,y in (('gamla NV',0,5.5),('gamla NO',8.9,5.5),('gamla SO',8.9,0),('gamla SV',0,0),('forhall N mitt',4.5,7.7),('trappa',4.5,9.4),('vinter O',8.7,-2.75),('gard V',-1,-2.75),('nya NV',.8,-5.5),('nya NO',9.4,-5.5),('nya SO',9.4,-12.3),('nya SV',.8,-12.3),('nya mitt',5.1,-8.9),('5 m soder',5,-17),('10 m soder',5,-22),('10 m norr',4.5,17),('granitblock ost?',19,-1),(' ',17,-13)): a,b=h(x,y); print(f'{n:16s} {x:6.1f} {y:6.1f}  {a:6.2f} {b:6.2f}')
    for n,(x0,x1,y0,y1) in dict(gamla=(0,8.9,0,5.5),forhall=(2.9,6.1,5.5,7.7),vinter=(3.6,8.75,-5.5,0),nya=(.8,9.4,-12.3,-5.5),gard=(-1.6,3.6,-5.5,0)).items():
        X,Y=np.meshgrid(np.linspace(x0,x1,25),np.linspace(y0,y1,25)); z=R1(np.stack([X.ravel(),Y.ravel()],1)); print(n,'medel',z.mean().round(2),'min',z.min().round(2),'max',z.max().round(2))
