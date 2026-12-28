import sys,os,io,contextlib,heapq,math,numpy as np
sys.path.insert(0,'../ritning'); o=os.getcwd(); os.chdir('../ritning')
with contextlib.redirect_stdout(io.StringIO()): import hus as HU
os.chdir(o)
from shapely.geometry import box as B,Point; from shapely.ops import unary_union as U,transform; from shapely import contains_xy
Y0=-4.8; fl=lambda g:transform(lambda x,y:(4.9-np.asarray(y),np.asarray(x)-.8+Y0),g)
MOB=[B(5.27,2.25,7.53,3.6),B(8.32,.33,8.73,3.96),B(5.4,4.68,8.73,5.33),B(3.02,3.0,3.68,4.45)]
TRAPP=B(7.4,-9.5,9.1,-5.8)   # stair in the new house, own coordinates
def gang(vaggar,start,mal,g=.08):
    b=vaggar.bounds; xs=np.arange(b[0]-1,b[2]+1,g); ys=np.arange(b[1]-1,b[3]+1,g); X,Y=np.meshgrid(xs,ys); fri=~contains_xy(vaggar.buffer(.22),X,Y)
    ix=lambda p:(int(round((p[1]-ys[0])/g)),int(round((p[0]-xs[0])/g))); s,m=ix(start),ix(mal); D={s:0}; H=[(0,s)]
    N=[(i,j,math.hypot(i,j)*g) for i in(-2,-1,0,1,2) for j in(-2,-1,0,1,2) if math.gcd(i,j)==1]
    while H:
        d,k=heapq.heappop(H)
        if math.dist(k,m)<=3: return round(d,1)
        if d>D[k]: continue
        for i,j,w in N:
            q=(k[0]+i,k[1]+j)
            if 0<=q[0]<fri.shape[0] and 0<=q[1]<fri.shape[1] and fri[q] and d+w<D.get(q,1e9): D[q]=d+w; heapq.heappush(H,(d+w,q))
    return None
gam=HU.GA_E; dorr_g=[B(2.8,4.3,3.05,5.25),B(2.8,2.15,3.05,3.0)]
IVG=B(2.88,.17,2.97,5.33).difference(U(dorr_g)); IVG2=B(.17,3.34,2.88,3.44)
gA=U([gam,IVG,IVG2]+MOB); gD=gA.difference(B(8.7,.4,8.95,1.4)).difference(B(8.3,.0,8.75,1.6))
skp=B(1.1,-6.4,5.9,-5.8)
nyE=U([HU.NY_E,HU.IV_E,skp,B(7.4,-6.7,9.1,-5.8),B(8.2,-9.5,9.1,-6.7)])
A=U([gA,nyE,B(3.6,-5.5,3.7,0),B(8.65,-5.5,8.75,0)]); D=U([gD,fl(nyE),B(8.9,-.2,10.4,.0),B(8.9,1.6,10.4,1.8)])
f=lambda p:(4.9-p[1],p[0]-.8+Y0)
kyl=(7.75,4.4); trapp=(7.2,-6.25); soffa=(3.0,-9.6); ytter=(4.5,5.9); tv=(7.55,-10.1); dorrT=(7.55,-9.3); bordA=(7.0,-2.6); spis=(6.4,1.95); wcg=(2.4,4.7)
for n,V,t in (('A',A,lambda p:p),('D',D,f)):
    v=U([V]); r={'trappans fot – kylskåp':gang(v,t(trapp),kyl),'soffan – kylskåp':gang(v,t(soffa),kyl),'förhallen – trappans fot':gang(v,ytter,t(trapp)),'förhallen – tvätt och wc':gang(v,ytter,t(dorrT)),'spisen – matbordet':gang(v,spis,bordA if n=='A' else (4.6,1.9)),'förhallen – kylskåp':gang(v,ytter,kyl)}; print(n,r)
