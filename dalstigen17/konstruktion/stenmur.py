# Dry stone walls in two steps, wedge method. Design values: tan(friction)/1.3, soil push x 1.1, 1.4 kN/m2 on the ground, own weight x 0.9-0.95.
import math, numpy as np
from shapely.geometry import Polygon as P
LUT=1/4        # natural slope above the upper wall
def kil(yta,fot,phi,delta,luta,q=1.4,g=18.0):
    """largest push (kN/m) and its wedge angle. yta = ground from the wall top backwards, luta = lean of the back of the wall into the slope"""
    x0,z0=fot; best=(0,0); G=P([(x0,z0)]+list(yta)+[(yta[-1][0],z0-5),(x0,z0-5)]).buffer(0)
    for th in np.radians(np.arange(36,80,.5)):
        w=G.intersection(P([(x0,z0),(x0+20*math.cos(th),z0+20*math.sin(th)),(x0-3,z0+20)]))
        if w.is_empty or w.area<=0: continue
        W=w.area*g+q*(w.bounds[2]-yta[0][0]); E=W*math.sin(th-phi)/math.cos(th-phi-delta+luta)
        if E>best[0]: best=(E,math.degrees(th))
    return best
def mur(B,H,over,phik=36,topp=.35,gs=21.0,la=.1):
    """one wall, B wide at the base, H high with the part below ground, face leaning 1:10. over = another wall 1.0 m further in"""
    phi=math.atan(math.tan(math.radians(phik))/1.3); d=2/3*phi; bak=lambda z:B+(la*H+topp-B)*z/H; W=[((bak(z)-la*z)*H/60*gs*.9,(bak(z)+la*z)/2) for z in (np.arange(60)+.5)*H/60]
    V=sum(w for w,_ in W); Mr=sum(w*x for w,x in W); x,z=bak(H),H; yta=[(x,z),(1.0,z),(1.02,z+1),(9,z+1+8*LUT)] if over else [(x,z),(x+8,z+8*LUT)]; lu=math.atan((bak(H)-B)/H); E,th=kil(yta,(B,0),phi,d,lu)
    Eh,Ev=E*math.cos(d-lu)*1.1,E*math.sin(d-lu); h=H/3*1.08; Mo=Eh*h; Mr+=Ev*bak(h)*.9; mu=math.tan(math.radians(35))/1.3
    return dict(B=B,E=round(E,1),valt=round(Mr/Mo,2),glid=round((V+Ev)*mu/Eh,2))
def armerad(L,phik=36,bas=36):
    """soil tied together by the grid (packed till or crushed rock, friction bas), phik = friction of the soil behind it, L from the face of the lower wall, both walls standing on it"""
    phi=math.atan(math.tan(math.radians(phik))/1.3); topp=lambda x:1.2 if x<1.02 else 2.2+(x-1.02)*LUT; H=topp(L); E,th=kil([(L,H),(L+8,H+8*LUT)],(L,0),phi,phi/2,0); Eh,Ev=E*math.cos(phi/2)*1.1,E*math.sin(phi/2)
    xs=np.linspace(0,L,200); w=np.array([topp(x) for x in xs])*18*.95*L/200; V=w.sum(); Mr=(w*xs).sum()+Ev*L*.9; Mo=Eh*H/3*1.08; e=(Mr-Mo)/(V+Ev)
    return dict(L=L,E=round(E,1),valt=round(float(Mr/Mo),2),glid=round(float((V+Ev)*math.tan(math.radians(bas))/1.3/Eh),2),tryck=round(float((V+Ev)/(2*min(e,L-e)))),drag=round(E/H,1))
ALLT=dict(nedre_ensam=mur(.6,1.2,True),ovre=mur(.6,1.2,False),armerad=armerad(1.6),armerad_svag=armerad(1.6,32))
if __name__=='__main__': [print(k,v) for k,v in ALLT.items()]
