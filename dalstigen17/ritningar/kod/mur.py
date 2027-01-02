# Retaining wall in two steps south-east of the new house: one place for its position, heights and areas. z is height over floor level (+16,05).
import numpy as np, tomt
from rit import *
from shapely.geometry import LineString, Polygon as Pg
FRAM,T1,T2=-.30,.70,1.70                    # ground in front of the lower wall, top of the lower wall and ledge, top of the upper wall
NEDRE=[(.45,-13.6),(10.7,-13.6),(10.7,-6.9)]; OVRE=[(4.9,-14.6),(11.7,-14.6),(11.7,-10.9)]     # faces
TJ=.35; BAS=.60; BOT=.20; NAT=1.6           # thickness at the top and at the base, depth below ground, geogrid from the face and in
def mz(x,y): x,y=np.broadcast_arrays(np.atleast_1d(np.asarray(x,float)),np.atleast_1d(np.asarray(y,float))); return tomt.z(x.ravel().copy(),y.ravel().copy())-tomt.FG
def hojd(linje,lo,hi,n=.02):
    """visible height along the outside of a wall line, taken from the real ground just behind it"""
    q=LineString(linje).parallel_offset(TJ,'right') if False else None; ut=[]
    for (x0,y0),(x1,y1) in zip(linje[:-1],linje[1:]):
        t=np.arange(0,1,n/np.hypot(x1-x0,y1-y0)); x,y=x0+(x1-x0)*t,y0+(y1-y0)*t; ox,oy=(0,-TJ) if y0==y1 else (TJ,0); ut.append(np.clip(np.minimum(mz(x+ox,y+oy),hi)-lo,0,None))
    return np.concatenate(ut)
H1,H2=hojd(NEDRE,FRAM,T1),hojd(OVRE,T1,T2); L1,L2=LineString(NEDRE).length,LineString(OVRE).length
YTA1,YTA2=H1.mean()*L1+BOT*L1,H2.mean()*L2+BOT*L2; YTA=YTA1+YTA2      # square metres of wall, 0,2 m below ground included
STEN=('#d5d3cc','#dddbd5','#cbc9c2')
def stenmur(v,x0,z0,z1,s=1,lay='MARK_NY',frö=3):
    """wall in section, face at x0, soil on the +s side, leaning 1:10 into the slope"""
    r=np.random.default_rng(frö); h_=z1-z0; X=lambda t,z:x0+s*(t+.1*(z-z0-BOT if z>z0+BOT else 0)); n=max(1,round(h_/.21)); zz=np.linspace(z0,z1,n+1)
    for a,b in zip(zz[:-1],zz[1:]):
        bas=BAS-(BAS-TJ)*(a-z0)/h_; k=r.uniform(.4,.62)
        for t0,t1 in ((0,bas*k),(bas*k,bas)): v.poly([(X(t0,a),a),(X(t1,a),a),(X(t1,b),b),(X(t0,b),b)],.25,INK,STEN[r.integers(3)],lay=lay)
def snitt(v,x,s=1,u=lambda y:-y,detalj=False,oster=False):
    """both walls and the new ground in a section. x = the coordinate that the cut goes through (a north-south cut), or oster=True for an east-west cut at y=x."""
    m=(lambda d:float(mz(10.7+d,x)[0])) if oster else (lambda d:float(mz(x,-13.6-d)[0])); f0=10.7 if oster else 13.6; over=(-14.6<x<-10.9) if oster else 4.9<x<11.7
    t1=min(T1,m(TJ)); L=[]
    stenmur(v,f0,FRAM-BOT,t1); 
    if over: t2=min(T2,m(1+TJ)); stenmur(v,f0+1,T1-BOT,t2,frö=5); L=[[(f0+TJ+.08,t1),(f0+1.0,T1)]]; e=1+TJ+.08; z=t2
    else: e=TJ+.08; z=t1
    p=[(f0+e,z)]
    for d in np.arange(e+.1,e+4,.1):
        n=p[-1][1]+.1/1.5; r_=m(d)
        if n>=r_: p.append((f0+d,r_)); break
        p.append((f0+d,n))
    L.append([p[0],p[-1]]); return L,p[-1]
if __name__=='__main__': print('m2',round(YTA1,1),round(YTA2,1),round(YTA,1),'längd',round(L1,1),round(L2,1),'höjd',H1.min().round(2),H1.max().round(2),H2.min().round(2),H2.max().round(2)); print([round(float(v),2) for v in H1[::100]],[round(float(v),2) for v in H2[::100]])
