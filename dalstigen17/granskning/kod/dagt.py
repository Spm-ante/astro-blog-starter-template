# daylight factor per room, path traced against the real model (no furniture), trees included. usage: dag.py A|D|0
import sys,os; fall=sys.argv[1]; HERE=os.getcwd(); sys.path[:0]=['/tmp/claude-0/s/708776666246/scratchpad/v2']; os.chdir('/tmp/claude-0/s/708776666246/scratchpad/v2')
import bpy, numpy as np, json, contextlib, io, random, math
from mathutils.bvhtree import BVHTree; from mathutils import Vector
from lib import *; import house; WEB[0]=True; house.build()
os.chdir(HERE); sys.path[:0]=[HERE,HERE+'/../ritning','/tmp/claude-0/s/708776666246/scratchpad/ritning']
with contextlib.redirect_stdout(io.StringIO()):
    from trad import *; import hus as HU
from shapely.geometry import Point
fg=-.54; Y0=-4.8
def flytt(v): w=v.copy(); w[:,0]=4.9-v[:,1]; w[:,1]=v[:,0]-.8+Y0; w[:,2]=v[:,2]+fg; return w
AL=dict(white=.8,ceil=.8,ceilp=.75,lime=.75,trimw=.75,trimw_parl=.7,pink=.55,pink_parl=.55,ochreint=.5,ochreint_parl=.5,sage=.4,sage_parl=.4,floor=.45,pine=.5,oak=.35,terracotta=.25,mosaic=.6,extold=.6,ochre=.4,brick=.25,decking=.3,granite=.3,soffit=.7,green=.2)
def bygg(sel):
    V,F,M,k=[],[],[],0
    for (l,m),b in BUCKETS.items():
        if not sel(l,m): continue
        if fall=='0' and l in('G_new','U_new','R_new'): continue
        v,_,_,f=b.arrays(); v=np.asarray(v,float); v=flytt(v) if fall=='D' and l in('G_new','U_new','R_new') else v; V.append(v); F.append(np.asarray(f)+k); M+= [AL.get(m,.4)]*len(f); k+=len(v)
    return BVHTree.FromPolygons(np.concatenate(V).tolist(),np.concatenate(F).tolist()),M
GL=lambda m:m in('glass','glassr','pane'); OPA,MA=bygg(lambda l,m:not GL(m)); GLA,_=bygg(lambda l,m:GL(m))
rng=np.random.default_rng(3)
TAKF=[(2.4,-7.8,3.2,-6.8),(6.0,-7.8,6.8,-6.8)]
if fall=='D': TAKF=[(4.9-d,a-.8+Y0,4.9-b,c-.8+Y0) for a,b,c,d in TAKF]
ZT=(5.0+(fg if fall=='D' else 0))
def kast(o,d,L):
    q=o; r=0; t=1
    while 1:
        h=OPA.ray_cast(q,d,L)
        if h[0] is None: return h,r,t
        p=h[0]
        if p.z>ZT and any(a<p.x<c and b<p.y<e for a,b,c,e in TAKF): r+=h[3]+.003; q=p+d*.003; t=.72; continue
        return h,r,t
def cosriktn(n):
    r1,r2=rng.random(2); f=2*math.pi*r1; s=math.sqrt(r2); a=Vector((1,0,0)) if abs(n.x)<.9 else Vector((0,1,0)); t=n.cross(a).normalized(); b=n.cross(t); return (t*math.cos(f)*s+b*math.sin(f)*s+n*math.sqrt(1-r2)).normalized()
def glasfaktor(o,d,L):
    n=0; q=o.copy(); rest=L
    while rest>0 and n<12:
        h=GLA.ray_cast(q,d,rest)
        if h[0] is None: break
        n+=1; st=h[3]+.002; q=q+d*st; rest-=st
    return .72**(n/2)
near=TR
def himmel(o,d):
    if d.z<=0: return .15*7/9*.5
    return (1+2*d.z)/3*float(tradsol(np.array([o]),np.array(d),near)[0])
def spara(p,n0,N):
    s=0
    for _ in range(N):
        o=Vector(p); n=n0; w=1
        for k in range(4):
            d=cosriktn(n); h,rr,tt=kast(o,d,60); w*=tt
            if h[0] is None: s+=w*glasfaktor(o,d,60)*himmel(o,d); break
            w*=glasfaktor(o,d,h[3]+rr)*MA[h[2]]; nn=h[1] if h[1].dot(d)<0 else -h[1]; o=h[0]+nn*.002; n=nn
    return s/N*9/7
UPP={'11','12','13','14','15'}; NYA_={'06','07','08'}|UPP; ut={}
for r in ('12','13'):
    if fall=='0' and r in NYA_: continue
    namn,pl=HU.RUM[r]; q=pl.buffer(-.45); mi=q.bounds; pts=[(x,y) for x in np.linspace(mi[0],mi[2],6) for y in np.linspace(mi[1],mi[3],6) if q.buffer(.01).contains(Point(x,y))]; zz=.8+(HU.FL2 if r in UPP else 0); D=[]
    for x,y in pts:
        p=np.array([[x,y,zz]]); p=flytt(p) if fall=='D' and r in NYA_ else p; D.append(spara(p[0],Vector((0,0,1)),180))
    D=np.array(D); ut[r]=(namn,round(pl.area,1),round(float(np.median(D))*100,2),round(float((D>=.01).mean()),2)); print(fall,r,namn.ljust(18),'median %.1f %%'%(np.median(D)*100),'andel över 1 %%: %.0f %%'%((D>=.01).mean()*100),flush=True)
json.dump(ut,open(f'dagt_{fall}.json','w'),ensure_ascii=False)
