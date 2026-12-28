# Every permitted place for a 8.6 x 6.8 two-storey house: ground work, sun on the yard and in the kitchen, distance. Model coordinates; north is 29.5 degrees.
import sys; sys.path.insert(0,'../ritning'); import tomt as T, numpy as np, math, datetime as dt, json
from shapely.geometry import Polygon,box
from shapely.affinity import translate
P=Polygon(T.GRANS); IN=P.buffer(-4.0,join_style=2); rd=T.GRANS; NORTH=29.5
from shapely.geometry import LineString as LS
prick=LS([rd[0],rd[1]]).buffer(6).union(LS([rd[1],rd[2]]).buffer(6)); OK=IN.difference(prick)
def z(x,y): return T.z(np.ravel(x),np.ravel(y)).reshape(np.shape(x))-16.05
def solar(d,h,tz):
    n=d.timetuple().tm_yday; g=2*math.pi/365*(n-1+(h-tz-12)/24); eq=229.18*(.000075+.001868*math.cos(g)-.032077*math.sin(g)-.014615*math.cos(2*g)-.040849*math.sin(2*g)); de=.006918-.399912*math.cos(g)+.070257*math.sin(g)-.006758*math.cos(2*g)+.000907*math.sin(2*g)-.002697*math.cos(3*g)+.00148*math.sin(3*g)
    t=h*60+eq+4*18.33-60*tz; H=math.radians(t/4-180); la=math.radians(59.43); se=math.sin(la)*math.sin(de)+math.cos(la)*math.cos(de)*math.cos(H); el=math.asin(se); az=math.degrees(math.atan2(-math.sin(H),math.tan(de)*math.cos(la)-math.sin(la)*math.cos(H)))%360; return az,math.degrees(el)
DAGAR={'mar':(dt.date(2027,3,21),1),'maj':(dt.date(2027,5,5),2),'jun':(dt.date(2027,6,21),2),'sep':(dt.date(2027,9,15),2),'okt':(dt.date(2027,10,20),2),'dec':(dt.date(2027,12,21),1)}
SOL={k:[(h,)+solar(d,h,tz) for h in np.arange(4,22.5,.25)] for k,(d,tz) in DAGAR.items()}; SOL={k:[s for s in v if s[2]>2] for k,v in SOL.items()}
def vec(az,el): a=math.radians(az-NORTH); e=math.radians(el); return np.array([math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)])
R=np.concatenate([np.arange(1,12,.75),np.arange(12,60,2)])
def horisont(p):   # terrain only, no trees
    if not hasattr(horisont,'c'): horisont.c={}
    k=tuple(np.round(p,1)); c=horisont.c
    if k not in c:
        a=np.radians(np.arange(0,360,5)-NORTH); X=p[0]+R[None]*np.sin(a)[:,None]; Y=p[1]+R[None]*np.cos(a)[:,None]; Z=z(X,Y); Z=np.where(np.isfinite(Z),Z,-9); c[k]=np.degrees(np.arctan2(Z-p[2],R[None])).max(1)
    return c[k]
def hus(x0,y0,x1,y1,tf,nock,ax):   # gabled volume as half spaces n.x<=d
    m=((x0+x1)/2,(y0+y1)/2); H=[((-1,0,0),-x0),((1,0,0),x1),((0,-1,0),-y0),((0,1,0),y1),((0,0,-1),1.5)]
    b=((y1-y0) if ax=='x' else (x1-x0))/2; t=(nock-tf)/b
    for s in (-1,1): n=(0,s*t,1) if ax=='x' else (s*t,0,1); H.append((n,nock+s*t*(m[1] if ax=='x' else m[0])))
    return np.array([h[0] for h in H],float),np.array([h[1] for h in H],float)
def skugga(P_,v,HUS):   # points hit any volume on the way to the sun
    ut=np.zeros(len(P_),bool)
    for N,D in HUS:
        nv=N@v; q=D-P_@N.T; lo=np.zeros(len(P_)); hi=np.full(len(P_),1e9)
        for j in range(len(D)):
            if abs(nv[j])<1e-9: hi=np.where(q[:,j]<0,-1,hi); continue
            t=q[:,j]/nv[j]
            if nv[j]>0: hi=np.minimum(hi,t)
            else: lo=np.maximum(lo,t)
        ut|=hi>lo+1e-3
    return ut
def soltim(P_,HUS,vand=None,dagar=DAGAR):   # hours of direct sun, mean over the points; vand = outward normal for windows
    H=np.array([horisont(p) for p in P_]); r={}
    for d in dagar:
        s=0; kv=0
        for h,az,el in SOL[d]:
            v=vec(az,el)
            if vand is not None and v@np.array(vand)<.05: continue
            fri=(~skugga(P_,v,HUS))&(H[:,int(round(az/5))%72]<el); s+=fri.mean()*.25
            if 16<=h<21: kv+=fri.mean()*.25
        r[d]=(round(s,1),round(kv,1))
    return r
GAMLA=hus(0,0,8.9,5.5,2.45,4.86,'x')
def schakt(x0,y0,x1,y1,marg=.6,botten=-.65):   # cut and fill under the house plus working space
    g=.25; X,Y=np.meshgrid(np.arange(x0-marg,x1+marg,g)+g/2,np.arange(y0-marg,y1+marg,g)+g/2); Z=z(X,Y); return float(np.clip(Z-botten,0,None).sum()*g*g),float(np.clip(botten+.35-Z,0,None).sum()*g*g),float(Z.max())
def rut(x0,x1,y0,y1,h,n=4): X,Y=np.meshgrid(np.linspace(x0,x1,n),np.linspace(y0,y1,n)); return np.stack([X.ravel(),Y.ravel(),np.full(X.size,h)],1)
KOKF=np.array([(x,-.06,1.2) for x in np.linspace(4.9,7.6,5)])
